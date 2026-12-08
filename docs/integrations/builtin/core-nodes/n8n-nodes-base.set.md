---
title: Edit Fields (Set)
contentType:
  - integration
  - reference
priority: critical
nodeTitle: Edit Fields (Set)
originalFilePath: integrations/builtin/core-nodes/n8n-nodes-base.set.md
originalUrl: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.set
url: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.set
description: >-
  Documentation for the Edit Fields node in n8n, a workflow automation platform.
  Includes guidance on usage, and links to examples.
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---

# Edit Fields (Set)

Use the Edit Fields node to set workflow data. This node can set new data as well as overwrite data that already exists. This node is crucial in workflows which expect incoming data from previous nodes, such as when inserting values to Google Sheets or databases.

## Node versions

This page describes **node version 3.5**, the default for new **Edit Fields** nodes. Each node keeps the node version it was added with. You can find a node's version at the bottom of its **Settings** tab.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [3.5](#node-version-3.5) | Default | n8n 2.32.0 | Output changed | The node writes dates as text, not as date objects. |
| [3.4](#node-version-3.4) | Supported | n8n 1.47.0 | Behavior changed, Renamed | The node keeps binary data by default when you include other input fields. |
| [3.3](#node-version-3.3) | Supported | n8n 1.28.0 | Breaking, Default changed, Renamed | Drag-and-drop **Fields to Set**. The node leaves out other input fields by default. |
| [3.2](#node-version-3.2) | Supported | n8n 1.12.0 | Behavior changed | The node sets empty values to null without an error. |
| [3.1](#node-version-3.1) | Supported | n8n 1.10.0 | Behavior changed | An empty text field stops the node with an error. Node version 3 writes "undefined" or "null". |
| [3](#node-version-3) | Supported | n8n 1.8.0 | Breaking, Added, Removed, Behavior changed | New **Edit Fields** node with typed fields and a JSON mode. |
| [2](#node-version-2) | Supported | n8n 0.223.0 | Data handling | The node writes number values given as text as numbers. |
| [1](#node-version-1) | Supported | n8n 0.2.0 | Initial | First node version. |

Status values:

* **Default**: new nodes get this version. Use it unless you have a reason not to.
* **Supported**: existing workflows run. You can't change the node version of an existing node in the editor. To use a newer node version, add a new node and set it up again.
* **Deprecated**: existing workflows run, but you can't add or edit a node on this version while your instance blocks deprecated nodes. Refer to [Deprecated and versioned nodes](../deprecated-nodes.md).
* **Removed**: the node version no longer exists in current n8n releases.

### Choose a node version

* **New workflows**: use node version 3.5.
* **Existing workflows on node version 3.3 or 3.4**: to use node version 3.5, add a new **Edit Fields (Set)** node and set the fields again. There are no **Security** or **Breaking** entries on the way. Check the **Output changed** entry if later nodes use date values.
* **Existing workflows on node version 3 to 3.2**: node version 3.3 has a **Breaking** change. Add a new **Edit Fields (Set)** node and set the fields again. If you paste the node JSON with the new node version, the node keeps only **Options** and drops **Fields to Set** without a warning. The new node leaves out other input fields unless you turn on **Include Other Input Fields**. Refer to [Parameter changes in node version 3.3](#parameter-changes-in-node-version-3.3).
* **Existing workflows on node version 1 or 2**: node version 3 has a **Breaking** change. Add a new **Edit Fields (Set)** node and set your values again. If you paste the node JSON with node version 3 or later, the node drops **Values to Set** and **Keep Only Set** without a warning. Refer to [Parameter changes in node version 3](#parameter-changes-in-node-version-3).
* **Self-hosted instance on an older n8n release**: you can only use node versions available in your release. Compare your n8n version with the **Available from** column.

## Node parameters <a href="#node-parameters" id="node-parameters"></a>

These are the settings and options available in the **Edit Fields** node, node version 3.5. Where a parameter or behavior only exists from a certain node version, its description says so.

### Mode <a href="#mode" id="mode"></a>

You can either use **Manual Mapping** to edit fields using the GUI or **JSON** to write JSON that n8n adds to the input data.

### Fields to Set <a href="#fields-to-set" id="fields-to-set"></a>

If you select **Mode** > **Manual Mapping**, you can configure the fields by dragging and dropping values from **INPUT**. From node version 3.3.

The default behavior when you drag a value is:

* n8n sets the value's name as the field name.
* The field value contains an expression which accesses the value.

If you don't want to use expressions:

1. Hover over a field. n8n displays the **Fixed | Expressions** toggle.
2. Select **Fixed**.

You can do this for both the name and value of the field.

![A field being dragged from INPUT into Fields to Set, then its Value toggled from Expression to Fixed](<../../.gitbook/assets/drag-drop-fixed-toggle (1).gif>)

If a value is empty (`null` or undefined), the node sets the field to `null`. From node version 3.5, the node writes date and time values as text in ISO 8601 format, including inside objects and arrays.

### Include Other Input Fields <a href="#include-in-output" id="include-in-output"></a>

Turn on to keep input fields that you don't set in **Fields to Set**. It's off by default, so the output only has the fields you set. From node version 3.3.

When you turn it on, choose which input fields to keep in **Input Fields to Include**:

* **All**: keep every input field.
* **Selected**: keep only the fields you list in **Fields to Include**.
* **All Except**: keep every field except the ones you list in **Fields to Exclude**.

## Node options <a href="#node-options" id="node-options"></a>

Use these options to customize the behavior of the node.

### Strip Binary Data <a href="#include-binary-data" id="include-binary-data"></a>

Only available when **Include Other Input Fields** is on.

If the input data includes binary data, the node keeps it in the output. Add this option and leave it on to remove binary data from the output. From node version 3.4.

### Ignore Type Conversion Errors <a href="#ignore-type-conversion-errors" id="ignore-type-conversion-errors"></a>

Manual Mapping only.

Enabling this allows n8n to ignore some data type errors when mapping fields.

### Support Dot Notation <a href="#support-dot-notation" id="support-dot-notation"></a>

By default, n8n supports dot notation.

For example, when using manual mapping, the node follows the dot notation for the **Name** field. That means if you set the name in the **Name** field as `number.one` and the value in the **Value** field as `20`, the resulting JSON is:

```json
{ "number": { "one": 20} }
```

You can prevent this behavior by selecting **Add Option** > **Support Dot Notation**, and setting the **Dot Notion** field to off. Now the resulting JSON is:

```json
{ "number.one": 20 }
```

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>

[Browse Edit Fields (Set) integration templates](https://n8n.io/integrations/set) or [search all templates](https://n8n.io/workflows/).

## Arrays and expressions in JSON Output mode <a href="#arrays-and-expressions-in-json-output-mode" id="arrays-and-expressions-in-json-output-mode"></a>

You can use arrays and expressions when creating your JSON Output.

For example, given this input data generated by the Customer Datastore node:

```json
[
  {
    "id": "23423532",
    "name": "Jay Gatsby",
    "email": "gatsby@west-egg.com",
    "notes": "Keeps asking about a green light??",
    "country": "US",
    "created": "1925-04-10"
  },
  {
    "id": "23423533",
    "name": "José Arcadio Buendía",
    "email": "jab@macondo.co",
    "notes": "Lots of people named after him. Very confusing",
    "country": "CO",
    "created": "1967-05-05"
  },
  {
    "id": "23423534",
    "name": "Max Sendak",
    "email": "info@in-and-out-of-weeks.org",
    "notes": "Keeps rolling his terrible eyes",
    "country": "US",
    "created": "1963-04-09"
  },
  {
    "id": "23423535",
    "name": "Zaphod Beeblebrox",
    "email": "captain@heartofgold.com",
    "notes": "Felt like I was talking to more than one person",
    "country": null,
    "created": "1979-10-12"
  },
  {
    "id": "23423536",
    "name": "Edmund Pevensie",
    "email": "edmund@narnia.gov",
    "notes": "Passionate sailor",
    "country": "UK",
    "created": "1950-10-16"
  }
]
```

Add the following JSON in the **JSON** field, with **Include Other Input Fields** turned on and **Input Fields to Include** set to **All**:

```json
{
  "newKey": "new value",
  "array": [{{ $json.id }},"{{ $json.name }}"],
  "object": {
    "innerKey1": "new value",
    "innerKey2": "{{ $json.id }}",
    "innerKey3": "{{ $json.name }}",
 }
}
```

You get this output:

```json
[
  {
    "id": "23423532",
    "name": "Jay Gatsby",
    "email": "gatsby@west-egg.com",
    "notes": "Keeps asking about a green light??",
    "country": "US",
    "created": "1925-04-10",
    "newKey": "new value",
    "array": [
      23423532,
      "Jay Gatsby"
    ],
    "object": {
      "innerKey1": "new value",
      "innerKey2": "23423532",
      "innerKey3": "Jay Gatsby"
    }
  },
  {
    "id": "23423533",
    "name": "José Arcadio Buendía",
    "email": "jab@macondo.co",
    "notes": "Lots of people named after him. Very confusing",
    "country": "CO",
    "created": "1967-05-05",
    "newKey": "new value",
    "array": [
      23423533,
      "José Arcadio Buendía"
    ],
    "object": {
      "innerKey1": "new value",
      "innerKey2": "23423533",
      "innerKey3": "José Arcadio Buendía"
    }
  },
  {
    "id": "23423534",
    "name": "Max Sendak",
    "email": "info@in-and-out-of-weeks.org",
    "notes": "Keeps rolling his terrible eyes",
    "country": "US",
    "created": "1963-04-09",
    "newKey": "new value",
    "array": [
      23423534,
      "Max Sendak"
    ],
    "object": {
      "innerKey1": "new value",
      "innerKey2": "23423534",
      "innerKey3": "Max Sendak"
    }
  },
  {
    "id": "23423535",
    "name": "Zaphod Beeblebrox",
    "email": "captain@heartofgold.com",
    "notes": "Felt like I was talking to more than one person",
    "country": null,
    "created": "1979-10-12",
    "newKey": "new value",
    "array": [
      23423535,
      "Zaphod Beeblebrox"
    ],
    "object": {
      "innerKey1": "new value",
      "innerKey2": "23423535",
      "innerKey3": "Zaphod Beeblebrox"
    }
  },
  {
    "id": "23423536",
    "name": "Edmund Pevensie",
    "email": "edmund@narnia.gov",
    "notes": "Passionate sailor",
    "country": "UK",
    "created": "1950-10-16",
    "newKey": "new value",
    "array": [
      23423536,
      "Edmund Pevensie"
    ],
    "object": {
      "innerKey1": "new value",
      "innerKey2": "23423536",
      "innerKey3": "Edmund Pevensie"
    }
  }
]
```

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. To move to a newer node version, add a new node, set it up again, and connect it in place of the old node. Then delete the old node. Each **Upgrade from** note says what to check in the new node.

### Node version 3.5

Available from n8n 2.32.0. Default for new nodes.

* **Output changed**: the node writes date and time values as text in ISO 8601 format, even when they're inside an object or array. Earlier node versions pass a date object to the next node, which turns into text only when n8n saves or sends the data.

**Upgrade from node version 3.4**: if a later node uses date methods on these fields, for example in a **Code** node, convert the text back to a date first.

### Node version 3.4

Available from n8n 1.47.0.

* **Behavior changed**: when **Include Other Input Fields** is on, the node keeps binary data from the input by default. In earlier node versions, binary data is only kept if you add **Include Binary File**.
* **Renamed**: **Include Binary File** is replaced by **Strip Binary Data**, which works the other way round.

**Upgrade from node version 3.3**: if you don't want binary data in the output, add **Strip Binary Data**.

### Node version 3.3

Available from n8n 1.28.0.

* **Breaking**: **Fields to Set** uses a new drag-and-drop list. Fields from earlier node versions don't carry over.
* **Default changed**: the output only has the fields you set, unless you turn on **Include Other Input Fields**. In earlier node versions, **Include in Output** keeps all input fields by default.
* **Renamed**: **Include in Output** is replaced by **Include Other Input Fields** and **Input Fields to Include**.

#### Parameter changes in node version 3.3

| Node version 3.2 | Node version 3.3 and later |
| --- | --- |
| **Fields to Set**, with **Name**, **Type**, and **Value** for each field | **Fields to Set**, a drag-and-drop list with a name, a type, and a value for each field |
| **Include in Output**: **All Input Fields** | **Include Other Input Fields** on, **Input Fields to Include**: **All** |
| **Include in Output**: **No Input Fields** | **Include Other Input Fields** off |
| **Include in Output**: **Selected Input Fields** | **Include Other Input Fields** on, **Input Fields to Include**: **Selected** |
| **Include in Output**: **All Input Fields Except** | **Include Other Input Fields** on, **Input Fields to Include**: **All Except** |

### Node version 3.2

Available from n8n 1.12.0.

* **Behavior changed**: the node sets a field with an empty value (`null` or undefined) to `null`, whatever its type. Node version 3.1 stops with an error for an empty text field.

### Node version 3.1

Available from n8n 1.10.0.

* **Behavior changed**: a text field with an empty value stops the node with an error. With **Ignore Type Conversion Errors**, the node sets it to `null`. Node version 3 writes the text "undefined" or "null".

### Node version 3

Available from n8n 1.8.0.

* **Breaking**: n8n redesigned the node and renamed it from **Set** to **Edit Fields (Set)**. Values from node version 2 don't carry over.
* **Added**: **Mode**, with **Manual Mapping** and **JSON**.
* **Added**: types for each field: string, number, boolean, array, and object, with **Ignore Type Conversion Errors**.
* **Added**: **Include in Output**, to choose which input fields to keep, and the **Include Binary File** option.
* **Removed**: **Keep Only Set**. Use **Include in Output** set to **No Input Fields** instead.
* **Behavior changed**: the node drops binary data from the input unless you add **Include Binary File**. Node version 2 keeps it.

#### Parameter changes in node version 3

| Node version 2 | Node version 3 |
| --- | --- |
| **Values to Set** > **Boolean**, **Number**, or **String**, with **Name** and **Value** | **Fields to Set**, with **Name**, **Type**, and **Value** |
| **Keep Only Set** on | **Include in Output**: **No Input Fields** |
| **Keep Only Set** off | **Include in Output**: **All Input Fields** |
| **Options** > **Dot Notation** | **Options** > **Support Dot Notation** |

### Node version 2

Available from n8n 0.223.0.

* **Data handling**: a **Number** value that arrives as text, for example `"42"` from an expression, becomes the number 42. Node version 1 writes the text.

### Node version 1

Available from n8n 0.2.0.

* **Initial**: the first node version.
