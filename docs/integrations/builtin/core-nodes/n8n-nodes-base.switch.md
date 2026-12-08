---
title: Switch
description: >-
  Documentation for the Switch node in n8n, a workflow automation platform.
  Includes guidance on usage, and links to examples.
contentType:
  - integration
  - reference
priority: critical
nodeTitle: Switch
originalFilePath: integrations/builtin/core-nodes/n8n-nodes-base.switch.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.switch'
url: 'https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.switch'
layout:
  description:
    visible: false
---

# Switch <a href="#switch" id="switch"></a>

Use the **Switch** node to route a workflow conditionally based on comparison operations. It's similar to the [**If**](n8n-nodes-base.if.md) node, but supports multiple output routes.

## Node versions

This page describes **node version 3.5**, the default for new **Switch** nodes. Each node keeps the node version it was added with. You can find a node's version at the bottom of its **Settings** tab.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [3.5](#node-version-3.5) | Default | n8n 2.44.0 | Behavior changed | With **Ignore Case** on, regex conditions match uppercase patterns too. |
| [3.4](#node-version-3.4) | Supported | n8n 1.123.0 | Behavior changed | **Number** conditions treat an empty string or empty array as empty, not 0. |
| [3.3](#node-version-3.3) | Supported | n8n 1.112.0 | Behavior changed | **Number of Outputs** can't be an expression. |
| [3.2](#node-version-3.2) | Supported | n8n 1.59.0 | Behavior changed | With type conversion on, the string "false" counts as false. |
| [3.1](#node-version-3.1) | Supported | n8n 1.56.0 | Renamed | **Convert types where required** moves out of **Options**. |
| [3](#node-version-3) | Supported | n8n 1.24.0 | Breaking, Added | New conditions builder, fallback and multi-match options. |
| [2](#node-version-2) | Supported | n8n 1.14.0 | Breaking, Connections changed | One output for each rule, instead of four fixed outputs. |
| [1](#node-version-1) | Supported | n8n 0.40.0 | Initial | First node version, with four outputs. |

Status values:

* **Default**: new nodes get this version. Use it unless you have a reason not to.
* **Supported**: existing workflows run. You can't change the node version of an existing node in the editor. To use a newer node version, add a new node and set it up again.
* **Deprecated**: existing workflows run, but you can't add or edit a node on this version while your instance blocks deprecated nodes. Refer to [Deprecated and versioned nodes](../deprecated-nodes.md).
* **Removed**: the node version no longer exists in current n8n releases.

### Choose a node version

* **New workflows**: use node version 3.5.
* **Existing workflows on node version 3 to 3.4**: there are no **Security** or **Breaking** entries on the way to node version 3.5, but the **Behavior changed** entries can send an item to another output.
    * To use node version 3.5, add a new **Switch** node and set the rules again. Connect each output where the old node's matching output went, then delete the old node.
    * If you used **Convert types where required** on node version 3, turn it on again in the new node.
    * If you change `typeVersion` in the workflow JSON instead, the node keeps the condition behavior of its old node version until you open it in the editor. Opening the node applies the behavior of the new node version.
* **Existing workflows on node version 1 or 2**: node version 3 has a **Breaking** change: rules use a new conditions builder. Add a new **Switch** node, set the rules again, and check the connections on each output. Refer to [Parameter changes in node version 3](#parameter-changes-in-node-version-3).
* **Self-hosted instance on an older n8n release**: you can only use node versions available in your release. Compare your n8n version with the **Available from** column.

## Node parameters <a href="#node-parameters" id="node-parameters"></a>

These parameters apply to node version 3.5. Where a parameter or behavior only exists from a certain node version, its description says so.

Select the **Mode** the node should use:

* **Rules**: Select this mode to build a matching rule for each output.
* **Expression**: Select this mode to write an expression to return the output index programmatically.

Node configuration depends on the **Mode** you select.

### Rules <a href="#rules" id="rules"></a>

To configure the node with this operation, use these parameters:

* Create **Routing Rules** to define comparison conditions.
    * Use the data type dropdown to select the data type and comparison operation type for your condition. For example, to create a rules for dates after a particular date, select **Date & Time > is after**.
    * The fields and values to enter into the condition change based on the data type and comparison you select. Refer to [Available data type comparisons](#available-data-type-comparisons) for a full list of all comparisons by data type.
* **Rename Output**: Turn this control on to rename the output field to put matching data into. Enter your desired **Output Name**.
* **Convert types where required**: Turn on to let n8n convert values to the data type of the condition. When it's off, a value that doesn't match the data type stops the node with an error. From node version 3.1, this is a main parameter. Node version 3 has it in **Options**.

Select **Add Routing Rule** to add more rules. Each rule has its own output.

From node version 3.4, a **Number** condition treats an empty string or an empty array as an empty value, not as 0. From node version 3.5, with **Ignore Case** on, a **matches regex** or **does not match regex** condition ignores case in the pattern as well as in the value. For example, `[A-Z]` matches lowercase letters.

#### Rule options <a href="#rule-options" id="rule-options"></a>

You can further configure the node with this operation using these **Options**:

- **Fallback Output**: Choose how to route the workflow when an item doesn't match any of the rules or conditions.
    - **None**: Ignore the item. This is the default behavior.
    - **Extra Output**: Send items to an extra, separate output.
    - **Output 0**, **Output 1**, and so on: Send items to the same output as the items that match that rule.
- **Rename Fallback Output**: With **Fallback Output** set to **Extra Output**, enter a name for the extra output.
- **Ignore Case**: Set whether to ignore letter case when evaluating conditions (turned on) or enforce letter case (turned off).
- **Send data to all matching outputs**: Set whether to send data to all outputs meeting conditions (turned on) or whether to send the data to the first output matching the conditions (turned off).

### Expression <a href="#expression" id="expression"></a>

To configure the node with this operation, use these parameters:

- **Number of Outputs**: Set how many outputs the node should have. From node version 3.3, enter a fixed number. You can't use an expression.
- **Output Index**: Create an expression to calculate which input item should be routed to which output. The expression must return a number.

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>

[Browse Switch integration templates](https://n8n.io/integrations/switch) or [search all templates](https://n8n.io/workflows/).

## Related resources <a href="#related-resources" id="related-resources"></a>

Refer to [Splitting with conditionals](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/flow-logic/split-with-conditionals) for more information on using conditionals to create complex logic in n8n.

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/bMMOCQFbQ4YpKDnWQQOg/" %}

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. To move to a newer node version, add a new node, set it up again, and connect it in place of the old node. Then delete the old node. Each **Upgrade from** note says what to check in the new node.

### Node version 3.5

Available from n8n 2.44.0. Default for new nodes.

* **Behavior changed**: with **Ignore Case** on, **matches regex** and **does not match regex** ignore case in the pattern too. Earlier node versions lowercase the value but not the pattern, so a pattern like `[A-Z]` never matches.

**Upgrade from node version 3.4**: check regex rules with **Ignore Case** on. Items can go to another output.

### Node version 3.4

Available from n8n 1.123.0.

* **Behavior changed**: in **Number** conditions, an empty string or an empty array counts as an empty value. Earlier node versions convert them to 0, so **is empty** is false and **is equal to** 0 is true. With **Convert types where required** off, earlier node versions stop with a `Wrong type` error for these values instead.

### Node version 3.3

Available from n8n 1.112.0.

* **Behavior changed**: in **Expression** mode, **Number of Outputs** only accepts a fixed number. Earlier node versions accept an expression.

**Upgrade from node version 3.2**: if **Number of Outputs** uses an expression, replace it with a number.

### Node version 3.2

Available from n8n 1.59.0.

* **Behavior changed**: with **Convert types where required** on, Boolean conditions read the strings `"true"` and `"false"` as booleans. Earlier node versions treat any non-empty string as true.

### Node version 3.1

Available from n8n 1.56.0.

* **Renamed**: **Convert types where required** moves from **Options** to the main parameters. It's off by default.

**Upgrade from node version 3**: if you turned it on in **Options**, turn on the new main parameter. If you paste the node JSON with a later node version, n8n drops the old option.

### Node version 3

Available from n8n 1.24.0.

* **Breaking**: rules use a new conditions builder, like the **If** node. To map node version 2 rules, refer to [Parameter changes in node version 3](#parameter-changes-in-node-version-3).
* **Added**: **Options** with **Fallback Output**, **Rename Fallback Output**, **Ignore Case**, **Less Strict Type Validation**, and **Send data to all matching outputs**. **Less Strict Type Validation** is the earlier label of **Convert types where required**. Refer to [Changes without a new node version](#changes-without-a-new-node-version).
* **Added**: **Rename Output** for each rule.

#### Parameter changes in node version 3

| Node version 2 | Node version 3 and later |
| --- | --- |
| **Data Type**, **Value 1**, and **Routing Rules** with **Operation** and **Value 2** | **Routing Rules**, each with **Conditions** |
| **Output Key** in each rule | **Rename Output** and **Output Name** |
| **Fallback Output Name or ID** | **Options** > **Fallback Output** |
| **Outputs Amount** (Expression mode) | **Number of Outputs** |
| **Output** (Expression mode) | **Output Index** |

### Node version 2

Available from n8n 1.14.0.

* **Breaking**: each rule gets its own output, named with **Output Key**. Node version 1 has four fixed outputs, and each rule picks one with **Output**.
* **Connections changed**: the number of outputs follows the number of rules. In Expression mode, **Outputs Amount** sets it.

### Node version 1

Available from n8n 0.40.0.

* **Initial**: the first node version. It has four outputs, numbered 0 to 3.

### Changes without a new node version

* **Renamed** from n8n 1.59.0: the type conversion setting has the label **Convert types where required** in node versions 3 to 3.5. In n8n 1.58.x and earlier, its label is **Less Strict Type Validation**.
