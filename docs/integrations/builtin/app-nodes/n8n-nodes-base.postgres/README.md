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

## Node versions

This page describes **node version 2.9**, the default for new **Postgres** nodes.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| 2.9 | Default | n8n 2.50.0 and n8n 3.4.0 | Not documented yet | Not documented yet |
| [2.8](version-history.md#node-version-2.8) | Supported | n8n 2.45.0 | Behavior changed | Each expression in **Query Parameters** gives one value, without splitting on commas. |
| 2.7 | Supported | n8n 2.32.0 | Not documented yet | Not documented yet |
| 2.6 | Supported | n8n 1.84.0 | Not documented yet | Not documented yet |
| 2.5 | Supported | n8n 1.53.0 | Not documented yet | Not documented yet |
| 2.4 | Supported | n8n 1.38.1 | Not documented yet | Not documented yet |
| 2.3 | Supported | n8n 1.5.0 | Not documented yet | Not documented yet |
| 2.2 | Supported | n8n 0.231.0 | Not documented yet | Not documented yet |
| 2.1 | Supported | n8n 0.227.1 | Not documented yet | Not documented yet |
| 2 | Supported | n8n 0.223.0 | Not documented yet | Not documented yet |
| 1 | Supported | n8n 0.17.0 | Not documented yet | Not documented yet |

For what each status means and how to move to a newer node version, refer to [Node versions](../../node-versions.md).

### Choose a node version

* **New workflows**: use node version 2.9.
* **Existing workflows on node version 2.8**: to use node version 2.9, add a new **Postgres** node and set it up again. Node version 2.9 has no entry in [Postgres node version history](version-history.md).
* **Existing workflows on node version 1 to 2.7**: to use a newer node version, add a new **Postgres** node and set it up again. If your workflow uses **Query Parameters** in **Execute Query**, check the **Behavior changed** entries for [node version 2.8](version-history.md#node-version-2.8).

## Supported PostgreSQL versions

The **Postgres** node supports PostgreSQL major versions from 15 to 19 (as of December 2026).

This range covers the PostgreSQL servers the node connects to. For the database n8n itself uses, refer to [Supported PostgreSQL versions for the n8n database](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/choose-n8ns-database#supported-postgresql-versions). If the node connects to the same server n8n uses for its own database, run a version that's in both ranges.

When the PostgreSQL project ends support for a major version, n8n drops that version from the range. The [PostgreSQL versioning policy](https://www.postgresql.org/support/versioning/) lists the end-of-life date for each major version. A new PostgreSQL major version is in the range once this page lists it.

n8n doesn't support versions outside this range. The node doesn't check the server version, so it still tries to connect to an unsupported server and doesn't warn you. To check your server's version, run `SHOW server_version;` with the [**Execute Query**](#execute-query) operation or any PostgreSQL client. If your server runs an older version, upgrade it to a version in the range.

## Operations <a href="#operations" id="operations"></a>

* [**Delete**](#delete): Delete an entire table or rows in a table
* [**Execute Query**](#execute-query): Execute an SQL query
* [**Insert**](#insert): Insert rows in a table
* [**Insert or Update**](#insert-or-update): Insert or update rows in a table
* [**List Schemas**](#list-schemas): List the schemas, the same ones the **Schema** dropdown offers
* [**List Tables**](#list-tables): List the tables, views, and foreign tables in a schema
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
	- **Independent**: Execute one query for each incoming item.
	- **Transaction**: Execute all queries in a transaction. If a failure occurs, Postgres rolls back all changes.
- **Output Large-Format Numbers As**: The format to output `NUMERIC` and `BIGINT` columns as:
	- **Numbers**: Use this for standard numbers.
	- **Text**: Use this if you expect numbers longer than 16 digits. Without this, numbers may be incorrect.

### Execute Query <a href="#execute-query" id="execute-query"></a>

Use this operation to execute an SQL query.

Enter these parameters:

- **Credential to connect with**: Create or select an existing [Postgres credential](../../credentials/postgres.md).
- **Operation**: Select **Execute Query**.
- **Query**: The SQL query to execute. You can use n8n [expressions](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/work-with-data/expressions-versus-data-nodes) and placeholders such as `$1`, `$2`, and `$3` for [query parameters](#use-query-parameters).

#### Execute Query options <a href="#execute-query-options" id="execute-query-options"></a>

- **Connection Timeout**: The number of seconds to try to connect to the database.
- **Delay Closing Idle Connection**: The number of seconds to wait before considering idle connections eligible for closing.
- **Query Batching**: The way to send queries to the database:
	- **Single Query**: A single query for all incoming items.
	- **Independent**: Execute one query for each incoming item.
	- **Transaction**: Execute all queries in a transaction. If a failure occurs, Postgres rolls back all changes.
- **Query Parameters**: A comma-separated list of values that you want to use as [query parameters](#use-query-parameters).
- **Treat query parameters in single quotes as text**: Whether to keep a quoted placeholder, such as `'$1'`, as literal text. The option applies only to quotes that contain just the placeholder, not to text such as `'%$1%'`. To use a value inside a pattern, build the pattern outside the quotes, such as `WHERE name LIKE '%' || $1 || '%'`. The option appears after you add **Query Parameters**, and it's off by default:
	- **Off**: n8n replaces the `$1` inside the quotes with the parameter value. For a text value, the result is invalid SQL, and Postgres returns a syntax error. To pass a value, remove the quotes: write `WHERE email = $1`, not `WHERE email = '$1'`. n8n quotes text values for you.
	- **On**: n8n leaves `'$1'` alone, so the query uses the literal text `$1`.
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
- **Mapping Column Mode** (**Data Mode** in node versions 2 and 2.1): How to map column names to incoming data:
	- **Map Each Column Manually**: Select the values to use for each column.
	- **Map Automatically** (**Auto-Map Input Data to Columns** in node versions 2 and 2.1): Automatically map incoming data to matching column names in Postgres. The incoming data field names must match the column names in Postgres for this to work. If the names don't match, use an [Edit Fields (Set) node](../../core-nodes/n8n-nodes-base.set.md) before this node to rename the fields.

#### Insert options <a href="#insert-options" id="insert-options"></a>

- **Connection Timeout**: The number of seconds to try to connect to the database.
- **Delay Closing Idle Connection**: The number of seconds to wait before considering idle connections eligible for closing.
- **Query Batching**: The way to send queries to the database:
	- **Single Query**: A single query for all incoming items.
	- **Independent**: Execute one query for each incoming item.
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
- **Mapping Column Mode** (**Data Mode** in node versions 2 and 2.1): How to map column names to incoming data:
	- **Map Each Column Manually**: Select the values to use for each column.
	- **Map Automatically** (**Auto-Map Input Data to Columns** in node versions 2 and 2.1): Automatically map incoming data to matching column names in Postgres. The incoming data field names must match the column names in Postgres for this to work. If the names don't match, use an [Edit Fields (Set) node](../../core-nodes/n8n-nodes-base.set.md) before this node to rename the fields.

#### Insert or Update options <a href="#insert-or-update-options" id="insert-or-update-options"></a>

- **Connection Timeout**: The number of seconds to try to connect to the database.
- **Delay Closing Idle Connection**: The number of seconds to wait before considering idle connections eligible for closing.
- **Query Batching**: The way to send queries to the database:
	- **Single Query**: A single query for all incoming items.
	- **Independent**: Execute one query for each incoming item.
	- **Transaction**: Execute all queries in a transaction. If a failure occurs, Postgres rolls back all changes.
- **Output Columns**: Choose which columns to output. You can select from a list of available columns or specify IDs using [expressions](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/work-with-data/expressions-versus-data-nodes).
- **Output Large-Format Numbers As**: The format to output `NUMERIC` and `BIGINT` columns as:
	- **Numbers**: Use this for standard numbers.
	- **Text**: Use this if you expect numbers longer than 16 digits. Without this, numbers may be incorrect.
- **Replace Empty Strings with NULL**: Whether to replace empty strings with NULL in input. This may be useful when working with data exported from spreadsheet software.

### List Schemas

{% hint style="info" %}
**Feature availability**

The **List Schemas** operation is available from n8n 3.5.0. No n8n 2.x release includes it.
{% endhint %}

Use this operation to list the schemas in the database. It runs a fixed, read-only query and takes no SQL, so you can give it to an **AI Agent** node as a tool without letting the agent run its own queries.

Enter these parameters:

- **Credential to connect with**: Create or select an existing [Postgres credential](../../credentials/postgres.md).
- **Operation**: Select **List Schemas**. This operation takes no **Schema** or **Table**.

The node returns one item for each schema, as `{ "schema_name": "public" }`. It runs the same query as the **Schema** dropdown, so the two always agree. The list shows the schemas that the credential's database user owns or has a privilege on. It includes the system schemas `pg_catalog` and `information_schema`, which most workflows filter out.

Like the other operations, **List Schemas** runs its query one time for each item the node receives. Turn on **Execute Once** in the node's **Settings** to run it one time.

#### List Schemas options

- **Connection Timeout**: The number of seconds to try to connect to the database.
- **Delay Closing Idle Connection**: The number of seconds to wait before considering idle connections eligible for closing.
- **Query Batching**: The way to send queries to the database:
	- **Single Query**: A single query for all incoming items.
	- **Independent**: Execute one query for each incoming item.
	- **Transaction**: Execute all queries in a transaction. If a failure occurs, Postgres rolls back all changes.
- **Output Large-Format Numbers As**: The format to output `NUMERIC` and `BIGINT` columns as. This operation returns no numeric columns, so the setting makes no difference to its output.

### List Tables

{% hint style="info" %}
**Feature availability**

The **List Tables** operation is available from n8n 3.5.0. No n8n 2.x release includes it.
{% endhint %}

Use this operation to list the tables, views, and foreign tables in a schema, for example to loop over every table in it. It runs a fixed, read-only query and takes no SQL, so you can give it to an **AI Agent** node as a tool without letting the agent run its own queries.

Enter these parameters:

- **Credential to connect with**: Create or select an existing [Postgres credential](../../credentials/postgres.md).
- **Operation**: Select **List Tables**.
- **Schema**: Choose the schema that contains the tables you want to list. Select **From List** to choose the schema from the dropdown list or **By Name** to enter the schema name. This is required and defaults to `public`. This operation takes no **Table**.

The node returns one item for each entry, as `{ "table_name": "orders", "table_type": "BASE TABLE" }`. A schema holds more than tables, so use `table_type` to tell them apart:

- `BASE TABLE` is a table. A partitioned table and each of its partitions all report `BASE TABLE`, so the list includes both.
- `VIEW` is a view.
- `FOREIGN` is a foreign table.
- `LOCAL TEMPORARY` is a temporary table that belongs to the database connection the node runs on. Temporary tables from other connections never appear.

Materialized views never appear. The list only includes entries the credential's database user owns or has a privilege on. A schema with no matching entries, or a schema name that doesn't exist, returns no items rather than an error.

#### List Tables options

- **Connection Timeout**: The number of seconds to try to connect to the database.
- **Delay Closing Idle Connection**: The number of seconds to wait before considering idle connections eligible for closing.
- **Query Batching**: The way to send queries to the database:
	- **Single Query**: A single query for all incoming items.
	- **Independent**: Execute one query for each incoming item.
	- **Transaction**: Execute all queries in a transaction. If a failure occurs, Postgres rolls back all changes.
- **Output Large-Format Numbers As**: The format to output `NUMERIC` and `BIGINT` columns as. This operation returns no numeric columns, so the setting makes no difference to its output.

{% hint style="info" %}
**List Schemas and List Tables run once for each input item**

Like the other operations, these run their query one time for each item the node receives, so three input items give you the list three times. Turn on **Execute Once** in the node's **Settings** to run the query one time. When you connect the node to an **AI Agent** node as a tool, **Execute Once** isn't available, and the node runs its query each time the agent calls the tool.
{% endhint %}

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

**Select** returns either all matching rows or the first rows up to the **Limit** value. From n8n 2.50.0 and n8n 3.4.0, on node version 2.7 and higher, **Select** also has a [**Start After**](#read-a-postgres-table-page-by-page-with-start-after) parameter that reads a large table page by page. On earlier n8n releases and node versions, **Select** has no offset or cursor option. To read a large table in batches on those versions, use [**Execute Query**](#execute-query) with a query such as `SELECT * FROM orders WHERE id > $1 ORDER BY id LIMIT 1000`. In [**Query Parameters**](#use-query-parameters), set `$1` to the last `id` you read. To avoid skipped or repeated rows:

- Use a unique column that can't be NULL. On any other column, the node skips some rows without an error.
- Don't use a timestamp column. n8n keeps only milliseconds for a `timestamp with time zone`, and for a `timestamp without time zone` before node version 2.9, so the last row of a batch can come back in the next one.
- For a `NUMERIC` or `BIGINT` column, set **Output Large-Format Numbers As** to **Text**, so the last value keeps all its digits.
- Changes to the table while you read can still skip or repeat rows, for example a row whose value in that column changes between batches.

Run the node again with the last value from the previous batch, for example in a loop, until a batch returns no rows. Pass the node a single item that holds the last value, because the node runs the query once for each input item.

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
	- **Independent**: Execute one query for each incoming item.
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
- **Mapping Column Mode** (**Data Mode** in node versions 2 and 2.1): How to map column names to incoming data:
	- **Map Each Column Manually**: Select the values to use for each column.
	- **Map Automatically** (**Auto-Map Input Data to Columns** in node versions 2 and 2.1): Automatically map incoming data to matching column names in Postgres. The incoming data field names must match the column names in Postgres for this to work. If the names don't match, use an [Edit Fields (Set) node](../../core-nodes/n8n-nodes-base.set.md) before this node to rename the fields.

#### Update options <a href="#update-options" id="update-options"></a>

- **Connection Timeout**: The number of seconds to try to connect to the database.
- **Delay Closing Idle Connection**: The number of seconds to wait before considering idle connections eligible for closing.
- **Query Batching**: The way to send queries to the database:
	- **Single Query**: A single query for all incoming items.
	- **Independent**: Execute one query for each incoming item.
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

If your query has a placeholder inside single quotes, such as `'$1'`, refer to **Treat query parameters in single quotes as text** in [Execute Query options](#execute-query-options).

## Common issues <a href="#common-issues" id="common-issues"></a>

For common questions or issues and suggested solutions, refer to [Common issues](common-issues.md).

## Version history

The version history for each node version is on its own page: [Postgres node version history](version-history.md).
