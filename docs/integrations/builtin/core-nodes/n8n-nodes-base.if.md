---
title: If
description: >-
  Documentation for the If node in n8n, a workflow automation platform. Includes
  guidance on usage, and links to examples.
contentType:
  - integration
  - reference
priority: critical
tags:
  - if
  - if node
  - If
  - If node
hide:
  - tags
nodeTitle: If
originalFilePath: integrations/builtin/core-nodes/n8n-nodes-base.if.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.if'
url: 'https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.if'
layout:
  description:
    visible: false
---

# If <a href="#if" id="if"></a>

Use the **If** node to split a workflow into a true branch and a false branch, based on conditions you set.

## Node versions

This page describes **node version 2.4**, the default for new **If** nodes. Each node keeps the node version it was added with. You can find a node's version at the bottom of its **Settings** tab.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [2.4](#node-version-2.4) | Default | n8n 2.44.0 | Behavior changed | With **Ignore Case** on, regex conditions match uppercase patterns too. |
| [2.3](#node-version-2.3) | Supported | n8n 1.123.0 | Behavior changed | **Number** conditions treat an empty string or empty array as empty, not 0. |
| [2.2](#node-version-2.2) | Supported | n8n 1.59.0 | Behavior changed | With type conversion on, the string "false" counts as false. |
| [2.1](#node-version-2.1) | Supported | n8n 1.56.0 | Renamed | **Convert types where required** moves out of **Options**. |
| [2](#node-version-2) | Supported | n8n 1.21.0 | Breaking, Added, Removed | New conditions builder with more data types and AND/OR between conditions. |
| [1](#node-version-1) | Supported | n8n 0.2.0 | Initial | First node version. |

Status values:

* **Default**: new nodes get this version. Use it unless you have a reason not to.
* **Supported**: existing workflows run. You can't change the node version of an existing node in the editor. To use a newer node version, add a new node and set it up again.
* **Deprecated**: existing workflows run, but you can't add or edit a node on this version while your instance blocks deprecated nodes. Refer to [Deprecated and versioned nodes](../deprecated-nodes.md).
* **Removed**: the node version no longer exists in current n8n releases.

### Choose a node version

* **New workflows**: use node version 2.4.
* **Existing workflows on node version 2 to 2.3**: there are no **Security** or **Breaking** entries on the way to node version 2.4, but the **Behavior changed** entries can send an item to the other branch.
    * To use node version 2.4, add a new **If** node and set the conditions again. Connect its **true** and **false** outputs where the old node's outputs went, then delete the old node.
    * If you used **Convert types where required** on node version 2, turn it on again in the new node.
    * If you change `typeVersion` in the workflow JSON instead, the node keeps the condition behavior of its old node version until you open it in the editor. Opening the node applies the behavior of the new node version.
* **Existing workflows on node version 1**: node version 2 has a **Breaking** change: it uses a new conditions builder. Add a new **If** node and set the conditions again. Refer to [Parameter changes in node version 2](#parameter-changes-in-node-version-2).
* **Self-hosted instance on an older n8n release**: you can only use node versions available in your release. Compare your n8n version with the **Available from** column.

## Node parameters

These parameters apply to node version 2.4. Where a parameter or behavior only exists from a certain node version, its description says so.

### Conditions <a href="#add-conditions" id="add-conditions"></a>

Create comparison **Conditions** for your If node.

* Use the data type dropdown to select the data type and comparison operation type for your condition. For example, to filter for dates after a particular date, select **Date & Time > is after**.
* The fields and values to enter into the condition change based on the data type and comparison you select. Refer to [Available data type comparisons](#available-data-type-comparisons) for a full list of all comparisons by data type.

Select **Add condition** to create more conditions.

Items that meet the conditions go to the **true** output. All other items go to the **false** output.

From node version 2.3, a **Number** condition treats an empty string or an empty array as an empty value, not as 0. From node version 2.4, with **Ignore Case** on, a **matches regex** or **does not match regex** condition ignores case in the pattern as well as in the value. For example, `[A-Z]` matches lowercase letters.

#### Combining conditions <a href="#combining-conditions" id="combining-conditions"></a>

You can choose to keep data:

* When it meets all conditions: Create two or more conditions and select **AND** in the dropdown between them.
* When it meets any of the conditions: Create two or more conditions and select **OR** in the dropdown between them.

### Convert types where required

Turn on to let n8n convert values to the condition's data type, for example the string `"10"` to the number 10. When it's off, a value that doesn't match the data type stops the node with an error.

From node version 2.2, with this turned on, the strings `"true"` and `"false"` convert to the matching boolean. From node version 2.1, this is a main parameter. Node version 2 has it in **Options**.

## Node options

### Ignore Case

Turn on to ignore letter case when the node compares text.

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>

[Browse If integration templates](https://n8n.io/integrations/if) or [search all templates](https://n8n.io/workflows/).

## Branch execution with If and Merge nodes <a href="#branch-execution-with-if-and-merge-nodes" id="branch-execution-with-if-and-merge-nodes"></a>

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/o5sVhTw0cyO5aAAkAVDj/" %}

## Related resources <a href="#related-resources" id="related-resources"></a>

Refer to [Splitting with conditionals](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/flow-logic/split-with-conditionals) for more information on using conditionals to create complex logic in n8n.

If you need more than two conditional outputs, use the [Switch node](n8n-nodes-base.switch.md).

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/bMMOCQFbQ4YpKDnWQQOg/" %}

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. To move to a newer node version, add a new node, set it up again, and connect it in place of the old node. Then delete the old node. Each **Upgrade from** note says what to check in the new node.

### Node version 2.4

Available from n8n 2.44.0. Default for new nodes.

* **Behavior changed**: with **Ignore Case** on, **matches regex** and **does not match regex** ignore case in the pattern too. Earlier node versions lowercase the value but not the pattern, so a pattern like `[A-Z]` never matches.

**Upgrade from node version 2.3**: check regex conditions with **Ignore Case** on. Items that went to the false branch can now go to the true branch.

### Node version 2.3

Available from n8n 1.123.0.

* **Behavior changed**: in **Number** conditions, an empty string or an empty array counts as an empty value. Earlier node versions convert them to 0, so **is empty** is false and **is equal to** 0 is true.

**Upgrade from node version 2.2**: check **Number** conditions on fields that can be empty, for example cells from a spreadsheet.

### Node version 2.2

Available from n8n 1.59.0.

* **Behavior changed**: with **Convert types where required** on, Boolean conditions read the strings `"true"` and `"false"` as booleans. Earlier node versions treat any non-empty string as true, so `"false"` counts as true.

### Node version 2.1

Available from n8n 1.56.0.

* **Renamed**: **Convert types where required** moves from **Options** to the main parameters. It's off by default.

**Upgrade from node version 2**: if you turned on **Convert types where required** in **Options**, turn on the new main parameter. If you paste the node JSON with a later node version, n8n drops the old option.

### Node version 2

Available from n8n 1.21.0.

* **Breaking**: the conditions use a new builder. To map node version 1 conditions, refer to [Parameter changes in node version 2](#parameter-changes-in-node-version-2).
* **Added**: Array and Object data types. Refer to [Available data type comparisons](#available-data-type-comparisons).
* **Added**: **Options** with **Ignore Case** and **Less Strict Type Validation**. **Less Strict Type Validation** is the earlier label of **Convert types where required**. Refer to [Changes without a new node version](#changes-without-a-new-node-version).
* **Removed**: **Combine**. Use **AND** or **OR** between conditions instead.

#### Parameter changes in node version 2

| Node version 1 | Node version 2 and later |
| --- | --- |
| **Conditions** > **Boolean**, **Date & Time**, **Number**, or **String**, with **Value 1**, **Operation**, and **Value 2** | **Conditions**: pick the data type and comparison in one dropdown, then enter the values |
| **Combine**: **ALL** | **AND** between conditions |
| **Combine**: **ANY** | **OR** between conditions |

### Node version 1

Available from n8n 0.2.0.

* **Initial**: the first node version.

### Changes without a new node version

* **Renamed** from n8n 1.59.0: the type conversion setting has the label **Convert types where required** in node versions 2 to 2.4. In n8n 1.58.x and earlier, its label is **Less Strict Type Validation**.
