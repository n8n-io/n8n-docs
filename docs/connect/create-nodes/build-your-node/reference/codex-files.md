---
contentType: reference
nodeTitle: Codex files
originalFilePath: integrations/creating-nodes/build/reference/node-codex-files.md
originalUrl: >-
  https://docs.n8n.io/integrations/creating-nodes/build/reference/node-codex-files
url: 'https://docs.n8n.io/connect/create-nodes/build-your-node/reference/codex-files'
layout:
  description:
    visible: false
---

# Node codex files <a href="#node-codex-files" id="node-codex-files"></a>

The codex file contains metadata about your node. This file is the JSON file at the root of your node. For example, the [`GithubIssues.node.json`](https://github.com/n8n-io/n8n-nodes-starter/blob/master/nodes/GithubIssues/GithubIssues.node.json) file in the n8n starter. 

The codex filename must match the node base filename. For example, for a node base file named `GithubIssues.node.ts`, name the codex `GithubIssues.node.json`.

| Parameter | Required | Description |
| -------- | -------- | ----------- |
| `node`    | Yes | Identifies the node, in the format `<package-name>.<node-name>`. See [Node identifier](#node-identifier). |
| `nodeVersion` | Yes | The version of your node, for example `"1.0"`. See [Node version](#node-version). |
| `codexVersion` | Yes | The codex file version. The current version is `"1.0"`. |
| `resources` | Yes | Links to your node documentation. See [Documentation links](#documentation-links). |
| `categories` | No | The categories n8n adds your node to in the nodes panel. See [Node categories](#node-categories). |
| `subcategories` | No | The subcategories of your node within a category. See [AI subcategories](#ai-subcategories). |
| `alias` | No | An array of extra search terms. Users find your node in the nodes panel when they search for any of them, for example `["issues", "bug tracker"]` for the GitHub Issues node. |

## Example codex file <a href="#example-codex-file" id="example-codex-file"></a>

This codex file belongs to the GitHub Issues node from the n8n starter, a node named `githubIssues`, published in a package named `n8n-nodes-github-issues`:

```json
{
	"node": "n8n-nodes-github-issues.githubIssues",
	"nodeVersion": "1.0",
	"codexVersion": "1.0",
	"categories": ["Development"],
	"alias": ["issues", "bug tracker"],
	"resources": {
		"primaryDocumentation": [
			{
				"url": "https://github.com/<your-org>/n8n-nodes-github-issues#readme"
			}
		],
		"credentialDocumentation": [
			{
				"url": "https://github.com/<your-org>/n8n-nodes-github-issues#credentials"
			}
		]
	}
}
```

## Node identifier <a href="#node-identifier" id="node-identifier"></a>

The `node` field identifies your node, in the format `<package-name>.<node-name>`:

* `<package-name>` is the `name` in your `package.json`, which starts with `n8n-nodes-` or `@<scope>/n8n-nodes-`.
* `<node-name>` is the `name` in your main node file.

For example, if you publish the GitHub Issues node in a package named `n8n-nodes-github-issues`, the `name` in `GithubIssues.node.ts` is `githubIssues`, so `node` is `n8n-nodes-github-issues.githubIssues`.

A package can contain more than one node, for example an action node and its trigger. The `<node-name>` part tells them apart, so each node's codex file has a different value, such as `n8n-nodes-github-issues.githubIssues` and `n8n-nodes-github-issues.githubIssuesTrigger`. n8n's built-in nodes use the same format, for example `n8n-nodes-base.github` and `n8n-nodes-base.githubTrigger`.

## Node version <a href="#node-version" id="node-version"></a>

The `nodeVersion` field should have the same value as the `version` parameter in your main node file, written as a string with a decimal, for example `"1.0"` or `"2.1"`. It's the version of your node, not the `version` in your `package.json`.

If your node has more than one version, use its `defaultVersion`. If it doesn't set one, use the highest version. For example, for a node with `version: [1, 2]`, set `"nodeVersion": "2.0"`.

## Documentation links <a href="#documentation-links" id="documentation-links"></a>

The `resources` object holds the links to your node documentation:

| Field | Description |
| ----- | ----------- |
| `primaryDocumentation` | The documentation of your node. n8n uses the first link as the help link of your node in the GUI, unless your node's description sets a `documentationUrl` that starts with `http`. |
| `credentialDocumentation` | The documentation of your node's credentials. n8n doesn't show this link in the GUI. To give your credentials a help link, set `documentationUrl` in your credentials file. |

Each field is an array of objects with a `url`, for example `[{ "url": "https://github.com/<your-org>/n8n-nodes-github-issues#readme" }]`.

{% hint style="warning" %}
Always include the `resources` object in your codex file, even if your node has no documentation yet. If it's missing, n8n ignores the whole codex file, so your node also loses its categories, subcategories, and search terms.
{% endhint %}

## Node categories <a href="#node-categories" id="node-categories"></a>

You can define one or more categories in your node configuration JSON. This helps n8n put the node in the correct category in the nodes panel.

Choose from these categories:

* Data & Storage
* Finance & Accounting
* Marketing & Content
* Productivity
* Miscellaneous
* Sales
* Development
* Analytics
* Communication
* Utility
* AI

You must match the syntax. For example, `Data & Storage` not `data and storage`.

### AI subcategories <a href="#ai-subcategories" id="ai-subcategories"></a>

The `subcategories` field is an object with a category name as the key and an array of subcategories as the value. Community nodes use it for the `AI` category. If your node is in the `AI` category, set `subcategories.AI` to one or more of these subcategories:

* `Agents`
* `Chains`
* `Language Models`
* `Memory`
* `Output Parsers`
* `Tools`
* `Vector Stores`
* `Retrievers`
* `Rerankers`
* `Embeddings`
* `Document Loaders`
* `Text Splitters`
* `Root Nodes`
* `Model Context Protocol`
* `Human in the Loop`
* `Evaluation`
* `Miscellaneous`

You must match the syntax, as with categories. An AI node that runs in the main workflow, rather than as a sub-node of another node, also needs `Root Nodes` to appear in the regular nodes panel search. For example:

```json
{
	"categories": ["AI"],
	"subcategories": {
		"AI": ["Agents", "Root Nodes"]
	}
}
```

## Related resources

* [Node building reference](./)
