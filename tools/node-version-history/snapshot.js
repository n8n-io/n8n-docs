#!/usr/bin/env node
// Temporary copy of n8n-io/DocOps tools/node-version-history (DocOps commit 79b9e1c, with the fixes from DocOps#231), so Conveyor can run it.
// Do not edit it here: change the DocOps copy. Remove this folder once Conveyor can read DocOps (DOC-2751).
/*
 * Parameter snapshot per node version, evaluated with n8n's own code (the spec's "Build a parameter
 * snapshot for each node version" step).
 *
 * Usage: node snapshot.js <node> <out-dir>
 *   node: the node file name without extension (for example If, HttpRequest, Set), or a path under
 *   node_modules/n8n-nodes-base/dist (for example nodes/HttpRequest/HttpRequest.node.js).
 *   out-dir: any folder. It gets snapshot-<node version>.json per node version and diff.md.
 *
 * Install the packages of one n8n release first: ./install.sh <n8n-release>.
 * Only nodes in n8n-nodes-base. Never read displayOptions by eye instead of running this.
 *
 * How it works:
 * - Loads the built node class from the installed n8n-nodes-base package.
 * - Lists node versions: keys of nodeVersions (VersionedNodeType) plus each description's version array.
 * - For each node version, walks every property, including nested collection and fixedCollection
 *   properties. The version gate of each property is evaluated with NodeHelpers.displayParameter from
 *   n8n-workflow. Only the special keys (@version, @feature, @tool) are passed to displayParameter,
 *   because the other keys depend on what the user selects. Those other keys are recorded as the
 *   displayOptions that apply.
 * - @tool: each property is evaluated twice, once as the normal node and once as the tool variant
 *   (n8n checks if the description name ends with "Tool"). Tool-only properties are stored apart.
 * - Default parameters of a new node: NodeHelpers.getNodeParameters(properties, {}, true, false, node, description).
 * - Writes snapshot-<version>.json per node version, and diff.md that compares consecutive versions.
 */
const fs = require('fs');
const path = require('path');
const { NodeHelpers } = require('n8n-workflow');

const [, , nodeArg, outDir] = process.argv;
if (!nodeArg || !outDir) {
	console.error('Usage: node snapshot.js <node> <out-dir>, for example: node snapshot.js If /tmp/if');
	process.exit(1);
}
const distRoot = path.join(__dirname, 'node_modules', 'n8n-nodes-base', 'dist');
if (!fs.existsSync(distRoot)) {
	console.error('n8n-nodes-base is not installed. Run ./install.sh <n8n-release> first.');
	process.exit(1);
}

// Finds <name>.node.js under dist/nodes. Entry files only: version classes are named <name>V2.node.js.
function findNodeFile(name) {
	const hits = [];
	const stack = [path.join(distRoot, 'nodes')];
	while (stack.length) {
		const dir = stack.pop();
		for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
			if (e.isDirectory()) stack.push(path.join(dir, e.name));
			else if (e.name === `${name}.node.js`) hits.push(path.relative(distRoot, path.join(dir, e.name)));
		}
	}
	if (hits.length !== 1) {
		console.error(hits.length ? `Several files match, pass one path: ${hits.join(', ')}` : `No ${name}.node.js under ${distRoot}/nodes`);
		process.exit(1);
	}
	return hits[0];
}
const nodeFile = nodeArg.endsWith('.js') ? nodeArg : findNodeFile(nodeArg);
const mod = require(path.join(distRoot, nodeFile));
const NodeClass = Object.values(mod).find((v) => typeof v === 'function');
const instance = new NodeClass();

const SPECIAL = ['@version', '@feature', '@tool'];
const numSort = (a, b) => Number(a) - Number(b);

function listVersions() {
	const set = new Set();
	let defaultVersion;
	let baseDescription;
	if (instance.nodeVersions) {
		baseDescription = instance.description;
		defaultVersion = instance.description.defaultVersion;
		for (const [key, cls] of Object.entries(instance.nodeVersions)) {
			set.add(Number(key));
			const v = cls.description.version ?? Number(key);
			(Array.isArray(v) ? v : [v]).forEach((x) => set.add(Number(x)));
		}
	} else {
		baseDescription = instance.description;
		// n8n treats a missing version as node version 1.
		const v = instance.description.version ?? 1;
		(Array.isArray(v) ? v : [v]).forEach((x) => set.add(Number(x)));
		defaultVersion = instance.description.defaultVersion;
	}
	const versions = [...set].sort(numSort);
	if (defaultVersion === undefined) defaultVersion = versions[versions.length - 1];
	return { versions, defaultVersion, baseDescription };
}

function descriptionFor(version) {
	if (instance.nodeVersions) {
		const node = instance.getNodeType(version);
		return node.description;
	}
	return instance.description;
}

function splitDisplayOptions(displayOptions) {
	if (!displayOptions) return { gate: undefined, rest: undefined };
	const gate = {};
	const rest = {};
	for (const kind of ['show', 'hide']) {
		if (!displayOptions[kind]) continue;
		for (const [k, v] of Object.entries(displayOptions[kind])) {
			if (SPECIAL.includes(k)) {
				gate[kind] = gate[kind] || {};
				gate[kind][k] = v;
			} else {
				rest[kind] = rest[kind] || {};
				rest[kind][k] = v;
			}
		}
	}
	return {
		gate: Object.keys(gate).length ? gate : undefined,
		rest: Object.keys(rest).length ? rest : undefined,
	};
}

// Returns 'both', 'node-only', 'tool-only' or 'none'.
function gateResult(prop, version, description) {
	const { gate } = splitDisplayOptions(prop.displayOptions);
	if (!gate) return 'both';
	const node = { typeVersion: version, parameters: {} };
	const asNode = NodeHelpers.displayParameter({}, { displayOptions: gate }, node, description);
	const toolDescription = { ...description, name: `${description.name}Tool` };
	const asTool = NodeHelpers.displayParameter({}, { displayOptions: gate }, node, toolDescription);
	if (asNode && asTool) return 'both';
	if (asNode) return 'node-only';
	if (asTool) return 'tool-only';
	return 'none';
}

function simplifyDefault(d) {
	if (typeof d === 'function') return '[function]';
	return d;
}

// Walks a property list. Returns a map key -> record.
function walk(props, version, description, prefix, out) {
	for (const prop of props || []) {
		if (!prop || typeof prop !== 'object') continue;
		const visibility = gateResult(prop, version, description);
		if (visibility === 'none') continue;
		const { rest } = splitDisplayOptions(prop.displayOptions);
		const key = `${prefix}${prop.name}${rest ? ' ' + JSON.stringify(rest) : ''}`;
		const rec = {
			path: `${prefix}${prop.name}`,
			name: prop.name,
			displayName: prop.displayName,
			type: prop.type,
			default: simplifyDefault(prop.default),
			required: prop.required || false,
			visibility,
			displayOptions: rest,
		};
		if (prop.noDataExpression) rec.noDataExpression = true;
		if (prop.validateType) rec.validateType = prop.validateType;
		if (prop.isNodeSetting) rec.isNodeSetting = true;
		if (prop.hint) rec.hint = prop.hint;
		if (prop.type === 'notice') rec.notice = prop.displayName;
		if (prop.typeOptions) rec.typeOptions = prop.typeOptions;
		if ((prop.type === 'options' || prop.type === 'multiOptions') && Array.isArray(prop.options)) {
			const opts = [];
			for (const o of prop.options) {
				// Options can carry their own displayOptions with version gates.
				const vis = o.displayOptions ? gateResult(o, version, description) : 'both';
				if (vis === 'none') continue;
				// Keep the option's other conditions (not the version gate), like the property's own.
				const { rest: optRest } = splitDisplayOptions(o.displayOptions);
				opts.push({
					name: o.name,
					value: o.value,
					...(vis !== 'both' ? { visibility: vis } : {}),
					...(optRest ? { displayOptions: optRest } : {}),
				});
			}
			rec.options = opts;
		}
		out[key] = rec;
		if (prop.type === 'collection' && Array.isArray(prop.options)) {
			walk(prop.options, version, description, `${prefix}${prop.name}.`, out);
		}
		if (prop.type === 'fixedCollection' && Array.isArray(prop.options)) {
			for (const group of prop.options) {
				const gkey = `${prefix}${prop.name}.${group.name}`;
				out[gkey] = { path: gkey, name: group.name, displayName: group.displayName, type: 'fixedCollectionGroup', visibility: 'both' };
				walk(group.values, version, description, `${gkey}.`, out);
			}
		}
	}
	return out;
}

function snapshot(version) {
	const description = descriptionFor(version);
	const props = walk(description.properties, version, description, '', {});
	const node = { id: 'x', name: 'n', type: description.name, typeVersion: version, position: [0, 0], parameters: {} };
	let newNodeParameters;
	try {
		newNodeParameters = NodeHelpers.getNodeParameters(description.properties, {}, true, false, node, description);
	} catch (e) {
		newNodeParameters = { error: String(e) };
	}
	const credentials = (description.credentials || [])
		.map((c) => ({ c, vis: gateResult(c, version, description) }))
		.filter(({ vis }) => vis !== 'none')
		.map(({ c, vis }) => ({ name: c.name, required: c.required || false, visibility: vis, displayOptions: splitDisplayOptions(c.displayOptions).rest }));
	return {
		nodeVersion: version,
		name: description.name,
		displayName: description.displayName,
		defaultVersion: description.defaultVersion,
		versionField: description.version,
		inputs: description.inputs,
		outputs: description.outputs,
		usableAsTool: description.usableAsTool,
		deprecated: description.deprecated,
		hidden: description.hidden,
		replacedByNodeType: description.replacedByNodeType,
		features: description.features,
		hints: description.hints,
		credentials,
		properties: props,
		newNodeParameters,
	};
}

const stable = (v) => JSON.stringify(v, (k, val) => (typeof val === 'function' ? '[function]' : val));

function diff(a, b) {
	const lines = [];
	const ak = Object.keys(a.properties);
	const bk = Object.keys(b.properties);
	for (const k of bk) {
		if (!(k in a.properties)) {
			const p = b.properties[k];
			lines.push(`- Added: \`${p.path}\` ("${p.displayName}", ${p.type}, default ${stable(p.default)}${p.visibility !== 'both' ? ', ' + p.visibility : ''})${p.displayOptions ? ' when ' + stable(p.displayOptions) : ''}`);
		}
	}
	for (const k of ak) {
		if (!(k in b.properties)) {
			const p = a.properties[k];
			lines.push(`- Removed: \`${p.path}\` ("${p.displayName}", ${p.type}, default ${stable(p.default)})${p.displayOptions ? ' when ' + stable(p.displayOptions) : ''}`);
		}
	}
	for (const k of bk) {
		if (!(k in a.properties)) continue;
		const pa = a.properties[k];
		const pb = b.properties[k];
		if (stable(pa.default) !== stable(pb.default)) lines.push(`- Default changed: \`${pb.path}\` ${stable(pa.default)} -> ${stable(pb.default)}`);
		if (pa.displayName !== pb.displayName) lines.push(`- Label changed: \`${pb.path}\` "${pa.displayName}" -> "${pb.displayName}"`);
		if (pa.type !== pb.type) lines.push(`- Type changed: \`${pb.path}\` ${pa.type} -> ${pb.type}`);
		if (pa.required !== pb.required) lines.push(`- Required changed: \`${pb.path}\` ${pa.required} -> ${pb.required}`);
		if (pa.visibility !== pb.visibility) lines.push(`- Tool visibility changed: \`${pb.path}\` ${pa.visibility} -> ${pb.visibility}`);
		for (const f of ['noDataExpression', 'validateType', 'isNodeSetting', 'hint']) {
			if (stable(pa[f]) !== stable(pb[f])) lines.push(`- ${f} changed: \`${pb.path}\` ${stable(pa[f])} -> ${stable(pb[f])}`);
		}
		if (pa.options || pb.options) {
			const va = (pa.options || []).map((o) => stable(o.value));
			const vb = (pb.options || []).map((o) => stable(o.value));
			const added = vb.filter((v) => !va.includes(v));
			const removed = va.filter((v) => !vb.includes(v));
			if (added.length) lines.push(`- Option values added on \`${pb.path}\`: ${added.join(', ')}`);
			if (removed.length) lines.push(`- Option values removed on \`${pb.path}\`: ${removed.join(', ')}`);
			// Options kept in both versions: compare the whole record, not only the value.
			// A value can appear more than once with different conditions (HttpRequest lists the
			// WebDAV methods twice), so group the records by value.
			const byValue = (opts) => {
				const m = new Map();
				for (const o of opts || []) m.set(stable(o.value), (m.get(stable(o.value)) || []).concat(o));
				return m;
			};
			const ga = byValue(pa.options);
			const gb = byValue(pb.options);
			for (const [val, recsB] of gb) {
				const recsA = ga.get(val);
				if (!recsA) continue;
				if (recsA.length === 1 && recsB.length === 1) {
					const [oa] = recsA;
					const [ob] = recsB;
					if (oa.name !== ob.name) lines.push(`- Option label changed on \`${pb.path}\`: ${val} "${oa.name}" -> "${ob.name}"`);
					if ((oa.visibility || 'both') !== (ob.visibility || 'both')) lines.push(`- Option tool visibility changed on \`${pb.path}\`: ${val} ${oa.visibility || 'both'} -> ${ob.visibility || 'both'}`);
					if (stable(oa.displayOptions) !== stable(ob.displayOptions)) lines.push(`- Option conditions changed on \`${pb.path}\`: ${val} ${stable(oa.displayOptions)} -> ${stable(ob.displayOptions)}`);
				} else {
					const norm = (recs) => recs.map((o) => stable(o)).sort();
					if (stable(norm(recsA)) !== stable(norm(recsB))) lines.push(`- Option changed on \`${pb.path}\`: ${val} ${stable(recsA)} -> ${stable(recsB)}`);
				}
			}
		}
		if (stable(pa.typeOptions) !== stable(pb.typeOptions)) lines.push(`- typeOptions changed: \`${pb.path}\` ${stable(pa.typeOptions)} -> ${stable(pb.typeOptions)}`);
	}
	if (stable(a.credentials) !== stable(b.credentials)) {
		const na2 = stable(a.credentials.map((c) => c.name));
		const nb2 = stable(b.credentials.map((c) => c.name));
		if (na2 !== nb2) lines.push(`- Credentials changed: ${na2} -> ${nb2}`);
		else lines.push(`- Credential gating changed (same credential types): ${stable(a.credentials.map((c) => c.displayOptions))} -> ${stable(b.credentials.map((c) => c.displayOptions))}`);
	}
	if (stable(a.inputs) !== stable(b.inputs)) lines.push(`- Inputs changed: ${stable(a.inputs)} -> ${stable(b.inputs)}`);
	if (stable(a.outputs) !== stable(b.outputs)) lines.push(`- Outputs changed: ${stable(a.outputs)} -> ${stable(b.outputs)}`);
	for (const f of ['deprecated', 'hidden', 'replacedByNodeType', 'usableAsTool', 'hints']) {
		if (stable(a[f]) !== stable(b[f])) lines.push(`- ${f} changed: ${stable(a[f])} -> ${stable(b[f])}`);
	}
	// New node defaults (what a fresh node gets), top level only.
	const na = a.newNodeParameters || {};
	const nb = b.newNodeParameters || {};
	for (const k of new Set([...Object.keys(na), ...Object.keys(nb)])) {
		if (stable(na[k]) !== stable(nb[k])) lines.push(`- New node parameter \`${k}\`: ${stable(na[k])} -> ${stable(nb[k])}`);
	}
	return lines;
}

const { versions, defaultVersion } = listVersions();
fs.mkdirSync(outDir, { recursive: true });
const snaps = versions.map((v) => snapshot(v));
for (const s of snaps) {
	fs.writeFileSync(path.join(outDir, `snapshot-${s.nodeVersion}.json`), JSON.stringify(s, (k, v) => (typeof v === 'function' ? '[function]' : v), 2));
}
const pkg = require(path.join(__dirname, 'node_modules', 'n8n-nodes-base', 'package.json'));
const wf = require(path.join(__dirname, 'node_modules', 'n8n-workflow', 'package.json'));
const own = require(path.join(__dirname, 'package.json'));
const release = (own.config && own.config.n8nRelease) || 'unknown';
let md = `# Snapshot diff: ${snaps[0].displayName}\n\n`;
md += `Generated by snapshot.js from ${nodeFile}, with the packages of n8n ${release}: n8n-nodes-base ${pkg.version} and n8n-workflow ${wf.version}.\n\n`;
md += `Node versions: ${versions.join(', ')}. Default node version: ${defaultVersion}.\n\n`;
md += `## Node version ${versions[0]}\n\n`;
md += `${Object.keys(snaps[0].properties).length} properties, including nested ones. Credentials: ${snaps[0].credentials.map((c) => c.name).join(', ') || 'none'}.\n\n`;
for (let i = 1; i < snaps.length; i++) {
	md += `## Node version ${versions[i]} (compared with ${versions[i - 1]})\n\n`;
	const lines = diff(snaps[i - 1], snaps[i]);
	md += (lines.length ? lines.join('\n') : '- No differences in properties, credentials, connections or flags.') + '\n\n';
}
fs.writeFileSync(path.join(outDir, 'diff.md'), md);
console.log(`versions=${versions.join(',')} default=${defaultVersion} out=${outDir}`);
