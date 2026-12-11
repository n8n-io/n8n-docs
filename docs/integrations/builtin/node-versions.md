---
description: >-
  What a node version is, how to find which node version a node uses, what
  each status and change type means, and how to move a workflow to a newer node
  version.
contentType: explanation
layout:
  description:
    visible: false
---

# Node versions

Use this page to find which node version a node uses, check what its status means, and move a workflow to a newer node version.

## How node versions work

n8n nodes have node versions. A new node version can add, rename, or remove parameters, or change how the node behaves. Node pages with a **Node versions** table list each node version, its status, and the n8n release it's available from.

Node versions have their own numbers, apart from n8n versions. Each node version ships in an n8n release, so your n8n version decides which node versions you can use.

When you add a node, it gets the default node version for that node. The node keeps that node version, even after you update n8n. Existing workflows keep running the way they did, unless a later n8n release removes that node version. A workflow that uses a removed node version fails until you replace the node.

## Find which node version a node uses

Open the node and select the **Settings** tab. The node version is at the bottom of the tab.

## Status values

Each node keeps the node version it had when you added it. In the editor, you can't switch an existing node to another node version. To move to another node version, add a new node in its place and set it up again.

* **Default**: the node version that new nodes get. Use it unless you need a feature or behavior of an older node version.
* **Supported**: an older node version that still works. Workflows that already use it keep running, and you can edit its settings. New features may only arrive in newer node versions.
* **Deprecated**: a node version n8n plans to remove. Workflows that already use it keep running, but the editor locks the node, so you can't change its settings. Replace it with a node on a newer node version. Refer to [Deprecated and versioned nodes](deprecated-nodes.md).
* **Removed**: the node version doesn't exist in current n8n releases. Workflows that use it don't run on current releases until you replace the node.

## Change types

Each row in a **Node versions** table and each entry in a **Version history** starts with one or more change types from this list. The same labels mark changes that came without a new node version.

* **Initial**: the first node version of the node.
* **Breaking**: existing settings work differently or no longer exist, so a workflow may need changes after you switch.
* **Behavior changed**: the same settings give a different result.
* **Default changed**: a setting has a new default value in new nodes.
* **Output changed**: the items the node outputs have a different shape or content.
* **Connections changed**: the node has a different number of inputs or outputs.
* **Authentication changed**: the ways the node can authenticate changed.
* **Added**: a new parameter, option, operation, or mode.
* **Removed**: the node version drops a parameter, option, operation, or mode.
* **Renamed**: a parameter or option has a new name or a new place in the node.
* **Security**: the change fixes a security issue.

## Move to a newer node version

In the editor, you can't switch an existing node to another node version. To move to a newer node version:

1. Add a new node of the same type. It gets the default node version.
2. Set it up again, and connect it in place of the old node.
3. Delete the old node.

Before you switch, read the node page's **Version history**. Each **Upgrade from** note says what to check in the new node.

## Self-hosted instances on an older n8n release

You can only use node versions available in your release. Compare your n8n version with the **Available from** column in the node page's **Node versions** table.

## Related resources

* [Deprecated and versioned nodes](deprecated-nodes.md): lists of removed, deprecated, and versioned nodes.
