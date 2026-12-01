---
title: Postgres node documentation
description: >-
  Learn how to use the Postgres node in n8n. Follow technical documentation to
  integrate Postgres node into your workflows.
contentType:
  - integration
  - reference
priority: critical
nodeTitle: n8n-nodes-base.postgres
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-base.postgres/index.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.postgres'
url: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.postgres'
layout:
  description:
    visible: false
---

# Postgres node <a href="#postgres-node" id="postgres-node"></a>

Use the Postgres node to automate work in Postgres, and integrate Postgres with other applications. n8n has built-in support for a wide range of Postgres features, including executing queries, as well as inserting and updating rows in a database. 

On this page, you'll find a list of operations the Postgres node supports and links to more resources.

{% hint style="info" %}
**Credentials**

Refer to [Postgres credentials](../../credentials/postgres.md) for guidance on setting up authentication.
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/6vuTxJwns2nA8U7V56ij/" %}

## Operations <a href="#operations" id="operations"></a>

* [**Delete**](#delete): Delete an entire table or rows in a table
* [**Execute Query**](#execute-query): Execute an SQL query
* [**Insert**](#insert): Insert rows in a table
* [**Insert or Update**](#insert-or-update): Insert or update rows in a table
* [**Select**](#select): Select rows from a table
* [**Update**](#update): Update rows in a table

### Delete <a href="#delete" id="delete"></a>

Use this operation to delete an entire table or rows in a table.

Enter these parameters:

- **Credential to connect with**: Create or select an existing [Postgres credential](../../credentials/postgres.md).
- **Operation**: Select **Delete**.
- **Schema**: Choose the schema that contains the table you want to work on. Select **From list** to choose the schema from the dropdown list or **By Name** to enter the schema name.
- **Table**: Choose the table that you want to work on. Select **From list** to choose the table from the dropdown list or **By Name** to enter the table name.
- **Command**: The deletion action to take:
	- **Truncate**: Removes the table's data but preserves the table's structure.
		- **Restart Sequences**: Whether to reset auto increment columns to their initial values as part of the Truncate process.
	- **Delete**: Delete the rows that match the "Select Rows" condition. If you don't select anything, Postgres deletes all rows.
		- **Select Rows**: Define a **Column**, **Operator**, and **Value** to match rows on.
		- **Combine Conditions**: How to combine the conditions in "Select Rows". **AND** requires all conditions to be true, while **OR** requires at least one condition to be true.
	- **Drop**: Deletes the table's data and structure permanently.

#### Delete options <a href="#delete-options" id="delete-options"></a>

- **Cascade**: Whether to also drop all objects that depend on the table, like views and sequences. Available if using **Truncate** or **Drop** commands.
- **Connection Timeout**: The number of seconds to try to connect to the database.
- **Delay Closing Idle Connection**: The number of seconds to wait before considering idle connections eligible for closing.
- **Query Batching**: The way to send queries to the database:
	- **Single Query**: A single query for all incoming items.
	- **Independently**: Execute one query per incoming item of the execution.
	- **Transaction**: Execute all queries in a transaction. If a failure occurs, Postgres rolls back all changes.
- **Output Large-Format Numbers As**: The format to output `NUMERIC` and `BIGINT` columns as:
	- **Numbers**: Use this for standard numbers.
	- **Text**: Use this if you expect numbers longer than 16 digits. Without this, numbers may be incorrect.

### Execute Query <a href="#execute-query" id="execute-query"></a>

Use this operation to execute an SQL query.

Enter these parameters:

- **Credential to connect with**: Create or select an existing [Postgres credential](../../credentials/postgres.md).
- **Operation**: Select **Execute Query**.
- **Query**: The SQL query to execute. You can use n8n [expressions](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/work-with-data/expressions-versus-data-nodes) and tokens like `$1`, `$2`, and `$3` to build [prepared statements](https://www.postgresql.org/docs/current/sql-prepare.html) to use with [query parameters](#use-query-parameters).

#### Execute Query options <a href="#execute-query-options" id="execute-query-options"></a>

- **Connection Timeout**: The number of seconds to try to connect to the database.
- **Delay Closing Idle Connection**: The number of seconds to wait before considering idle connections eligible for closing.
- **Query Batching**: The way to send queries to the database:
	- **Single Query**: A single query for all incoming items.
	- **Independently**: Execute one query per incoming item of the execution.
	- **Transaction**: Execute all queries in a transaction. If a failure occurs, Postgres rolls back all changes.
- **Query Parameters**: A comma-separated list of values that you want to use as [query parameters](#use-query-parameters).
- **Output Large-Format Numbers As**: The format to output `NUMERIC` and `BIGINT` columns as:
	- **Numbers**: Use this for standard numbers.
	- **Text**: Use this if you expect numbers longer than 16 digits. Without this, numbers may be incorrect.
- **Replace Empty Strings with NULL**: Whether to replace empty strings with NULL in input. This may be useful when working with data exported from spreadsheet software.

### Insert <a href="#insert" id="insert"></a>

Use this operation to insert rows in a table.

Enter these parameters:

- **Credential to connect with**: Create or select an existing [Postgres credential](../../credentials/postgres.md).
- **Operation**: Select **Insert**.
- **Schema**: Choose the schema that contains the table you want to work on. Select **From list** to choose the schema from the dropdown list or **By Name** to enter the schema name.
- **Table**: Choose the table that you want to work on. Select **From list** to choose the table from the dropdown list or **By Name** to enter the table name.
- **Mapping Column Mode**: How to map column names to incoming data:
	- **Map Each Column Manually**: Select the values to use for each column.
	- **Map Automatically**: Automatically map incoming data to matching column names in Postgres. The incoming data field names must match the column names in Postgres for this to work. If necessary, consider using the [edit fields (set) node](../../core-nodes/n8n-nodes-base.set.md) before this node to adjust the format as needed.

#### Insert options <a href="#insert-options" id="insert-options"></a>

- **Connection Timeout**: The number of seconds to try to connect to the database.
- **Delay Closing Idle Connection**: The number of seconds to wait before considering idle connections eligible for closing.
- **Query Batching**: The way to send queries to the database:
	- **Single Query**: A single query for all incoming items.
	- **Independently**: Execute one query per incoming item of the execution.
	- **Transaction**: Execute all queries in a transaction. If a failure occurs, Postgres rolls back all changes.
- **Output Columns**: Choose which columns to output. You can select from a list of available columns or specify IDs using [expressions](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/work-with-data/expressions-versus-data-nodes).
- **Output Large-Format Numbers As**: The format to output `NUMERIC` and `BIGINT` columns as:
	- **Numbers**: Use this for standard numbers.
	- **Text**: Use this if you expect numbers longer than 16 digits. Without this, numbers may be incorrect.
- **Skip on Conflict**: Whether to skip the row if the insert violates a unique or exclusion constraint instead of throwing an error.
- **Replace Empty Strings with NULL**: Whether to replace empty strings with NULL in input. This may be useful when working with data exported from spreadsheet software.

### Insert or Update <a href="#insert-or-update" id="insert-or-update"></a>

Use this operation to insert or update rows in a table.

Enter these parameters:

- **Credential to connect with**: Create or select an existing [Postgres credential](../../credentials/postgres.md).
- **Operation**: Select **Insert or Update**.
- **Schema**: Choose the schema that contains the table you want to work on. Select **From list** to choose the schema from the dropdown list or **By Name** to enter the schema name.
- **Table**: Choose the table that you want to work on. Select **From list** to choose the table from the dropdown list or **By Name** to enter the table name.
- **Mapping Column Mode**: How to map column names to incoming data:
	- **Map Each Column Manually**: Select the values to use for each column.
	- **Map Automatically**: Automatically map incoming data to matching column names in Postgres. The incoming data field names must match the column names in Postgres for this to work. If necessary, consider using the [edit fields (set) node](../../core-nodes/n8n-nodes-base.set.md) before this node to adjust the format as needed.

#### Insert or Update options <a href="#insert-or-update-options" id="insert-or-update-options"></a>

- **Connection Timeout**: The number of seconds to try to connect to the database.
- **Delay Closing Idle Connection**: The number of seconds to wait before considering idle connections eligible for closing.
- **Query Batching**: The way to send queries to the database:
	- **Single Query**: A single query for all incoming items.
	- **Independently**: Execute one query per incoming item of the execution.
	- **Transaction**: Execute all queries in a transaction. If a failure occurs, Postgres rolls back all changes.
- **Output Columns**: Choose which columns to output. You can select from a list of available columns or specify IDs using [expressions](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/work-with-data/expressions-versus-data-nodes).
- **Output Large-Format Numbers As**: The format to output `NUMERIC` and `BIGINT` columns as:
	- **Numbers**: Use this for standard numbers.
	- **Text**: Use this if you expect numbers longer than 16 digits. Without this, numbers may be incorrect.
- **Replace Empty Strings with NULL**: Whether to replace empty strings with NULL in input. This may be useful when working with data exported from spreadsheet software.

### Select <a href="#select" id="select"></a>

Use this operation to select rows in a table.

Enter these parameters:

- **Credential to connect with**: Create or select an existing [Postgres credential](../../credentials/postgres.md).
- **Operation**: Select **Select**.
- **Schema**: Choose the schema that contains the table you want to work on. Select **From list** to choose the schema from the dropdown list or **By Name** to enter the schema name.
- **Table**: Choose the table that you want to work on. Select **From list** to choose the table from the dropdown list or **By Name** to enter the table name.
- **Return All**: Whether to return all results or only up to a given limit.
- **Limit**: The maximum number of items to return when **Return All** is disabled.
- **Start After**: Read a large table one page at a time. This parameter is available when **Return All** is disabled. Refer to [Read a Postgres table page by page with Start After](#read-a-postgres-table-page-by-page-with-start-after).
- **Select Rows**: Set the conditions to select rows. Define a **Column**, **Operator**, and **Value** to match rows on. If you don't select anything, Postgres selects all rows.
- **Combine Conditions**: How to combine the conditions in **Select Rows**. **AND** requires all conditions to be true, while **OR** requires at least one condition to be true.
- **Sort**: Choose how to sort the selected rows. Choose a **Column** from a list or by ID and a sort **Direction**.

#### Read a Postgres table page by page with Start After

{% hint style="info" %}
**Feature availability**

The **Start After** parameter of the Postgres node is available from n8n 2.50.0 and n8n 3.4.0. It shows on nodes with node version 2.7 or higher.
{% endhint %}

**Start After** lets the **Select** operation of the Postgres node read a large table one page at a time. **Limit** sets the page size. Each run returns the rows that come after the last row of the previous page.

To read a table page by page:

1. Turn off **Return All** and set **Limit** to the number of rows you want in each page.
2. Select **Add Start After**.
3. In **Column**, choose the column to page by, for example the primary key.
4. Leave **Value** empty to get the first page.
5. To get the next page, set **Value** to the value of **Column** in the last row of the previous page.
6. Repeat until a page returns fewer rows than **Limit**.

The node runs once for each input item. In a loop, pass it only the last row of the previous page, for example with a **Limit** node that keeps the last item. Then set **Value** with an expression like `{{ $json.id }}`.

Conditions in **Select Rows** apply to every page.

The node checks **Column** before each page and stops with an error that names the problem. **Column** must meet these requirements:

- It has a primary key or a unique index on that column alone. A unique index on more than one column, with a `WHERE` condition, or on an expression doesn't count.
- It's `NOT NULL`.
- Its type isn't `timestamp`, `timestamptz`, `bytea`, `interval`, `json`, `jsonb`, or an array.
- For a text column, no row has empty text. An empty **Value** means the first page, so a page that ends on that row would start the table again.
- It's in **Output Columns**, if you set that option.

For a `numeric` column, set **Output Large-Format Numbers As** to **Text** in the options. Do the same for a `bigint` column with values above 9007199254740991 or below -9007199254740991.

**Start After** doesn't work on a view, or on a table that other tables inherit from. A partitioned table works.

**Start After** sets the sort order of the pages:

- Without **Sort** rules, the node sorts by **Column** in ascending order.
- If you add **Sort** rules, **Column** must be the first rule.
- To get the highest values first, sort **Column** in descending order. Each page then returns the rows before **Value**.

#### Select options <a href="#select-options" id="select-options"></a>

- **Connection Timeout**: The number of seconds to try to connect to the database.
- **Delay Closing Idle Connection**: The number of seconds to wait before considering idle connections eligible for closing.
- **Query Batching**: The way to send queries to the database:
	- **Single Query**: A single query for all incoming items.
	- **Independently**: Execute one query per incoming item of the execution.
	- **Transaction**: Execute all queries in a transaction. If a failure occurs, Postgres rolls back all changes.
- **Output Columns**: Choose which columns to output. You can select from a list of available columns or specify IDs using [expressions](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/work-with-data/expressions-versus-data-nodes).
- **Output Large-Format Numbers As**: The format to output `NUMERIC` and `BIGINT` columns as:
	- **Numbers**: Use this for standard numbers.
	- **Text**: Use this if you expect numbers longer than 16 digits. Without this, numbers may be incorrect.

### Update <a href="#update" id="update"></a>

Use this operation to update rows in a table.

Enter these parameters:

- **Credential to connect with**: Create or select an existing [Postgres credential](../../credentials/postgres.md).
- **Operation**: Select **Update**.
- **Schema**: Choose the schema that contains the table you want to work on. Select **From list** to choose the schema from the dropdown list or **By Name** to enter the schema name.
- **Table**: Choose the table that you want to work on. Select **From list** to choose the table from the dropdown list or **By Name** to enter the table name.
- **Mapping Column Mode**: How to map column names to incoming data:
	- **Map Each Column Manually**: Select the values to use for each column.
	- **Map Automatically**: Automatically map incoming data to matching column names in Postgres. The incoming data field names must match the column names in Postgres for this to work. If necessary, consider using the [edit fields (set) node](../../core-nodes/n8n-nodes-base.set.md) before this node to adjust the format as needed.

#### Update options <a href="#update-options" id="update-options"></a>

- **Connection Timeout**: The number of seconds to try to connect to the database.
- **Delay Closing Idle Connection**: The number of seconds to wait before considering idle connections eligible for closing.
- **Query Batching**: The way to send queries to the database:
	- **Single Query**: A single query for all incoming items.
	- **Independently**: Execute one query per incoming item of the execution.
	- **Transaction**: Execute all queries in a transaction. If a failure occurs, Postgres rolls back all changes.
- **Output Columns**: Choose which columns to output. You can select from a list of available columns or specify IDs using [expressions](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/work-with-data/expressions-versus-data-nodes).
- **Output Large-Format Numbers As**: The format to output `NUMERIC` and `BIGINT` columns as:
	- **Numbers**: Use this for standard numbers.
	- **Text**: Use this if you expect numbers longer than 16 digits. Without this, numbers may be incorrect.
- **Replace Empty Strings with NULL**: Whether to replace empty strings with NULL in input. This may be useful when working with data exported from spreadsheet software.

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>


[Browse n8n-nodes-base.postgres integration templates](https://n8n.io/integrations/postgres) or [search all templates](https://n8n.io/workflows/)

## Related resources <a href="#related-resources" id="related-resources"></a>

n8n provides a trigger node for Postgres. Refer to the [Postgres Trigger node documentation](../../trigger-nodes/n8n-nodes-base.postgrestrigger.md) for more information.

## Use query parameters <a href="#use-query-parameters" id="use-query-parameters"></a>

When creating a query to run on a Postgres database, you can use the **Query Parameters** field in the **Options** section to load data into the query. n8n sanitizes data in query parameters, which prevents SQL injection.

For example, you want to find a person by their email address. Given the following input data:

```js
[
    {
        "email": "alex@example.com",
        "name": "Alex",
        "age": 21 
    },
    {
        "email": "jamie@example.com",
        "name": "Jamie",
        "age": 33 
    }
]
```

You can write a query like:

```sql
SELECT * FROM $1:name WHERE email = $2;
```

Then in **Query Parameters**, provide the field values to use. You can provide fixed values or expressions. For this example, use expressions so the node can pull the email address from each input item in turn:

```js
// users is an example table name
{{ [ 'users', $json.email ] }} 
```

## Common issues <a href="#common-issues" id="common-issues"></a>

For common questions or issues and suggested solutions, refer to [Common issues](common-issues.md).
