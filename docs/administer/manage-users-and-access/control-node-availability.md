---
description: Use node type policies and credential type policies to control which nodes and credential types users can use in an instance or a project.
status: preview
tags:
  - tag: preview
    primary: true
layout:
  description:
    visible: false
---

# Control node and credential availability with type policies

Type policies are rules that decide which nodes and which credential types users can use, for the whole instance or for one project.

There are two kinds of policy:

- **Node type policies** control which nodes users can add, publish, and run.
- **Credential type policies** control which credential types workflows can use.

{% hint style="info" %}
**Preview status**

Node type policies and credential type policies are in Preview and may change in future releases. Avoid relying on them in production.
{% endhint %}

{% hint style="info" %}
**Feature availability**

Type policies are available on:

- **n8n Cloud:** Enterprise
- **Self-hosted:** Enterprise

Node type policies are available from n8n 2.45.0. Credential type policies, with the restrictions that builders see in the editor, are available from n8n 2.50.0.
{% endhint %}

An instance owner or admin sets an instance policy. A project admin can then restrict their project further. You can manage [node type policies](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy) and [credential type policies](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/credential-type-policy) with the n8n public API.

## How type policies work

A policy has a list of rules and a default action. Both kinds of policy work in the same way. They differ in what a rule matches.

Each rule has:

- `id`: a name for the rule, unique in the policy. n8n reports this ID when the rule blocks a node or a credential type.
- `action`: `allow`, `deny`, or `delegate`. Only the instance policy accepts `delegate`.
- `selector`: the nodes or credential types the rule matches.

n8n checks the rules in order and uses the first rule that matches. If no rule matches, n8n uses the policy's `defaultAction`.

### Node selectors

A node type policy selector matches nodes in one of two ways:

| Selector | Matches | Example |
|----------|---------|---------|
| `{ "kind": "name", "value": "<node-type>" }` | One node type, by its exact name. | `n8n-nodes-base.executeCommand` |
| `{ "kind": "package", "value": "<package-name>" }` | Every node in a package. | `n8n-nodes-base`, `@n8n/n8n-nodes-langchain` |

To find a node's type name, select the node on the canvas and copy it. Paste it into a text editor and read the `type` field.

A `name` rule also matches the tool versions of that node. For example, a rule on `n8n-nodes-base.gmail` also blocks the **Gmail Tool** that AI agents use.

### Credential selectors

A credential type policy selector matches credential types in one of three ways:

| Selector | Matches | Example |
|----------|---------|---------|
| `{ "kind": "name", "value": "<credential-type>" }` | One credential type, by its exact name. | `slackApi` |
| `{ "kind": "package", "value": "<package-name>" }` | Every credential type in a package. | `n8n-nodes-base` |
| `{ "kind": "extends", "value": "<credential-type>" }` | A credential type and every type built on it, at any depth. | `oAuth2Api` |

Only credential type policies accept the `extends` selector. A rule with `extends` in a node type policy is rejected.

An `extends` rule on `oAuth2Api` matches `googleOAuth2Api`, `googleSheetsOAuth2Api`, and every other OAuth2 credential type. A `name` rule on `oAuth2Api` matches only the generic OAuth2 credential.

Rule order still decides. An `allow` rule for `googleSheetsOAuth2Api` placed before a `deny` rule with `extends` on `oAuth2Api` keeps Google Sheets credentials usable. Placed after it, the `allow` rule never matches, and the response to your `PUT` includes a `shadowed` warning.

To find a credential type's name, copy a node that uses the credential and paste it into a text editor. The key in the node's `credentials` field is the credential type name.

### How instance and project policies combine

n8n evaluates the instance policy first, then the project policy:

| Instance verdict | Result |
|------------------|--------|
| `deny` | The node or credential type is blocked. A project can't allow it again. |
| `allow` | The project policy decides. A project can only restrict further. |
| `delegate` | The node or credential type is blocked unless the project has an explicit `allow` rule for it. The project's `defaultAction` doesn't count. |

Use `delegate` for nodes or credential types you want blocked by default but that a project admin can turn on for their project. Only the instance policy accepts `delegate`.

A personal project always follows the instance policy. You can't set a policy for a personal project.

Without any policy, every node and every credential type is available.

Use a policy to block nodes per project and keep them installed. On self-hosted instances, use [`NODES_EXCLUDE`](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/security/block-specific-nodes) to remove nodes from the whole instance.

### Node and credential type policies are independent

n8n checks a node type policy and a credential type policy separately. If either one blocks something in a workflow, n8n blocks the workflow. A rule in one policy never allows what a rule in the other policy blocks.

For example, a credential type policy that blocks `slackApi` has these effects:

- The **Slack** node can't use a `slackApi` credential.
- An **HTTP Request** node that uses the same `slackApi` credential can't use it either.

A node type policy that blocks only the **Slack** node doesn't have the second effect. The **HTTP Request** node can still use the credential. To stop every use of a credential type, block the credential type.

### Credential-only nodes

Some nodes, such as **VirusTotal**, **Sysdig**, and **Zabbix**, are an **HTTP Request** node with one credential type attached. n8n shows such a node only if both the **HTTP Request** node and its credential type are available.

To hide one of these nodes, write a credential type rule for its credential type. For example, a rule on `virusTotalApi` hides the **VirusTotal** node and leaves **HTTP Request** and **Sysdig** in place. n8n rejects a node type rule on `n8n-creds-base.*` for these nodes. Write a credential type rule instead.

## Set a policy with the API

### Authentication and permissions

Send an API key in the `X-N8N-API-KEY` header. The key needs the scope for the kind of policy you change. Refer to [Create an API key](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/authentication#create-an-api-key).

| Policy | Scope | Endpoints |
|--------|-------|-----------|
| Node type policy | `nodeTypePolicy:manage` | `/api/v1/node-type-policies` |
| Credential type policy | `credentialTypePolicy:manage` | `/api/v1/credential-type-policies` |

Both kinds have the same endpoints. Replace the path prefix to switch between them.

| Endpoint | Who can call it |
|----------|-----------------|
| `GET` and `PUT /instance` | Instance owners and admins |
| `GET` and `PUT /projects/<project-id>` | Instance owners and admins, and admins of that project |

To find a project ID, open the project in n8n. The ID is the part of the URL after `/projects/`.

The endpoints return `503 Service Unavailable` if policies are turned off on the instance. A `PUT` for a personal project returns `400 Bad Request`.

### Read, change, then write the policy

Every policy has a `version`. A `PUT` must send the version you last read. This stops two admins from overwriting each other's changes.

To change a policy:

1. Read the current policy with `GET` for the instance or a project. For credential type policies, use the [instance](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/credential-type-policy#get-credential-type-policies-instance) or [project](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/credential-type-policy#get-credential-type-policies-projects-projectid) endpoint. For node type policies, use the [instance](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy#get-node-type-policies-instance) or [project](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy#get-node-type-policies-projects-projectid) endpoint.
2. Change the `rules` or the `defaultAction`.
3. Send the whole policy back with `PUT` and the same `version`.

A policy that was never set returns `version: 0`, so the first `PUT` sends `0`. If someone changed the policy after you read it, n8n returns `409 Conflict`. Read the policy again and retry.

A `PUT` also returns `409 Conflict` if the scope has more than one attached policy, or if its policy is shared with another scope. In that case, update the shared policy or the scope's attachments instead. Refer to [Share one policy across scopes](#share-one-policy-across-scopes).

A `PUT` replaces every rule in the policy. To add one rule, send the existing rules plus the new one.

The response returns the saved policy with its new `version`. It can also include `warnings`. A warning lists a rule that an earlier rule already covers, or a rule for a node, package, or credential type that isn't installed on the instance. n8n saves such a rule. The change takes effect within about one second.

### Example: Block nodes for the whole instance

This instance policy blocks the **Execute Command** node and lets project admins turn on the **SSH** node for their own project. Send it with [`PUT /node-type-policies/instance`](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy#put-node-type-policies-instance), with the current `version`:

```json
{
	"version": 0,
	"defaultAction": "allow",
	"rules": [
		{
			"id": "block-execute-command",
			"action": "deny",
			"selector": { "kind": "name", "value": "n8n-nodes-base.executeCommand" }
		},
		{
			"id": "ssh-on-request",
			"action": "delegate",
			"selector": { "kind": "name", "value": "n8n-nodes-base.ssh" }
		}
	]
}
```

### Example: Turn on a delegated node in one project

The instance policy above delegates the **SSH** node. This project policy turns it on for one project. Send it with [`PUT /node-type-policies/projects/<project-id>`](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy#put-node-type-policies-projects-projectid), with the current `version`:

```json
{
	"version": 0,
	"defaultAction": "allow",
	"rules": [
		{
			"id": "allow-ssh",
			"action": "allow",
			"selector": { "kind": "name", "value": "n8n-nodes-base.ssh" }
		}
	]
}
```

The `allow` rule is necessary. The project's `defaultAction: allow` doesn't turn on a delegated node.

### Example: Block credential types for the whole instance

This instance policy blocks every OAuth2 credential type except Google Sheets, blocks the `slackApi` credential type, and lets project admins turn on `githubApi` for their own project. Send it with [`PUT /credential-type-policies/instance`](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/credential-type-policy#put-credential-type-policies-instance), with the current `version`:

```json
{
	"version": 0,
	"defaultAction": "allow",
	"rules": [
		{
			"id": "allow-google-sheets",
			"action": "allow",
			"selector": { "kind": "name", "value": "googleSheetsOAuth2Api" }
		},
		{
			"id": "block-oauth2",
			"action": "deny",
			"selector": { "kind": "extends", "value": "oAuth2Api" }
		},
		{
			"id": "block-slack",
			"action": "deny",
			"selector": { "kind": "name", "value": "slackApi" }
		},
		{
			"id": "github-on-request",
			"action": "delegate",
			"selector": { "kind": "name", "value": "githubApi" }
		}
	]
}
```

The `allow` rule comes first. n8n uses the first rule that matches, so the `deny` rule never reaches `googleSheetsOAuth2Api`.

### Example: Turn on a delegated credential type in one project

The instance policy above delegates `githubApi`. This project policy turns it on for one project. Send it with [`PUT /credential-type-policies/projects/<project-id>`](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/credential-type-policy#put-credential-type-policies-projects-projectid), with the current `version`:

```json
{
	"version": 0,
	"defaultAction": "allow",
	"rules": [
		{
			"id": "allow-github",
			"action": "allow",
			"selector": { "kind": "name", "value": "githubApi" }
		}
	]
}
```

The `allow` rule is necessary. The project's `defaultAction: allow` doesn't turn on a delegated credential type.

### Share one policy across scopes

The `/policies` and `/scopes/<scope-id>/attachments` endpoints, under both `/node-type-policies` and `/credential-type-policies`, let instance admins reuse one set of rules in more than one project. Most setups don't need them. A `GET` on the attachments endpoint returns the attached policies and the `version` that the `PUT` needs. Refer to the endpoint reference for [node type policies](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy) and [credential type policies](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/credential-type-policy) for details.

## Where n8n checks type policies

n8n checks node types and credential types at these points:

| Point | Node type policy | Credential type policy |
|-------|------------------|------------------------|
| Save a workflow | Refused if the save adds a blocked node type. | Refused if the save adds a blocked credential type. |
| Publish a workflow | Refused if the workflow has a blocked node type. | Refused if a node uses a blocked credential type. |
| Run a workflow, including from a trigger or as a sub-workflow | Refused. n8n records a failed execution. | Refused. n8n records a failed execution. |
| Move a workflow to another project | Checked against the target project's policy. | Checked against the target project's policy. |
| Import a workflow | Checked against the project that receives it. | Checked against the project that receives it. |
| Create a credential | Not checked. | Refused if the type is blocked. |
| Change the type of a credential | Not checked. | Refused if the new type is blocked. |
| Move a credential to another project | Not checked. | Checked against the target project's policy. |
| Use a credential | Refused if the node that asks for it is blocked. | Refused if the credential's type is blocked, for any node. |

n8n checks a credential type each time something uses the credential. This includes:

- A workflow run.
- A node that loads options for a parameter, such as a dropdown.
- The credential test.
- OAuth sign-in.

A credential type policy doesn't check the node that asks for the credential. A node type policy doesn't check the type of the credential.

How n8n handles an import depends on where it comes from:

- **Editor:** n8n shows a warning that lists the blocked nodes and credential types. The later save is refused.
- **Package import:** n8n refuses the whole package.
- **Source control pull:** n8n skips the workflow and reports it in the pull result.

## What users see when a node is blocked in the editor

When a node is blocked in a project, users in that project see:

- **Nodes panel:** blocked nodes don't appear when browsing. They still appear in search, at the end of the list, with a lock. Users can't add them.
- **Canvas:** a blocked node already in a workflow shows a restricted label.
- **Node details:** the parameters are read-only. Users can contact an instance admin or replace the node.
- **Publish and run:** n8n refuses the action and shows a message that lists each blocked node, with a link to find it in the workflow. n8n refuses a save in the same way if the save adds a blocked node.

## What users see when a credential type is blocked

When a credential type is blocked in a project, users in that project see:

- **Credential lists:** credentials of a blocked type show a **Restricted** label. The **Can't be used** filter lists them.
- **Credential pickers:** in a node's credential dropdown, credentials of a blocked type show a lock and users can't select them. Users can't create a new credential of that type from the dropdown. In the credential type picker, a blocked type shows **Restricted on this instance** or **Restricted in this project**.
- **Credential modal:** a callout at the top of the modal says that the credential type is restricted and that workflows can't use it. The callout names the reason:
  - The credential type is restricted on the instance.
  - The credential type is restricted in this project.
  - The credential type needs approval in this project. A project admin can allow it.
- **Create a credential:** n8n refuses to create a credential of a blocked type.
- **Publish and run:** n8n refuses the action and lists each blocked credential type.

A credential also shows as restricted when a node policy blocks every node that can use it. In this case, you can create the credential, but workflows can't use it.

## What users see when a node is blocked in agents

- **Tool picker:** blocked nodes appear at the end of the list with a lock. Users can't add them. Chat Hub tools work the same way.
- **Chat:** n8n refuses a call to a blocked tool and marks the step as restricted. The agent tells the user what it couldn't do.
- **Save and publish:** n8n refuses to save an agent that adds a blocked tool, and refuses to publish an agent that uses one.
- **AI builders:** the **Agent Builder** can suggest a blocked node. n8n then refuses the save. The same applies to n8n Assistant, which has Limited enterprise readiness.

## Workflows and credentials that already use a blocked type

A new policy doesn't change existing workflows or credentials, but it limits what users can do with them.

For a workflow that has a blocked node or credential type:

| Action | Result |
|--------|--------|
| Open and edit | Allowed. |
| Save | Allowed, as long as the save doesn't add a new blocked node type or credential type. |
| Publish | Refused. |
| Run, including from a trigger or as a sub-workflow | Refused. n8n records the run as a failed execution. |
| Move to another project | Checked against the target project's policy. |

Published workflows stay published, but their executions fail until you allow the node or credential type, or remove it from the workflow.

A disabled node still counts. Users can't add a blocked node as disabled and turn it on later.

For a credential of a blocked type:

| Action | Result |
|--------|--------|
| See it in lists | Allowed. The credential shows a **Restricted** label. |
| Open it, rename it, and edit its fields | Allowed, as long as the credential type doesn't change. |
| Change its type to a blocked type | Refused. |
| Test it, or use it in a workflow | Refused. |
| Sign in with OAuth | Refused if the instance policy blocks the type. Refer to the [limitation for OAuth sign-in](#limitations). |
| Move it to another project | Checked against the target project's policy. |

## Limitations

- **No wildcards:** a `name` rule matches one exact node type or credential type. To match many, use a `package` rule or, for credential types, an `extends` rule.
- **Rules for types that aren't installed:** n8n saves a rule for a package, node, or credential type that isn't installed and returns a `notLoaded` warning. For example, you can block a community node before anyone installs it. n8n rejects only a `package` rule on `n8n-creds-base`.
- **No nodes are exempt:** if a node type policy denies by default, it also blocks nodes like **Manual Trigger** and **Sticky Note**. Add `allow` rules for every node your users need.
- **Not a data boundary:** a policy limits what workflows can do in n8n. It doesn't block the service behind a node or a credential type.
  - **Node type policy:** blocking a node doesn't block the service behind it. Users can still reach the same API with the **HTTP Request** or **Code** node.
  - **Credential type policy:** blocking a credential type stops workflows from using stored credentials of that type, also in the **HTTP Request** node. Users can still reach the same API with a token that they enter in the **HTTP Request** or **Code** node, or with a generic credential type such as header authentication.
  - On self-hosted instances, to stop n8n from loading a node at all, use [`NODES_EXCLUDE`](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/security/block-specific-nodes).
- **OAuth sign-in ignores the project policy:** n8n doesn't use the credential's project when it checks OAuth sign-in. It uses only the instance policy. A project policy that blocks an OAuth credential type doesn't stop the sign-in, but the credential still can't be used. If the instance policy delegates an OAuth credential type, sign-in fails even when the project allows the type.
- **Source control pulls:** n8n skips a pulled workflow that uses a blocked node or credential type and reports it in the pull result. The workflow in Git and in n8n stay different until you allow the node or credential type, or remove it.
- **Sub-workflows inside node parameters:** n8n doesn't check nodes in a sub-workflow that's defined inside another node's parameters.

## Related resources

* [Manage users and access](./)
* [Set up user management](manage-users/set-up-user-management.md)
* [Add and remove users](manage-users/add-and-remove-users.md)
* [Understand instance roles](set-permissions-and-roles-rbac/understand-instance-roles.md)
* [Set permissions and roles (RBAC)](set-permissions-and-roles-rbac/README.md)
* [Verify user identity](verify-user-identity/README.md)
* [Follow best practices](follow-best-practices.md)
* [Organize work in projects](organize-work-in-projects/README.md)
* [Block specific nodes](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/security/block-specific-nodes)
* [Node type policy endpoint reference](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy)
* [Credential type policy endpoint reference](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/credential-type-policy)
