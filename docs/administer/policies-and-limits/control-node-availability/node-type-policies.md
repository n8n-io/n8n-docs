---
description: Use node type policies to control which nodes users can add, publish, and run in an instance or a project.
status: preview
layout:
  description:
    visible: false
---

# Node type policies

Node type policies decide which nodes users can add, publish, and run. They work like all type policies. Refer to [Node and credential policies](./) for how rules, defaults, and instance and project policies combine.

{% hint style="info" %}
**Preview status**

Node type policies are in Preview and may change in future releases. Avoid relying on them in production. Refer to [Understand feature availability](../../understand-feature-availability.md#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

## Node selectors

A node type policy selector matches nodes in one of two ways:

| Selector | Matches | Example |
|----------|---------|---------|
| `{ "kind": "name", "value": "<node-type>" }` | One node type, by its exact name. | `n8n-nodes-base.executeCommand` |
| `{ "kind": "package", "value": "<package-name>" }` | Every node in a package. | `n8n-nodes-base`, `@n8n/n8n-nodes-langchain` |

To find a node's type name, select the node on the canvas and copy it. Paste it into a text editor and read the `type` field.

A `name` rule also matches the tool versions of that node. For example, a rule on `n8n-nodes-base.gmail` also blocks the **Gmail Tool** that AI agents use.

## What users see when a node is blocked in the editor

When a node is blocked in a project, users in that project see:

- **Nodes panel:** blocked nodes don't appear when browsing. They still appear in search, at the end of the list, with a lock. Users can't add them.
- **Canvas:** a blocked node already in a workflow shows a **Restricted** label.
- **Node details:** n8n shows **This node is restricted** in place of the node's parameters. Users can select **Contact instance admin** or **Contact project admin**, depending on which policy blocks the node, or **Replace node**. Refer to [Ask an admin for access to a blocked type](./#ask-an-admin-for-access-to-a-blocked-type) for who the dialog lists.
- **Publish and run:** n8n refuses the action and lists each blocked node type, grouped under **Restricted on this instance** and **Restricted in this project**. Where n8n can find the node, **Show in workflow** selects it. n8n refuses a save in the same way if the save adds a blocked node type that the workflow doesn't already contain.

## What users see when a node is blocked in agents

- **Tool picker:** blocked nodes appear at the end of the list with a lock. Users can't add them. Chat Hub tools work the same way.
- **Chat:** n8n refuses a call to a blocked tool and marks the step as restricted. The agent tells the user what it couldn't do.
- **Save and publish:** n8n refuses to save an agent that adds a blocked tool, and refuses to publish an agent that uses one.
- **AI builders:** if an AI builder adds a blocked node, n8n refuses the save.

## Set a node type policy

To set a node type policy, use the UI for the [instance](set-a-policy-in-the-ui.md) or a [project](set-a-project-policy-in-the-ui.md), or use the [public API](set-a-policy-with-the-api.md).

## Related resources

* [Node and credential policies](./)
* [Credential type policies](credential-type-policies.md)
* [Set an instance policy in the UI](set-a-policy-in-the-ui.md)
* [Set a project policy in the UI](set-a-project-policy-in-the-ui.md)
* [Set a policy with the API](set-a-policy-with-the-api.md)
