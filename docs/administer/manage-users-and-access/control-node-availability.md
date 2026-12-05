---
description: Use node and credential policies to control which nodes and credentials users can use in an instance or a project.
status: preview
tags:
  - tag: preview
    primary: true
layout:
  description:
    visible: false
---

# Node and credential policies

Node and credential policies are rules that decide which nodes and credentials users can use, for the whole instance or for one project. Node type policies control nodes. Credential type policies control credential types.

{% hint style="info" %}
**Preview status**

Node and credential policies are in Preview and may change in future releases. Avoid relying on them in production.
{% endhint %}

{% hint style="info" %}
**Feature availability**

Node and credential policies are available on:

- **n8n Cloud:** Enterprise
- **Self-hosted:** Enterprise

Node and credential policies are available from n8n 2.45.0. The settings page is available from n8n 3.4.1.
{% endhint %}

An instance owner or admin sets an instance policy. A project admin can then restrict their project further. You manage policies in **Settings** > **Policies** or with the [n8n public API](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy).

Credential type policies work the same way for credential types, such as `slackApi`. This page covers both policy types, including the settings, API, and places where a credential type policy changes what users see.

## How node type policies work

A policy has a list of rules and a default action.

Each rule has:

- `id`: a name for the rule, unique in the policy. n8n reports this ID when the rule blocks a node.
- `action`: `allow`, `deny`, or `delegate`. Only the instance policy accepts `delegate`.
- `selector`: the nodes the rule matches.

A selector matches nodes in one of two ways:

| Selector | Matches | Example |
|----------|---------|---------|
| `{ "kind": "name", "value": "<node-type>" }` | One node type, by its exact name. | `n8n-nodes-base.executeCommand` |
| `{ "kind": "package", "value": "<package-name>" }` | Every node in a package. | `n8n-nodes-base`, `@n8n/n8n-nodes-langchain` |

n8n checks the rules in order and uses the first rule that matches. If no rule matches, n8n uses the policy's `defaultAction`.

To find a node's type name, select the node on the canvas and copy it. Paste it into a text editor and read the `type` field.

A `name` rule also matches the tool versions of that node. For example, a rule on `n8n-nodes-base.gmail` also blocks the **Gmail Tool** that AI agents use.

### Credential-only nodes

Some nodes, such as **VirusTotal** or **Zabbix**, are an **HTTP Request** node with one credential type attached. n8n refuses a node type rule on their generated name, `n8n-creds-base.<credential-type>`. To block one of these nodes, block its credential type with a credential type policy. For example, a rule on `virusTotalApi` hides the **VirusTotal** node and leaves **HTTP Request** available. A rule that blocks **HTTP Request** blocks every credential-only node.

### How instance and project policies combine

n8n evaluates the instance policy first, then the project policy:

| Instance verdict | Result |
|------------------|--------|
| `deny` | The node is blocked. A project can't allow it again. |
| `allow` | The project policy decides. A project can only restrict further. |
| `delegate` | The node is blocked unless the project has an explicit `allow` rule for it. The project's `defaultAction` doesn't count. |

Use `delegate` for nodes you want blocked by default but that a project admin can turn on for their project. Only the instance policy accepts `delegate`.

Without any policy, every node is available.

Use a policy to block nodes per project and keep them installed. On self-hosted instances, use [`NODES_EXCLUDE`](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/security/block-specific-nodes) to remove nodes from the whole instance.

## Set a policy in settings

Instance owners and admins can manage policies in the settings. Project admins can't open these pages. They manage their project's policy with the API.

1. Go to **Settings** > **Policies**.
2. Under **Access control**, select **Node and credential policies**.

The page has two parts:

- **Global:** the instance policy, with a count of the restricted nodes and credentials.
- **Projects:** the team projects that have their own policy.

### Set node and credential access for the instance

Under **Global**, select **Global instance policy**. The **Nodes** tab lists every node type, and the **Credentials** tab lists every credential type. Search the list, or filter it by access and by source (built-in or community).

Each row has an **Access** setting:

| Access | Policy action |
|--------|---------------|
| **Allowed** | `allow` |
| **Restricted** | `deny` |
| **Open to project opt-in** | `delegate` |

A change applies at once. If you restrict a type that workflows use, n8n first shows how many workflows use it and asks you to confirm. Users can't publish workflows that use it. Published workflows stay published, but their runs fail.

A node and its trigger are separate node types, so each one has its own row. For example, restricting **Slack** doesn't restrict **Slack Trigger**. The tool versions of a node that n8n generates, such as **Slack Tool**, have no row. They follow their base node. A tool node that isn't a generated version, such as **Code Tool**, has its own row.

### Review related nodes and credentials

Select a row on the **Nodes** tab to open the node's access dialog. The **Related nodes and credentials** tab lists:

- The node's trigger and other nodes that use the same product credential.
- The credential types the node uses. General authentication types, such as **Header Auth**, aren't listed.

Each item has its own **Access** setting, which also applies at once. Nothing cascades: restricting a node doesn't change its trigger or its credential types.

**HTTP Request** and **GraphQL** can call almost any API with a credential for that API, so the dialog shows a message instead of a list. To control which APIs they can call, restrict credential types on the **Credentials** tab.

### Set a policy for a project

1. On the policies page, select **Add project policy**.
2. Choose a team project. Personal projects always follow the instance policy.
3. On the project's policy page, restrict nodes and credentials for this project, or turn on the ones the instance left open to project opt-in.

A new project policy has no rules, so the project starts with the access the instance policy gives.

The settings page can't change a policy that has several attached policy documents, or one that other scopes share. Use the API for these policies. If another admin changes the policy while you have the page open, n8n doesn't save your change and shows the current policy.

## Set a policy with the API

### Authentication and permissions

Send an API key in the `X-N8N-API-KEY` header. The key needs the `nodeTypePolicy:manage` scope. Refer to [Create an API key](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/authentication#create-an-api-key).

| Endpoint | Who can call it |
|----------|-----------------|
| `GET` and `PUT /api/v1/node-type-policies/instance` | Instance owners and admins |
| `GET` and `PUT /api/v1/node-type-policies/projects/<project-id>` | Instance owners and admins, and admins of that project |

To find a project ID, open the project in n8n. The ID is the part of the URL after `/projects/`.

Credential type policies use matching endpoints under `/api/v1/credential-type-policies/`. The key needs the `credentialTypePolicy:manage` scope.

### Read, change, then write the policy

Every policy has a `version`. A `PUT` must send the version you last read. This stops two admins from overwriting each other's changes.

To change a policy:

1. Read the current policy with `GET` for the [instance](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy#get-node-type-policies-instance) or a [project](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy#get-node-type-policies-projects-projectid).
2. Change the `rules` or the `defaultAction`.
3. Send the whole policy back with `PUT` for the [instance](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy#put-node-type-policies-instance) or a [project](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy#put-node-type-policies-projects-projectid), with the same `version`.

A policy that was never set returns `version: 0`, so the first `PUT` sends `0`. If someone changed the policy after you read it, n8n returns `409 Conflict`. Read the policy again and retry.

A `PUT` also returns `409 Conflict` if the scope has more than one attached policy, or if its policy is shared with another scope. In that case, update the shared policy or the scope's attachments instead. Refer to [Share one policy across scopes](#share-one-policy-across-scopes).

A `PUT` replaces every rule in the policy. To add one rule, send the existing rules plus the new one.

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

The response returns the saved policy with its new `version`. It can also include `warnings`, which list rules that an earlier rule already covers. n8n never reaches those rules. The change takes effect within about one second.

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

### Share one policy across scopes

The `/node-type-policies/policies` and `/node-type-policies/scopes/<scope-id>/attachments` endpoints let instance admins reuse one set of rules in more than one project. Most setups don't need them. Only instance owners and admins can call them, also for a project scope.

A `GET` on the attachments endpoint returns the attached policies and the `version` that the `PUT` needs. Both the `GET` and the `PUT` return the attachments in the order n8n evaluates them: floor attachments first, then by ascending `priority`. Refer to the [Endpoint reference](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy) for details.

## What users see when a node is blocked in the editor

When a node is blocked in a project, users in that project see:

- **Nodes panel:** blocked nodes don't appear when browsing. They still appear in search, at the end of the list, with a lock. Users can't add them.
- **Command bar:** blocked nodes appear at the end of the list, with a lock and a line that says where they're restricted. Hover or move to the row to see why. Press **Enter** on the row to contact an admin.
- **Canvas:** a blocked node already in a workflow shows a restricted label. From n8n 3.4.1, a node that uses a credential of a blocked credential type shows a warning icon. Hover it to see the credential type and where it's restricted.
- **Node details:** the parameters are read-only. Users can contact an admin or replace the node.
- **Paste and import:** after a paste, a file import, or a URL import, n8n shows a warning that lists the blocked nodes and credential types, grouped by instance or project.
- **Templates:** a template page shows a callout that names the blocked nodes, and greys their icons. After **Try template**, the setup panel shows a **Restricted** card for each blocked node, with a contact action and **Replace node**.
- **Publish and run:** n8n refuses the action and shows a message that lists each blocked node, with a link to find it in the workflow. n8n refuses a save in the same way if the save adds a blocked node.

When a policy blocks a credential type, or every node that can use a credential, users also see:

- **Credentials list:** the credential's card is dimmed and has a **Restricted** badge. Use the **Can't be used** filter to list these credentials.
- **Credential details:** a callout names the credential type and where it's restricted, with a button to contact an admin.

Admins also see a **Restricted** badge on a package in **Settings** > **Community nodes** when the instance policy blocks one of its nodes. Hover the badge to see the blocked nodes.

### Who users contact

The contact action sends users to the people who can lift the block:

| Block | Users contact |
|-------|---------------|
| The instance policy blocks the node. | Instance owners and admins |
| The project policy blocks the node. | Project admins |
| The instance policy delegates the node and the project hasn't allowed it. | Project admins |

If the project has no project admin, n8n lists the instance owners and admins. Personal projects have no project admin, so users always contact instance owners and admins there.

## What users see when a node is blocked in agents

- **Tool picker:** blocked nodes appear at the end of the list with a lock. Users can't add them.
- **Tool settings:** a tool that users added before the block opens read-only, with a callout that explains the block. Users can't save it, but they can remove it.
- **Model picker:** a model provider is disabled, with a lock, when a policy blocks every credential type of that provider. An agent that already uses the provider shows a **Restricted** badge.
- **Chat:** n8n refuses a call to a blocked tool and marks the step as restricted. The agent tells the user what it couldn't do.
- **Save, preview, and publish:** n8n refuses to save an agent that adds a blocked tool. A blocked tool or MCP server shows a lock in the agent builder, and n8n blocks **Preview** and **Publish** until you remove it. This includes disabled tools. A rule on the **MCP Client Tool** node (`@n8n/n8n-nodes-langchain.mcpClientTool`) also blocks MCP servers.
- **AI builders:** the **Agent Builder** can suggest a blocked node. n8n then refuses the save. The same applies to n8n Assistant, which has Limited enterprise readiness.

In **Manage tools**, a blocked Chat Hub tool has a lock and users can't turn it on. Its settings open read-only, and users can remove it.

## Workflows that already use a blocked node

A new policy doesn't change existing workflows, but it limits what users can do with them:

| Action | Result |
|--------|--------|
| Open and edit | Allowed. |
| Save | Allowed, as long as the save doesn't add a new blocked node type. |
| Publish | Refused. |
| Run, including from a trigger or as a sub-workflow | Refused. n8n records the run as a failed execution. |
| Move a workflow, folder, or credential to another project | Allowed. The **Move** dialog warns first if the target project blocks a node or credential type the content uses. If the target project blocks a published workflow, n8n moves it as unpublished and shows a notice that names it afterward. |
| Delete a user or project and transfer their content | Refused if the target project blocks a node or credential type that any of the content uses. |

Published workflows stay published, but their executions fail until you allow the node or remove it from the workflow.

A disabled node still counts. Users can't add a blocked node as disabled and turn it on later.

### Find workflows that won't run

On the **Overview** page or a project's workflows list, open the filters and select **Won't execute**. The list shows the published workflows that a blocked node stops from running, across all folders. A workflow stays in this list until you allow the blocked node or remove it from the workflow, then publish it again.

### Source control pulls

A pull skips each workflow or credential that a policy blocks, and pulls the rest. Before you pull, the pull dialog shows:

- A banner with the number of items that n8n won't pull.
- A **Not pulled · blocked by policy** group on each tab. Hover an item's badge to see the blocked node or credential types.
- A **Pull** button with the number of items n8n pulls. The button is off if a policy blocks every item.

If n8n can't check some items against the policies, a separate warning says the pull may fail. The workflow in Git and in n8n stay different until you allow the node or remove it.

## Limitations

- **Project admins use the API:** only instance owners and admins can open the settings pages.
- **No wildcards:** a `name` rule matches one exact node type. To match many nodes, use a `package` rule.
- **`package` rules need an installed package:** n8n rejects a `package` rule for a package that isn't installed. A `name` rule doesn't have this limit, so you can block a community node before anyone installs it.
- **No nodes are exempt:** if a policy denies by default, it also blocks nodes like **Manual Trigger** and **Sticky Note**. Add `allow` rules for every node your users need.
- **Not a data boundary:** blocking a node doesn't block the service behind it. Users can still reach the same API with the **HTTP Request** or **Code** node. On self-hosted instances, to stop n8n from loading a node at all, use [`NODES_EXCLUDE`](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/security/block-specific-nodes).
- **Sub-workflows inside node parameters:** n8n doesn't check nodes in a sub-workflow that's defined inside another node's parameters.
- **Turning the feature off:** on self-hosted instances, policies load by default. To turn them off, add `type-availability-policies` to `N8N_DISABLED_MODULES` on the main instance and on every worker. If you set it on only some of them, the others still enforce the policies.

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
* [Endpoint reference](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy)
