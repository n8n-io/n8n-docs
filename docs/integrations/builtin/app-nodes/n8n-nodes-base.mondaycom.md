---
title: monday.com node documentation
description: >-
  Learn how to use the monday.com node in n8n. Follow technical documentation to
  integrate monday.com node into your workflows.
contentType:
  - integration
  - reference
priority: medium
nodeTitle: monday.com node documentation
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-base.mondaycom.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.mondaycom'
url: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.mondaycom'
layout:
  description:
    visible: false
---

# monday.com node <a href="#mondaycom-node" id="mondaycom-node"></a>

Use the monday.com node to automate work in monday.com, and integrate monday.com with other applications. n8n has built-in support for a wide range of monday.com features, including creating a new board, and adding, deleting, and getting items on the board.

On this page, you'll find a list of operations the monday.com node supports and links to more resources.

{% hint style="info" %}
**Feature availability**

The monday.com node is available from n8n 1.22.6.
{% endhint %}

{% hint style="info" %}
**Credentials**

Refer to [monday.com credentials](../credentials/mondaycom.md) for guidance on setting up authentication.
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/6vuTxJwns2nA8U7V56ij/" %}

## Node versions

This page describes **node version 2**, the default for new **Monday.com** nodes.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [2](#node-version-2) | Default | n8n 2.45.0 | Breaking, Added, Removed, Default changed, Behavior changed, Output changed | Redesigned node with five resources, 39 operations, resource locators, and column mapping. |
| 1 | Supported | n8n 0.60.0 | Not documented yet | Not documented yet |

For what each status means and how to move to a newer node version, refer to [Node versions](../node-versions.md).

### Choose a node version

* **New workflows**: use node version 2.
* **Existing workflows on node version 1**: node version 2 has a **Breaking** redesign with new resource names, operation names, and parameters. To use node version 2, add a new **Monday.com** node and set it up again. Check **Action** on **Archive or Delete** operations (defaults to **Archive**), **Simplify Column Values Response** on **Item** > **Get**, and **Limit** and pagination options on **Get Many** operations. Refer to [Parameter changes in node version 2](#parameter-changes-in-node-version-2).

## Operations <a href="#operations" id="operations"></a>

These operations apply to node version 2.

* **Board**
    * **Aggregate Item Data**
    * **Archive or Delete**
    * **Create**
    * **Duplicate**
    * **Get**
    * **Get Many**
    * **List Activity Logs**
    * **List Subscribers**
    * **Search**
    * **Update Subscribers**
* **Board Group**
    * **Archive or Delete**
    * **Create**
    * **Duplicate**
    * **Get Many**
    * **Update**
* **Column**
    * **Add Label**
    * **Create**
    * **Create or Get Tag**
    * **Delete**
    * **Get Many**
    * **Update**
    * **Update Label**
* **Item**
    * **Archive or Delete**
    * **Bulk Import**
    * **Clear Column Values**
    * **Create**
    * **Duplicate**
    * **Get**
    * **Get Bulk Import Status**
    * **Get Column Value**
    * **Get Many**
    * **List Subscribers**
    * **Move**
    * **Search**
    * **Update**
* **Update**
    * **Add File**
    * **Create**
    * **Get Many**
    * **Search**

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>


[Browse monday.com node documentation integration templates](https://n8n.io/integrations/mondaycom) or [search all templates](https://n8n.io/workflows/)

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/96ifDzfcUuwOyYrubZUt/" %}

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. Each **Upgrade from** note says what to check in the new node when you [move to a newer node version](../node-versions.md#move-to-a-newer-node-version).

Earlier node versions aren't documented yet.

### Node version 2

Available from n8n 2.45.0. Default for new nodes.

* **Breaking**: n8n redesigned the node with new resource names, operation names, and parameters. Settings from node version 1 don't carry over. Refer to [Parameter changes in node version 2](#parameter-changes-in-node-version-2).
* **Added**: the **Update** resource and 23 new operations across **Board**, **Board Group**, **Column**, **Item**, and **Update** (39 operations total).
* **Added**: **From List** and **By ID** resource locators for boards, groups, and items, **Map Columns** for typed column values on **Item** > **Create** and **Item** > **Update**, **Filters** and sorting on **Item** > **Get Many**, subitem creation on **Item** > **Create**, cross-board moves on **Item** > **Move**, and five column types (**Color Picker**, **Dependency**, **Files**, **Location**, and **Vote**) on **Column** > **Create**.
* **Removed**: **Return All** on **Board** > **Get Many** and **Item** > **Get Many**, and the **Person**, **Team**, and **Timezone** column types on **Column** > **Create**. On **Get Many** operations, set **Limit** (default 50, up to 1,000) under **Options**, and use **Page** for boards or **Include Cursor** and **Starting Cursor** for items.
* **Default changed**: **Action** defaults to **Archive** on **Board** > **Archive or Delete**, **Board Group** > **Archive or Delete**, and **Item** > **Archive or Delete**. Node version 1 permanently deletes on **Board Group** > **Delete** and **Board Item** > **Delete**.
* **Default changed**: **Board Kind** defaults to **Public** on **Board** > **Create**, and **Column Type** defaults to **Text** on **Column** > **Create**. Node version 1 leaves both empty by default.
* **Behavior changed**: **Board** > **Get Many** returns only boards, excluding monday.com docs and subitem boards. Node version 1 returns all board objects from the API, including docs and subitem boards.
* **Behavior changed**: **Item** > **Get** fetches one item ID per execution and stops with an error when the item isn't found. Node version 1 accepts comma-separated item IDs in **Item ID** and returns empty output when nothing matches.
* **Behavior changed**: **Board** > **Get** includes archived and deleted boards and stops with an error when the board isn't found. Node version 1 queries active boards only and returns empty output when nothing matches.
* **Behavior changed**: **Item** > **Get Many** validates each filter operator against the selected column type and stops with an error listing supported operators when they don't match. Node version 1's **Get By Column Value** doesn't use operators.
* **Behavior changed**: the node uses monday.com API `2026-10` and retries HTTP 429, rate-limit, and query-complexity errors up to three times with backoff. Node version 1 uses API `2026-07` and stops on the first error.
* **Output changed**: **Item** > **Get** turns on **Simplify Column Values Response** by default, replacing the `column_values` array with a `columns` object keyed by column title. Node version 1 always returns the raw `column_values` array.
* **Output changed**: **Column** > **Get Many** parses `settings_str` into a `settings` object, removes `archived`, and adds `description` and `rollup`. Node version 1 returns the raw `settings_str` string and `archived`.
* **Output changed**: create, update, get, move, archive, and delete operations return extra fields such as `name`, `url`, `state`, `board`, `group`, and `action` (on archive or delete operations). Node version 1 returns only `id` for create, update, move, archive, and delete operations.

**Upgrade from node version 1**: add a new **Monday.com** node and set it up again using the table below. On **Board Group** > **Archive or Delete** and **Item** > **Archive or Delete**, set **Action** to **Delete** if you want permanent deletion instead of the default **Archive**. On **Item** > **Get**, turn off **Simplify Column Values Response** if downstream nodes read `column_values`, and split comma-separated item IDs into separate input items. On **Board** > **Get Many** and **Item** > **Get Many**, replace **Return All** with **Limit** and **Page** or cursor options, and check downstream expressions if they read `settings_str` from **Column** > **Get Many** or expected docs or subitem boards from **Board** > **Get Many**.

#### Parameter changes in node version 2

| Node version 1 | Node version 2 |
| --- | --- |
| **Board** > **Archive**, **Board Name or ID** | **Board** > **Archive or Delete**, **Board**, **Action**: **Archive** |
| **Board** > **Create**, **Name**, **Kind** (**Share**, **Public**, **Private**), **Additional Fields** > **Template ID** | **Board** > **Create**, **Board Name**, **Board Kind** (**Shareable**, **Public**, **Private**), **Options** > **Template ID** |
| **Board** > **Get**, **Board Name or ID** | **Board** > **Get**, **Board** |
| **Board** > **Get Many**, **Limit** | **Board** > **Get Many**, **Options** > **Limit** |
| **Board** > **Get Many**, **Return All** | Removed |
| **Board Column** > **Create**, **Board Name or ID**, **Title**, **Column Type**, **Additional Fields** > **`Defauls`** | **Column** > **Create**, **Board**, **Column Title**, **Column Type**, **Options** > **Defaults (JSON)** |
| **Board Column** > **Get Many**, **Board Name or ID** | **Column** > **Get Many**, **Board** |
| **Board Group** > **Create**, **Board Name or ID**, **Name** | **Board Group** > **Create**, **Board**, **Group Name** |
| **Board Group** > **Delete**, **Board Name or ID**, **Group Name or ID** | **Board Group** > **Archive or Delete**, **Board**, **Group**, **Action**: **Delete** |
| **Board Group** > **Get Many**, **Board Name or ID** | **Board Group** > **Get Many**, **Board** |
| **Board Item** > **Add Update**, **Item ID**, **Update Text** | **Update** > **Create**, **Item Input** (**By Item ID** > **Item ID**, or **From Board** > **Board** and **Item**), **Update Text** |
| **Board Item** > **Change Column Value**, **Board Name or ID**, **Item ID**, **Column Name or ID**, **Value** | **Item** > **Update**, **Board**, **Item**, **Column Values** (**Map Columns** > **Columns**, or **Raw JSON** > **Column Values (JSON)**) |
| **Board Item** > **Change Multiple Column Values**, **Board Name or ID**, **Item ID**, **Column Values** | **Item** > **Update**, **Board**, **Item**, **Column Values** (**Raw JSON** > **Column Values (JSON)**, or **Map Columns** > **Columns**) |
| **Board Item** > **Create**, **Board Name or ID**, **Group Name or ID**, **Name**, **Additional Fields** > **Column Values** | **Item** > **Create**, **Board**, **Create As**: **Top-Level Item**, **Item Name**, **Options** > **Group Name or ID**, **Column Values** (**Map Columns** > **Columns**, or **Raw JSON** > **Column Values (JSON)**) |
| **Board Item** > **Delete**, **Item ID** | **Item** > **Archive or Delete**, **Items to Process** (**Single Item** > **Board** and **Item**, or **Multiple Items** > **Item IDs**), **Action**: **Delete** |
| **Board Item** > **Get**, **Item ID** | **Item** > **Get**, **Item Input** (**By Item ID** > **Item ID**, or **From Board** > **Board** and **Item**) |
| **Board Item** > **Get By Column Value**, **Board Name or ID**, **Column Name or ID**, **Column Value**, **Limit** | **Item** > **Get Many**, **Board**, **Filters** > **Filter** (**Column Name or ID**, **Operator Name or ID**, **Value**), **Options** > **Limit** |
| **Board Item** > **Get By Column Value**, **Return All** | Removed |
| **Board Item** > **Get Many**, **Board Name or ID**, **Group Name or ID**, **Limit** | **Item** > **Get Many**, **Board**, **Options** > **Include Groups**, **Options** > **Limit** |
| **Board Item** > **Get Many**, **Return All** | Removed |
| **Board Item** > **Move**, **Board Name or ID**, **Item ID**, **Group Name or ID** | **Item** > **Move**, **Board**, **Item**, **Move To**: **Group on the Same Board**, **Target Group Name or ID** |
