---
title: Code node documentation
description: >-
  Documentation for the Code node in n8n, a workflow automation platform.
  Includes guidance on usage, and links to examples.
contentType:
  - integration
  - reference
priority: critical
tags:
  - code node
  - code
hide:
  - tags
search:
  boost: 1.5
nodeTitle: n8n-nodes-base.code
originalFilePath: integrations/builtin/core-nodes/n8n-nodes-base.code/index.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code'
url: 'https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code'
layout:
  description:
    visible: false
---

# Code node <a href="#code-node" id="code-node"></a>

The Code node lets you run your own JavaScript or Python inside a workflow, so you can transform data or add logic the built-in nodes don't cover.

## Node versions

This page describes **node version 2**, the default for new **Code** nodes. Each node keeps the node version it was added with. You can find a node's version at the bottom of its **Settings** tab.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [2](#node-version-2) | Default | n8n 0.228.0 | Added | Adds **Language**, so you can write Python as well as JavaScript. |
| [1](#node-version-1) | Supported | n8n 0.198.0 | Initial | JavaScript only. |

Status values:

* **Default**: new nodes get this version. Use it unless you have a reason not to.
* **Supported**: existing workflows run. You can't change the node version of an existing node in the editor. To use a newer node version, add a new node and set it up again.
* **Deprecated**: existing workflows run, but you can't add or edit a node on this version while your instance blocks deprecated nodes. Refer to [Deprecated and versioned nodes](../../deprecated-nodes.md).
* **Removed**: the node version no longer exists in current n8n releases.

### Choose a node version

* **New workflows**: use node version 2.
* **Existing workflows on node version 1**: your JavaScript code works the same in node version 2. To use Python, add a new **Code** node, which uses node version 2. Node version 2 has no **Security** or **Breaking** changes.
* **Existing workflows with Python code**: the Python options changed in n8n releases without a new node version. Check [Changes without a new node version](#changes-without-a-new-node-version) before you update n8n.
* **Self-hosted instance on an older n8n release**: you can only use node versions available in your release. Compare your n8n version with the **Available from** column.

## Node parameters

These parameters apply to node version 2.

### Mode

* **Run Once for All Items**: the default. The code runs once, no matter how many input items there are.
* **Run Once for Each Item**: the code runs once for every input item.

### Language

From node version 2, choose **JavaScript** or **Python**. Node version 1 always runs JavaScript.

Python runs on the native Python task runner. It needs a running Python task runner, and it doesn't run if your instance sets `N8N_PYTHON_ENABLED` to `false`.

### JavaScript or Python

Enter the code to run. The editor matches the **Language** you chose.

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/A6AUEJWQnhjgrypgRNwY/" %}

## Templates and examples

[Browse Code integration templates](https://n8n.io/integrations/code/) or [search all templates](https://n8n.io/workflows/).

## Common issues <a href="#common-issues" id="common-issues"></a>

For common questions or issues and suggested solutions, refer to [Common Issues](common-issues.md).

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. To move to a newer node version, add a new node, set it up again, and connect it in place of the old node. Then delete the old node. Each **Upgrade from** note says what to check in the new node.

### Node version 2

Available from n8n 0.228.0. Default for new nodes from n8n 1.0.0.

* **Added**: **Language**, with **JavaScript** and **Python**. Node version 1 has no language choice and always runs JavaScript.

**Upgrade from node version 1**: in the new node, set **Mode** to the value of the old node and paste your JavaScript code. **Language** is **JavaScript** by default.

### Node version 1

Available from n8n 0.198.0.

* **Initial**: the first node version. It replaced the Function and Function Item nodes.

### Changes without a new node version

These changes apply to node version 2, because they didn't need a new node version:

* **Added** from n8n 0.228.0: **Python (Beta)**, which ran Python in the browser-based Pyodide runtime.
* **Added** from n8n 1.111.0: **Python (Native) (Beta)**, which runs Python on a native Python task runner.
* **Behavior changed** from n8n 2.0.0: Pyodide no longer runs. The native option is called **Python (Native)**, and the native Python runner is on by default, so nodes set to **Python (Beta)** run on the native runner. Code that uses Pyodide-only names like `_input` fails with the error `name '_input' is not defined`.
* **Removed** from n8n 2.3.0: the **Python (Beta)** option. The list has one **Python** option, which runs on the native runner. In n8n 2.3.0 and 2.4.x, a node saved with **Python (Beta)** fails with the error `Could not get parameter`.
* **Behavior changed** from n8n 2.5.0: a node saved with **Python (Beta)** runs on the native Python runner. Native Python doesn't support every Pyodide feature, so check the code of these nodes. Refer to [Python (Native)](#python-native) for the differences.
