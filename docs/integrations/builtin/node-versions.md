---
description: >-
  What a node version is, how to find the node version of a node, what each
  status means, and how to move a workflow to a newer node version.
contentType: explanation
layout:
  description:
    visible: false
---

# Node versions

Use this page to find the node version of a node, check what its status means, and move a workflow to a newer node version.

## How node versions work

n8n nodes have node versions. A new node version can add, rename, or remove parameters, or change how the node behaves. Node pages with a **Node versions** table list each node version, its status, and the n8n release it's available from.

When you add a node, it gets the default node version for that node. The node keeps that node version, even after you update n8n. Existing workflows keep running the way they did, unless a later n8n release removes that node version. A workflow that uses a removed node version fails until you replace the node.

## Find the node version of a node

Open the node and select the **Settings** tab. The node version is at the bottom of the tab.

## Status values

* **Default**: new nodes get this version. Use it unless you have a reason not to.
* **Supported**: existing workflows run. You can't change the node version of an existing node in the editor. To use a newer node version, add a new node and set it up again.
* **Deprecated**: existing workflows run, but you can't edit a node on this version in the editor. To change it, add a new node in its place. Refer to [Deprecated and versioned nodes](deprecated-nodes.md).
* **Removed**: the node version no longer exists in current n8n releases.

## Move to a newer node version

You can't change the node version of an existing node in the editor. To move to a newer node version:

1. Add a new node of the same type. It gets the default node version.
2. Set it up again, and connect it in place of the old node.
3. Delete the old node.

Before you switch, read the node page's **Version history**. Each **Upgrade from** note says what to check in the new node.

## Self-hosted instances on an older n8n release

You can only use node versions available in your release. Compare your n8n version with the **Available from** column in the node page's **Node versions** table.

## Related resources

* [Deprecated and versioned nodes](deprecated-nodes.md): lists of removed, deprecated, and versioned nodes.
