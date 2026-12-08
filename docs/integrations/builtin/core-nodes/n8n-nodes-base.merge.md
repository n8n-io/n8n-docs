---
title: Merge
description: >-
  Documentation for the Merge node in n8n, a workflow automation platform.
  Includes guidance on usage, and links to examples.
contentType:
  - integration
  - reference
priority: critical
nodeTitle: Merge
originalFilePath: integrations/builtin/core-nodes/n8n-nodes-base.merge.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.merge'
url: 'https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.merge'
layout:
  description:
    visible: false
---

# Merge <a href="#merge" id="merge"></a>

Use the **Merge** node to combine data from multiple streams, once data of all streams is available.

## Node versions

This page describes **node version 3.3**, the default for new **Merge** nodes. Each node keeps the node version it was added with. You can find a node's version at the bottom of its **Settings** tab.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [3.3](#node-version-3.3) | Default | n8n 2.50.0 and n8n 3.4.0 | Behavior changed | A SQL query gets expression values unchanged. |
| [3.2](#node-version-3.2) | Supported | n8n 1.95.0 | Added, Default changed | A SQL query with no rows outputs no items by default. |
| [3.1](#node-version-3.1) | Supported | n8n 1.84.0 | Behavior changed | SELECT queries link each output item to its input items. |
| [3](#node-version-3) | Supported | n8n 1.49.0 | Breaking, Added, Connections changed | Up to 10 inputs and a **SQL Query** mode. |
| [2.1](#node-version-2.1) | Supported | n8n 0.227.0 | Behavior changed | A missing match field no longer stops the node. |
| [2](#node-version-2) | Supported | n8n 0.194.0 | Breaking, Added, Removed | New modes: **Append**, **Combine**, and **Choose Branch**. |
| [1](#node-version-1) | Supported | n8n 0.2.0 | Initial | First node version. |

Status values:

* **Default**: new nodes get this version. Use it unless you have a reason not to.
* **Supported**: existing workflows run. You can't change the node version of an existing node in the editor. To use a newer node version, add a new node and set it up again.
* **Deprecated**: existing workflows run, but you can't add or edit a node on this version while your instance blocks deprecated nodes. Refer to [Deprecated and versioned nodes](../deprecated-nodes.md).
* **Removed**: the node version no longer exists in current n8n releases.

### Choose a node version

* **New workflows**: use node version 3.3.
* **Existing workflows on node version 3.2**: add a new **Merge** node on node version 3.3 if your **SQL Query** uses an expression whose value can contain `$` or `{{ }}`. There are no **Security** or **Breaking** entries.
* **Existing workflows on node version 3 or 3.1**: to use node version 3.3, add a new **Merge** node and set it up again. There are no **Security** or **Breaking** entries on the way. If you use **SQL Query**, check these in the new node:
    * If a later node expects `{ "success": true }` when the query returns no rows, set **Empty Query Result** to **Success**.
    * If you doubled `$` signs in an expression value to work around the old behavior, remove the extra `$` signs. Refer to [Node version 3.3](#node-version-3.3).
* **Existing workflows on node version 2 or 2.1**: node version 3 has a **Breaking** change. Add a new **Merge** node and set it up again. Refer to [Parameter changes in node version 3](#parameter-changes-in-node-version-3).
    * If you paste the node JSON with node version 3 instead, n8n drops **Combination Mode**, **Fields to Match**, and **Include Any Unpaired Items**. Set them again.
    * A pasted node keeps **Output Type**, **Clash Handling**, and **Fuzzy Compare**. Check every setting of the node after the change.
* **Existing workflows on node version 1**: node version 2 has a **Breaking** change. Add a new **Merge** node and set it up with the new modes. Refer to [Parameter changes in node version 2](#parameter-changes-in-node-version-2).
* **Self-hosted instance on an older n8n release**: you can only use node versions available in your release. Compare your n8n version with the **Available from** column.

## Node parameters <a href="#node-parameters" id="node-parameters"></a>

These parameters apply to node version 3.3. Where a parameter or behavior only exists from a certain node version, its description says so.

You can specify how the **Merge** node should combine data from different data streams by choosing a **Mode**:

### Append <a href="#append" id="append"></a>

Keep data from all inputs. Choose a **Number of Inputs** to output items of each input, one after another. The node waits for the execution of all connected inputs. From node version 3, you can have up to 10 inputs. Earlier node versions have two.

<figure>
<img src="../../.gitbook/assets/append-diagram.png" alt="">
<figcaption>Append mode inputs and output</figcaption>
</figure>

### Combine <a href="#combine" id="combine"></a>

Combine data from two inputs. Select an option in **Combine By** to determine how you want to merge the input data. From node version 3, **Position** can combine up to 10 inputs.

#### Matching Fields <a href="#matching-fields" id="matching-fields"></a>

Compare items by field values. Enter the fields you want to compare in **Fields to Match**. If the fields have different names in each input, turn on **Fields To Match Have Different Names** and enter the field for each input.

n8n's default behavior is to keep matching items. You can change this using the **Output Type** setting:

* **Keep Matches**: Merge items that match. This is like an inner join.
* **Keep Non-Matches**: Merge items that don't match.
* **Keep Everything**: Merge items together that do match and include items that don't match. This is like an outer join.
* **Enrich Input 1**: Keep all data from Input 1, and add matching data from Input 2. This is like a left join.
* **Enrich Input 2**: Keep all data from Input 2, and add matching data from Input 1. This is like a right join.

<figure>
<img src="../../.gitbook/assets/merge-by-field-diagram.png" alt="">
<figcaption>Combine by Matching Fields mode inputs and output</figcaption>
</figure>

#### Position <a href="#position" id="position"></a>

Combine items based on their order. The item at index 0 in Input 1 merges with the item at index 0 in Input 2, and so on. From node version 3, choose a **Number of Inputs** to combine up to 10 inputs. Earlier node versions have two.

<figure>
<img src="../../.gitbook/assets/merge-by-position-diagram.png" alt="">
<figcaption>Combine by Position mode inputs and output</figcaption>
</figure>

#### All Possible Combinations <a href="#all-possible-combinations" id="all-possible-combinations"></a>

Output all possible item combinations, while merging fields with the same name.

<figure>
<img src="../../.gitbook/assets/multiplex-diagram.png" alt="">
<figcaption>Combine by All Possible Combinations mode inputs and output</figcaption>
</figure>

#### Combine mode options <a href="#combine-mode-options" id="combine-mode-options"></a>

When merging data by **Mode > Combine**, you can set these **Options**:

* **Clash Handling**: Choose how to merge when data streams clash, or when there are sub-fields. Refer to [Clash handling](#clash-handling) for details.
* **Fuzzy Compare**: Whether to tolerate type differences when comparing fields (enabled), or not (disabled, default). For example, when you enable this, n8n treats `"3"` and `3` as the same.
* **Disable Dot Notation**: This prevents accessing child fields using `parent.child` in the field name.
* **Multiple Matches**: Choose how n8n handles multiple matches when comparing data streams.
    * **Include All Matches**: Output multiple items if there are multiple matches, one for each match.
    * **Include First Match Only**: Keep the first item per match and discard the remaining multiple matches.
* **Include Any Unpaired Items**: Choose whether to keep or discard unpaired items when merging by position. The default behavior is to leave out the items without a match.

#### Clash Handling <a href="#clash-handling" id="clash-handling"></a>

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/VJPiDgC5Bx5FmuGODmCq/" %}

### SQL Query <a href="#sql-query" id="sql-query"></a>

Write a custom SQL Query to merge the data. From node version 3.

Example:

```sql
SELECT * FROM input1 LEFT JOIN input2 ON input1.name = input2.id
```

Data from previous nodes are available as tables and you can use them in the SQL query as input1, input2, input3, and so on, based on their order. Refer to [AlaSQL GitHub page](https://github.com/alasql/alasql/wiki/Supported-SQL-statements) for a full list of supported SQL statements.

From node version 3.1, the output items of a query that starts with `SELECT` link back to the input items they came from. This lets later nodes reference the matching input data.

#### Use query parameters <a href="#use-query-parameters" id="use-query-parameters"></a>

When creating a SQL query in the Merge node, you can use the **Query Parameters** field in the **Options** section to load values into the query. n8n treats query parameter values as data, which helps avoid changing the SQL query structure with dynamic values.

For example, you want to find a person by their name. Given the following data in `input1`:

```js
[
    {
        "name": "Alex",
        "age": 21
    },
    {
        "name": "Jamie",
        "age": 33
    }
]
```

You can write a query with `?` placeholders:

```sql
SELECT * FROM input1 WHERE name = ? AND age > ?;
```

Then in **Query Parameters**, provide the values to use. You can provide comma-separated values or an expression that returns an array. For this example, use an array:

```js
{{ [ "Alex", 20 ] }}
```

#### Handle queries that return no rows

Use **Options > Empty Query Result** to choose what the node outputs when the query runs without errors but returns no rows:

* **Empty Result** (default): the node outputs no items.
* **Success**: the node outputs a single item, `{ "success": true }`.

From node version 3.2. Earlier node versions always output `{ "success": true }` when the query returns no rows.

### Choose Branch <a href="#choose-branch" id="choose-branch"></a>

Choose which input to keep. This option always waits until the data from all inputs is available. You can choose to **Output**:

* **Data of Specified Input**: then pick the input in **Use Data of Input**.
* **A Single, Empty Item**

The node outputs the data from the chosen input, without changing it. From node version 3, you can have up to 10 inputs.

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>

[Browse Merge integration templates](https://n8n.io/integrations/merge) or [search all templates](https://n8n.io/workflows/).

## Merging data streams with uneven numbers of items <a href="#merging-data-streams-with-uneven-numbers-of-items" id="merging-data-streams-with-uneven-numbers-of-items"></a>

The items passed into Input 1 of the Merge node will take precedence. For example, if the Merge node receives five items in Input 1 and 10 items in Input 2, it only processes five items. The remaining five items from Input 2 aren't processed.

## Branch execution with If and Merge nodes <a href="#branch-execution-with-if-and-merge-nodes" id="branch-execution-with-if-and-merge-nodes"></a>

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/o5sVhTw0cyO5aAAkAVDj/" %}

## Try it out: A step by step example <a href="#try-it-out-a-step-by-step-example" id="try-it-out-a-step-by-step-example"></a>

Create a workflow with some example input data to try out the Merge node.

### Set up sample data using the Code nodes <a href="#set-up-sample-data-using-the-code-nodes" id="set-up-sample-data-using-the-code-nodes"></a>

1. Add a Code node to the canvas and connect it to the Start node.
2. Paste the following JavaScript code snippet in the **JavaScript Code** field:
```js
return [
  {
    json: {
      name: 'Stefan',
      language: 'de',
    }
  },
  {
    json: {
      name: 'Jim',
      language: 'en',
    }
  },
  {
    json: {
      name: 'Hans',
      language: 'de',
    }
  }
];
```
3. Add a second Code node, and connect it to the Start node.
4. Paste the following JavaScript code snippet in the **JavaScript Code** field:
```js
return [
	  {
    json: {
      greeting: 'Hello',
      language: 'en',
    }
  },
  {
    json: {
      greeting: 'Hallo',
      language: 'de',
    }
  }
];
```

### Try out different merge modes <a href="#try-out-different-merge-modes" id="try-out-different-merge-modes"></a>

Add the Merge node. Connect the first Code node to **Input 1**, and the second Code node to **Input 2**. Run the workflow to load data into the Merge node.

The final workflow should look like this:

{% @n8n-blocks/n8n-workflow-demo content="" url="https://api.n8n.io/workflows/templates/655" %}

Now try different options in **Mode** to see how it affects the output data.

#### Append <a href="#append" id="append"></a>

Select **Mode** > **Append**, then select **Execute step**.

Your output in table view should look like this:

| **name** | **language** | **greeting** |
| --- | --- | --- |
| Stefan | de |  |
| Jim | en |  |
| Hans | de |  |
|   | en | Hello |
|   | de | Hallo |

#### Combine by Matching Fields <a href="#combine-by-matching-fields" id="combine-by-matching-fields"></a>

You can merge these two data inputs so that each person gets the correct greeting for their language.

1. Select **Mode** > **Combine**.
2. Select **Combine by** > **Matching Fields**.
3. In both **Input 1 Field** and **Input 2 Field**, enter `language`. This tells n8n to combine the data by matching the values in the `language` field in each data set.
4. Select **Execute step**.

Your output in table view should look like this:

| **name** | **language** | **greeting** |
| --- | --- | --- |
| Stefan | de | Hallo |
| Jim | en | Hello  |
| Hans | de | Hallo |

#### Combine by Position <a href="#combine-by-position" id="combine-by-position"></a>

Select **Mode** > **Combine**, **Combine by** > **Position**, then select **Execute step**.

Your output in table view should look like this:

| **name** | **language** | **greeting** |
| --- | --- | --- |
| Stefan | en | Hello |
| Jim | de | Hallo  |

#### Keep unpaired items <a href="#keep-unpaired-items" id="keep-unpaired-items"></a>

If you want to keep all items, select **Add Option** > **Include Any Unpaired Items**, then turn on **Include Any Unpaired Items**.

Your output in table view should look like this:

| **name** | **language** | **greeting** |
| --- | --- | --- |
| Stefan | en | Hello |
| Jim | de | Hallo  |
| Hans | de |  |

#### Combine by All Possible Combinations <a href="#combine-by-all-possible-combinations" id="combine-by-all-possible-combinations"></a>

Select **Mode** > **Combine**, **Combine by** > **All Possible Combinations**, then select **Execute step**.

Your output in table view should look like this:

| **name** | **language** | **greeting** |
| --- | --- | --- |
| Stefan | en | Hello |
| Stefan | de | Hallo |
| Jim | en | Hello  |
| Jim | de | Hallo |
| Hans | en | Hello |
| Hans | de | Hallo |

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. To move to a newer node version, add a new node, set it up again, and connect it in place of the old node. Then delete the old node. Each **Upgrade from** note says what to check in the new node.

### Node version 3.3

Available from n8n 2.50.0 and n8n 3.4.0. Default for new nodes.

* **Behavior changed**: in **SQL Query** mode, the node puts the value of each `{{ }}` expression into the query unchanged. In earlier node versions, `$&`, `$$`, `$'`, and `` $` `` in a value change the query. For example, `$$` becomes `$`, and `$&` inserts the expression itself, which can break the query.
* **Behavior changed**: the node resolves all expressions in **Query** at once. In earlier node versions, if a value contains the text of a later expression, like `{{ 1+1 }}`, the later expression replaces that text inside the value.

**Upgrade from node version 3.2**: if you doubled `$` signs in an expression value to work around this, remove the extra `$` signs.

### Node version 3.2

Available from n8n 1.95.0.

* **Added**: **Empty Query Result** in the **SQL Query** options.
* **Default changed**: when a query returns no rows, the node outputs no items. Node versions 3 and 3.1 output one item, `{ "success": true }`.

**Upgrade from node version 3.1**: if a later node needs the success item, set **Empty Query Result** to **Success**.

### Node version 3.1

Available from n8n 1.84.0.

* **Behavior changed**: in **SQL Query** mode, the output items of a `SELECT` query link back to the input items they came from. In node version 3, each output item links to every input item. A later node with an expression like `$('Node name').item` then fails with the error `Multiple matches found`.

### Node version 3

Available from n8n 1.49.0.

* **Breaking**: some settings from node version 2 have new names or places, so they don't carry over. Refer to [Parameter changes in node version 3](#parameter-changes-in-node-version-3).
* **Added**: **SQL Query** mode.
* **Connections changed**: **Append**, **Combine by Position**, **SQL Query**, and **Choose Branch** can have up to 10 inputs, set with **Number of Inputs**. Node version 2 has two inputs.
* **Added**: **Fields To Match Have Different Names**. Turn it on to enter a separate field name for each input. When it's off, the default, you enter one field name that both inputs share.

#### Parameter changes in node version 3

| Node version 2.1 | Node version 3 and later |
| --- | --- |
| **Combination Mode**: **Merge By Fields** | **Combine By**: **Matching Fields** |
| **Combination Mode**: **Merge By Position** | **Combine By**: **Position** |
| **Combination Mode**: **Multiplex** | **Combine By**: **All Possible Combinations** |
| **Fields to Match** with **Input 1 Field** and **Input 2 Field** | **Fields to Match**, or **Fields To Match Have Different Names** with **Input 1 Field** and **Input 2 Field** |
| Choose Branch **Output Type**: **Wait for Both Inputs to Arrive** | Choose Branch **Output Type**: **Wait for All Inputs to Arrive** |
| Choose Branch **Output**: **Input 1 Data** or **Input 2 Data** | **Output**: **Data of Specified Input**, and **Use Data of Input** |

### Node version 2.1

Available from n8n 0.227.0.

* **Behavior changed**: when you combine by fields and a field in **Fields to Match** isn't in any item of an input, the node keeps running. Node version 2 stops with an error that says the field isn't in any item of that input.

### Node version 2

Available from n8n 0.194.0.

* **Breaking**: n8n redesigned the node. Most node version 1 modes don't exist in node version 2.
* **Added**: **Combine** mode, with merge by fields, by position, and all possible combinations, and **Choose Branch** mode.
* **Added**: **Options**, with **Clash Handling**, **Fuzzy Compare**, **Disable Dot Notation**, **Multiple Matches**, and **Include Any Unpaired Items**.
* **Removed**: the modes **Keep Key Matches**, **Merge By Index**, **Merge By Key**, **Multiplex**, **Pass-Through**, **Remove Key Matches**, and **Wait**.

#### Parameter changes in node version 2

| Node version 1 | Node version 2 |
| --- | --- |
| **Mode**: **Append** | **Mode**: **Append** |
| **Mode**: **Merge By Key**, **Keep Key Matches**, or **Remove Key Matches**, with **Property Input 1** and **Property Input 2** | **Mode**: **Combine**, **Combination Mode**: **Merge By Fields**, with **Fields to Match** and **Output Type** |
| **Mode**: **Merge By Index**, with **Join** | **Mode**: **Combine**, **Combination Mode**: **Merge By Position** |
| **Mode**: **Multiplex** | **Mode**: **Combine**, **Combination Mode**: **Multiplex** |
| **Mode**: **Pass-Through**, with **Output Data** | **Mode**: **Choose Branch**, with **Output** |
| **Mode**: **Wait** | **Mode**: **Choose Branch**, **Output**: **A Single, Empty Item** |

How the old key modes and **Join** values map:

* **Merge By Key** is **Output Type** set to **Enrich Input 1**.
* **Keep Key Matches** is **Output Type** set to **Keep Matches**, with **Output Data From** set to **Input 1**.
* **Remove Key Matches** is **Output Type** set to **Keep Non-Matches**, with **Output Data From** set to **Input 1**.
* **Join** set to **Inner Join** is **Merge By Position**. **Outer Join** is **Merge By Position** with **Include Any Unpaired Items** turned on.
* **Join** set to **Left Join**, the default in node version 1, has no match in node version 2. It keeps every item of input 1 and drops the extra items of input 2.

The [pre-overhaul Merge node docs](https://github.com/n8n-io/n8n-docs/blob/4ff688642cc9ee7ca7d00987847bf4e4515da59d/docs/integrations/builtin/core-nodes/n8n-nodes-base.merge.md) describe node version 1.

### Node version 1

Available from n8n 0.2.0.

* **Initial**: the first node version.

### Changes without a new node version

* **Added** from n8n 2.31.0: the **Query Parameters** option in **SQL Query** mode, for node versions 3 to 3.3.
