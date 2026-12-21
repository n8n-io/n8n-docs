---
title: MySQL node documentation
description: >-
  Learn how to use the MySQL node in n8n. Follow technical documentation to
  integrate MySQL node into your workflows.
contentType:
  - integration
  - reference
priority: high
nodeTitle: n8n-nodes-base.mysql
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-base.mysql/index.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.mysql'
url: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.mysql'
layout:
  description:
    visible: false
---

# MySQL node <a href="#mysql-node" id="mysql-node"></a>

Use the MySQL node to automate work in MySQL, and integrate MySQL with other applications. n8n has built-in support for a wide range of MySQL features, including executing an SQL query, as well as inserting, and updating rows in a database.

On this page, you'll find a list of operations the MySQL node supports and links to more resources.

{% hint style="info" %}
**Credentials**

Refer to [MySQL credentials](../../credentials/mysql.md) for guidance on setting up authentication.
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/6vuTxJwns2nA8U7V56ij/" %}

{% hint style="info" %}
**The credential sets the default database**

The node connects to the database named in the credential, and every operation uses that database by default. From n8n 3.5.0, the **Delete**, **Insert**, **Insert or Update**, **Select**, and **Update** operations have a **Database** parameter that sets another database on the same server. Refer to [Use a table in another MySQL database](#use-a-table-in-another-mysql-database).

**Execute SQL** has no **Database** parameter. In an **Execute SQL** query, and in the table operations on earlier releases, write a qualified name like `other_database.table_name`. For a table operation, enter it in the **Name** option of the **Table** field. The **From List** option of **Table** and the column lists then only cover the credential's database, so set the columns with an expression.

The user in the credential needs permission for the other database. Another server needs another credential.
{% endhint %}

## Operations <a href="#operations" id="operations"></a>

* [Delete](#delete)
* [Execute SQL](#execute-sql)
* [Insert](#insert)
* [Insert or Update](#insert-or-update)
* [Select](#select)
* [Update](#update)

### Delete <a href="#delete" id="delete"></a>

Use this operation to delete an entire table or rows in a table.

Enter these parameters:

- **Credential to connect with**: Create or select an existing [MySQL credential](../../credentials/mysql.md).
- **Operation**: Select **Delete**.
- **Database**: The database that contains the table. Select **From List** to choose the database from the dropdown list, or **Name** to enter the database name. Empty by default. Leave it empty to use the credential's database. When you set it, the **From List** option of **Table** and the column lists show the tables and columns of that database. Refer to [Use a table in another MySQL database](#use-a-table-in-another-mysql-database).
- **Table**: Choose the table that you want to work on. Select **From List** to choose the table from the dropdown list, or **Name** to enter the table name.
- **Command**: The deletion action to take:
    - **Truncate**: Removes the table's data and keeps the table's structure. This is the default.
    - **Delete**: Deletes the rows that match the **Select Rows** conditions. If you set no conditions, this deletes all rows in the table.
    - **Drop**: Deletes the table's data and the table's structure permanently.
- **Select Rows**: Set the conditions that select the rows to delete. Each condition takes a **Column**, an **Operator**, and a **Value**. Available when **Command** is **Delete**. If you set no conditions, the node deletes all rows.
- **Combine Conditions**: How to combine the conditions in **Select Rows**. **AND** requires every condition to be true. **OR** requires at least one condition to be true. Available when **Command** is **Delete**.

#### Delete options <a href="#delete-options" id="delete-options"></a>

- **Connection Timeout**: The number of seconds to wait when connecting to the database. Default is 30. Until you add this option, the node uses the credential's **Connect Timeout**. See [How long the node waits to connect](#how-long-the-node-waits-to-connect).
- **Connections Limit**: The maximum number of connections to the database. Default is 10. A high value can cause performance problems and can crash the database.
- **Output Query Execution Details**: Whether to output the details of the executed query for each statement, instead of a confirmation of success. Default is off.
- **Query Batching**: The way to send queries to the database:
    - **Single Query**: One query for all incoming items. This is the default.
    - **Independent**: One query for each incoming item.
    - **Transaction**: All queries in one transaction. If one query fails, the node rolls back every change. The **Truncate** and **Drop** commands are an exception: MySQL commits them as it runs them, so a rollback can't undo them.

### Execute SQL <a href="#execute-sql" id="execute-sql"></a>

Use this operation to run an SQL query that the other operations don't cover.

Enter these parameters:

- **Credential to connect with**: Create or select an existing [MySQL credential](../../credentials/mysql.md).
- **Operation**: Select **Execute SQL**.
- **Query**: The SQL query to run. You can use n8n [expressions](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/work-with-data/expressions-versus-data-nodes), and tokens like `$1`, `$2`, and `$3` with [query parameters](#use-query-parameters).

#### Execute SQL options <a href="#execute-sql-options" id="execute-sql-options"></a>

- **Connection Timeout**: The number of seconds to wait when connecting to the database. Default is 30. Until you add this option, the node uses the credential's **Connect Timeout**. See [How long the node waits to connect](#how-long-the-node-waits-to-connect).
- **Connections Limit**: The maximum number of connections to the database. Default is 10.
- **Output Decimals as Numbers**: Whether to output `DECIMAL` columns as numbers instead of strings. Default is off. Refer to [Decimal numbers returned as strings](common-issues.md#decimal-numbers-returned-as-strings).
- **Output Large-Format Numbers As**: How to return `BIGINT` values. The node behaves as **Numbers** until you add this option. `DECIMAL` columns have their own option, **Output Decimals as Numbers**, and this option doesn't change them.
    - **Text**: Returns every `BIGINT` as a string. n8n selects this choice when you add the option.
    - **Numbers**: Returns a `BIGINT` as a number when JavaScript can hold the full value. Larger values come back as strings, so the type can change from row to row.
- **Output Query Execution Details**: Whether to output one item for each statement, with the statement in `sql` and its result in `data`. When off, a `SELECT` returns one item for each row, and other statements return `success: true`. Default is off.
- **Query Batching**: The way to send queries to the database:
    - **Single Query**: One query for all incoming items. This is the default.
    - **Independent**: One query for each incoming item.
    - **Transaction**: All queries in one transaction. If one query fails, the node rolls back every change. A statement that changes the schema, such as `CREATE`, `ALTER`, `DROP`, or `TRUNCATE`, is an exception: MySQL [commits it as it runs it](https://dev.mysql.com/doc/refman/8.4/en/implicit-commit.html), so a rollback can't undo it.
- **Query Parameters**: A comma-separated list of the values to use as [query parameters](#use-query-parameters).
- **Replace Empty Strings with NULL**: Whether to replace empty strings in the input with NULL. Default is off. This is useful for data exported from spreadsheet software.

### Insert <a href="#insert" id="insert"></a>

Use this operation to insert rows in a table.

Enter these parameters:

- **Credential to connect with**: Create or select an existing [MySQL credential](../../credentials/mysql.md).
- **Operation**: Select **Insert**.
- **Database**: The database that contains the table. Select **From List** to choose the database from the dropdown list, or **Name** to enter the database name. Empty by default. Leave it empty to use the credential's database. When you set it, the **From List** option of **Table** and the column lists show the tables and columns of that database. Refer to [Use a table in another MySQL database](#use-a-table-in-another-mysql-database).
- **Table**: Choose the table that you want to work on. Select **From List** to choose the table from the dropdown list, or **Name** to enter the table name.
- **Data Mode**: How to map incoming data to the table columns:
    - **Auto-Map Input Data to Columns**: Use this when the names of the incoming fields match the column names. This is the default.
    - **Map Each Column Manually**: Set the value for each column yourself.
- **Values to Send**: The **Column** and **Value** pairs to insert. Available when **Data Mode** is **Map Each Column Manually**.

#### Insert options <a href="#insert-options" id="insert-options"></a>

- **Connection Timeout**: The number of seconds to wait when connecting to the database. Default is 30. Until you add this option, the node uses the credential's **Connect Timeout**. See [How long the node waits to connect](#how-long-the-node-waits-to-connect).
- **Connections Limit**: The maximum number of connections to the database. Default is 10.
- **Load Rows With LOAD DATA**: Whether to send all rows in one `LOAD DATA LOCAL INFILE` statement, which is faster for many rows. Default is off. The server must have `local_infile` set to `ON`. When on, the node hides **Query Batching**, **Priority**, and **Output Query Execution Details**, and outputs one item for all rows. **Load Rows With LOAD DATA** is available from n8n 3.6.0, on node version 2.5 and higher. Refer to [Insert rows in bulk with LOAD DATA](#insert-rows-in-bulk-with-load-data).
- **Output Query Execution Details**: Whether to output the details of the executed query for each statement, instead of a confirmation of success. Default is off.
- **Priority**: The priority of the INSERT statement. The node sends no priority keyword until you add this option. MySQL honours the setting only on storage engines that lock whole tables, such as MyISAM. On InnoDB, the default engine, both choices do nothing.
    - **Low Priority**: Delays the insert until no other client reads from the table. n8n selects this choice when you add the option.
    - **High Priority**: Overrides the server's `--low-priority-updates` option, and stops the server from using concurrent inserts.
- **Query Batching**: The way to send queries to the database:
    - **Single Query**: One query for all incoming items. This is the default.
    - **Independent**: One query for each incoming item.
    - **Transaction**: All queries in one transaction. If one query fails, the node rolls back every change.
- **Replace Empty Strings with NULL**: Whether to replace empty strings in the input with NULL. Default is off.
- **Skip on Conflict**: Whether to skip a row that duplicates an existing primary key or unique index, instead of throwing an error. Default is off. The node sends `INSERT IGNORE`, so MySQL also turns some other errors into warnings and stores an adjusted value, for example a truncated string. Refer to MySQL's [IGNORE documentation](https://dev.mysql.com/doc/refman/8.4/en/sql-mode.html#ignore-effect-on-execution). With **Load Rows With LOAD DATA** on, this option also decides whether the node keeps the valid rows when MySQL rejects some. Refer to [How LOAD DATA handles rejected rows](#how-load-data-handles-rejected-rows).

### Insert or Update <a href="#insert-or-update" id="insert-or-update"></a>

Use this operation to insert a row, or to update it when it already exists.

The node sends an `INSERT ... ON DUPLICATE KEY UPDATE` statement. MySQL compares the new row with the table's primary key and unique indexes. It updates the row that matches one of those keys, and inserts a new row when no row matches.

Enter these parameters:

- **Credential to connect with**: Create or select an existing [MySQL credential](../../credentials/mysql.md).
- **Operation**: Select **Insert or Update**.
- **Database**: The database that contains the table. Select **From List** to choose the database from the dropdown list, or **Name** to enter the database name. Empty by default. Leave it empty to use the credential's database. When you set it, the **From List** option of **Table** and the column lists show the tables and columns of that database. Refer to [Use a table in another MySQL database](#use-a-table-in-another-mysql-database).
- **Table**: Choose the table that you want to work on. Select **From List** to choose the table from the dropdown list, or **Name** to enter the table name.
- **Columns**: The values to write and the column that identifies the row. **Columns** is available from n8n 3.6.0, on node version 2.7 and higher. Refer to [Map columns for Update and Insert or Update](#map-columns-for-update-and-insert-or-update).
    - **Mapping Column Mode**: How to map incoming data to the table columns. **Map Each Column Manually** is the default. **Map Automatically** sends the fields of the input item, so their names must match the column names.
    - **Column to match on**: The column that identifies the row. You can only choose a column that has the primary key or a unique index on that column alone.
    - **Values to Send**: The value for each column. Available when **Mapping Column Mode** is **Map Each Column Manually**.
- **Data Mode**: How to map incoming data to the table columns. **Data Mode** is available on node version 2.6 and earlier.
    - **Auto-Map Input Data to Columns**: Use this when the names of the incoming fields match the column names. This is the default.
    - **Map Each Column Below**: Set the value for each column yourself.
- **Column to Match On**: The column that identifies the row. The node keeps this column out of the update part of the statement, so an update never changes it. Give this column the primary key or a unique index, because MySQL uses those keys to find the row. **Column to Match On** is available on node version 2.6 and earlier.
- **Value of Column to Match On**: The value to look for in **Column to Match On**. **Value of Column to Match On** is available on node version 2.6 and earlier, when **Data Mode** is **Map Each Column Below**.
- **Values to Send**: The **Column** and **Value** pairs to write. **Values to Send** is available on node version 2.6 and earlier, when **Data Mode** is **Map Each Column Below**.

#### Insert or Update options <a href="#insert-or-update-options" id="insert-or-update-options"></a>

- **Connection Timeout**: The number of seconds to wait when connecting to the database. Default is 30. Until you add this option, the node uses the credential's **Connect Timeout**. See [How long the node waits to connect](#how-long-the-node-waits-to-connect).
- **Connections Limit**: The maximum number of connections to the database. Default is 10.
- **Output Query Execution Details**: Whether to output the details of the executed query for each statement, instead of a confirmation of success. Default is off.
- **Query Batching**: The way to send queries to the database:
    - **Single Query**: One query for all incoming items. This is the default.
    - **Independent**: One query for each incoming item.
    - **Transaction**: All queries in one transaction. If one query fails, the node rolls back every change.
- **Replace Empty Strings with NULL**: Whether to replace empty strings in the input with NULL. Default is off.

### Select <a href="#select" id="select"></a>

Use this operation to select rows from a table.

Enter these parameters:

- **Credential to connect with**: Create or select an existing [MySQL credential](../../credentials/mysql.md).
- **Operation**: Select **Select**.
- **Database**: The database that contains the table. Select **From List** to choose the database from the dropdown list, or **Name** to enter the database name. Empty by default. Leave it empty to use the credential's database. When you set it, the **From List** option of **Table** and the column lists show the tables and columns of that database. Refer to [Use a table in another MySQL database](#use-a-table-in-another-mysql-database).
- **Table**: Choose the table that you want to work on. Select **From List** to choose the table from the dropdown list, or **Name** to enter the table name.
- **Return All**: Whether to return all the rows that match, or only up to **Limit**. Default is off.
- **Limit**: The maximum number of rows to return. Default is 50. Available when **Return All** is off.
- **Start After**: Read a large table one page at a time. Available when **Return All** is off. Refer to [Read a MySQL table page by page with Start After](#read-a-mysql-table-page-by-page-with-start-after).
- **Select Rows**: Set the conditions that select the rows. Each condition takes a **Column**, an **Operator**, and a **Value**. If you set no conditions, the node selects all rows.
- **Combine Conditions**: How to combine the conditions in **Select Rows**. **AND** requires every condition to be true. **OR** requires at least one condition to be true.
- **Sort**: Choose how to sort the selected rows. Each rule takes a **Column** and a **Direction**.

#### Read a MySQL table page by page with Start After

{% hint style="info" %}
**Feature availability**

The **Start After** parameter of the MySQL node is available from n8n 2.50.0 and n8n 3.4.0.
{% endhint %}

**Start After** lets the **Select** operation of the MySQL node read a large table one page at a time. **Limit** sets the page size. Each run returns the rows that come after the last row of the previous page.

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

- It has a primary key or a unique index on that column alone. A unique index on more than one column doesn't count.
- It's `NOT NULL`.
- Its type is an integer type from `TINYINT` to `BIGINT`, `DECIMAL`, `CHAR`, `VARCHAR`, or one of the `TEXT` types. The node refuses other types, such as dates and timestamps.
- For a text column, no row has empty text. An empty **Value** means the first page, so a page that ends on that row would start the table again.
- It's in **Output Columns**, if you set that option.

For a `DECIMAL` column, keep **Output Decimals as Numbers** off. For a `BIGINT` column with values above 9007199254740991 or below -9007199254740991, keep **Output Large-Format Numbers As** set to **Text**.

**Start After** sets the sort order of the pages:

- Without **Sort** rules, the node sorts by **Column** in ascending order.
- If you add **Sort** rules, **Column** must be the first rule.
- To get the highest values first, sort **Column** in descending order. Each page then returns the rows before **Value**.

On earlier n8n releases, **Select** has no **Start After** parameter and no offset. To read a large table in pages there, add a **Select Rows** condition like `id` **Greater Than** the last ID you read, and a **Sort** rule on the same column with the **Direction** set to ascending. Update the last ID after each run. This works for numeric columns only. For other columns, use **Execute SQL** and write the query yourself.

#### Select options <a href="#select-options" id="select-options"></a>

- **Connection Timeout**: The number of seconds to wait when connecting to the database. Default is 30. Until you add this option, the node uses the credential's **Connect Timeout**. See [How long the node waits to connect](#how-long-the-node-waits-to-connect).
- **Connections Limit**: The maximum number of connections to the database. Default is 10.
- **Output Columns**: Choose which columns to return. Select from the list, which starts with `*` for every column, or specify IDs using an [expression](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/work-with-data/expressions-versus-data-nodes). The node returns every column until you add this option. If you add the option and select no column, the node sends an incomplete query and MySQL reports a syntax error.
- **Output Decimals as Numbers**: Whether to output `DECIMAL` columns as numbers instead of strings. Default is off. Refer to [Decimal numbers returned as strings](common-issues.md#decimal-numbers-returned-as-strings).
- **Output Large-Format Numbers As**: How to return `BIGINT` values. The node behaves as **Numbers** until you add this option. `DECIMAL` columns have their own option, **Output Decimals as Numbers**, and this option doesn't change them.
    - **Text**: Returns every `BIGINT` as a string. n8n selects this choice when you add the option.
    - **Numbers**: Returns a `BIGINT` as a number when JavaScript can hold the full value. Larger values come back as strings, so the type can change from row to row.
- **Output Query Execution Details**: Whether to output one item for each query, with the statement in `sql` and the rows in `data`, instead of one item for each row. Default is off.
- **Query Batching**: The way to send queries to the database:
    - **Single Query**: One query for all incoming items. This is the default.
    - **Independent**: One query for each incoming item.
    - **Transaction**: All queries in one transaction. If one query fails, the node rolls back every change.
- **Select Distinct**: Whether to remove duplicate rows from the result. Default is off.

### Update <a href="#update" id="update"></a>

Use this operation to update rows in a table.

Enter these parameters:

- **Credential to connect with**: Create or select an existing [MySQL credential](../../credentials/mysql.md).
- **Operation**: Select **Update**.
- **Database**: The database that contains the table. Select **From List** to choose the database from the dropdown list, or **Name** to enter the database name. Empty by default. Leave it empty to use the credential's database. When you set it, the **From List** option of **Table** and the column lists show the tables and columns of that database. Refer to [Use a table in another MySQL database](#use-a-table-in-another-mysql-database).
- **Table**: Choose the table that you want to work on. Select **From List** to choose the table from the dropdown list, or **Name** to enter the table name.
- **Columns**: The values to write and the column that selects the rows to update. **Columns** is available from n8n 3.6.0, on node version 2.7 and higher. Refer to [Map columns for Update and Insert or Update](#map-columns-for-update-and-insert-or-update).
    - **Mapping Column Mode**: How to map incoming data to the table columns. **Map Each Column Manually** is the default. **Map Automatically** sends the fields of the input item, so their names must match the column names.
    - **Column to match on**: The column that selects the rows to update. You can choose any column. The node writes it into the `WHERE` clause and never changes it.
    - **Values to Update**: The value for each column. Available when **Mapping Column Mode** is **Map Each Column Manually**.
- **Data Mode**: How to map incoming data to the table columns. **Data Mode** is available on node version 2.6 and earlier.
    - **Auto-Map Input Data to Columns**: Use this when the names of the incoming fields match the column names. This is the default.
    - **Map Each Column Below**: Set the value for each column yourself.
- **Column to Match On**: The column that selects the rows to update. The node writes it into the `WHERE` clause, and keeps it out of the `SET` clause, so an update never changes it. **Column to Match On** is available on node version 2.6 and earlier.
- **Value of Column to Match On**: The value to look for in **Column to Match On**. **Value of Column to Match On** is available on node version 2.6 and earlier, when **Data Mode** is **Map Each Column Below**.
- **Values to Send**: The **Column** and **Value** pairs to write. **Values to Send** is available on node version 2.6 and earlier, when **Data Mode** is **Map Each Column Below**.

#### Update options <a href="#update-options" id="update-options"></a>

- **Connection Timeout**: The number of seconds to wait when connecting to the database. Default is 30. Until you add this option, the node uses the credential's **Connect Timeout**. See [How long the node waits to connect](#how-long-the-node-waits-to-connect).
- **Connections Limit**: The maximum number of connections to the database. Default is 10.
- **Output Query Execution Details**: Whether to output the details of the executed query for each statement, instead of a confirmation of success. Default is off.
- **Query Batching**: The way to send queries to the database:
    - **Single Query**: One query for all incoming items. This is the default.
    - **Independent**: One query for each incoming item.
    - **Transaction**: All queries in one transaction. If one query fails, the node rolls back every change.
- **Replace Empty Strings with NULL**: Whether to replace empty strings in the input with NULL. Default is off.

## Use a table in another MySQL database

{% hint style="info" %}
**Feature availability**

The **Database** parameter of the MySQL node is available from n8n 3.5.0, on node version 2 and higher. No n8n 2.x release includes it.
{% endhint %}

The **Delete**, **Insert**, **Insert or Update**, **Select**, and **Update** operations of the MySQL node have a **Database** parameter. It sets the database that contains the table, on the server that the credential connects to. **Database** is empty by default, and the node then uses the database named in the credential. **Execute SQL** has no **Database** parameter.

To use a table in another database:

1. In **Database**, select **From List** and choose the database, or select **Name** and enter the database name. The list shows the databases that the user in the credential can see.
2. In **Table**, choose the table. **From List** shows the tables of the database you set. If you use **Name**, enter the table name without the database name.
3. Set the columns. The column lists show the columns of that table.

The user in the credential needs permission for the database. Another server needs another credential.

You can set **Database** with an expression, for example `{{ $json.database }}`. The node resolves it for each item.

The node stops with one of these errors when it can't build the table name:

| Error | Cause | Fix |
| --- | --- | --- |
| `The Table value already contains a database name` | **Database** has a value and **Table** has a qualified name like `other_database.table_name`. | Remove the database name from **Table**, or clear **Database**. |
| `The Database value did not resolve to a name` | An expression in **Database** resolves to an empty value. | Make sure the expression returns a non-empty string. |
| `The Table value did not resolve to a name` | **Database** has a value and **Table** resolves to an empty value. | Make sure **Table** returns a non-empty string. |
| `The Database or Table value is not the same for all items` | In the **Insert** operation, **Database** uses an expression, and the database or table differs between items. This happens with **Query Batching** set to **Single Query**, or with **Load Rows With LOAD DATA** on. Both insert all items into one table. | Set **Options** > **Query Batching** to **Independent** or **Transaction** to insert each item into its own table. If **Load Rows With LOAD DATA** is on, turn it off first, because it hides **Query Batching**. |

## Insert rows in bulk with LOAD DATA

{% hint style="info" %}
**Feature availability**

The **Load Rows With LOAD DATA** option of the **MySQL** node is available from n8n 3.6.0, on node version 2.5 and higher. No n8n 2.x release includes it.
{% endhint %}

Turn on **Load Rows With LOAD DATA** in the options of the **Insert** operation to send all input items to MySQL in one `LOAD DATA LOCAL INFILE` statement, instead of `INSERT` statements. This is faster for many rows. Default is off. **Data Mode**, **Replace Empty Strings with NULL**, and **Skip on Conflict** still apply.

The option hides **Query Batching**, **Priority**, and **Output Query Execution Details**. The node ignores their values and loads all items in one statement, into one table.

The MySQL server must have the `local_infile` variable set to `ON`. If it's `OFF`, the node stops with this error:

```text
The MySQL server does not allow LOAD DATA LOCAL (local_infile is OFF)
```

To check the setting, run `SHOW GLOBAL VARIABLES LIKE 'local_infile';` with the **Execute SQL** operation.

To fix it, ask the database administrator to set `local_infile` to `ON`, or turn off **Load Rows With LOAD DATA**. On a managed MySQL service, check your provider's documentation for where to set `local_infile`, for example in the server parameters or database flags.

### What the MySQL node outputs with LOAD DATA

With **Load Rows With LOAD DATA** on, the **MySQL** node outputs one item for all input items, not one item for each row. The item has these fields:

- `affectedRows`: The number of rows that MySQL inserted.
- `warnings`: The warnings from the server. Each warning has a `Level`, a `Code`, and a `Message`. The node asks MySQL to leave out notes, which have the `Note` level.

The nodes after the **MySQL** node run once for this item, not once for each row. To get one output item for each input item, turn off **Load Rows With LOAD DATA** and set **Query Batching** to **Independent** or **Transaction**. With the default **Single Query**, the node also outputs one item for all rows. With **Independent** or **Transaction**, each output item is a `success: true` confirmation for one input item by default, not the row data.

When you set **On Error** to continue and the load fails, the node outputs one item with `message` and `error`. When the error is about the **Database** or **Table** value, for example `The Database or Table value is not the same for all items`, the item has `message`, `item`, and `itemIndex` instead, and the node loads no rows.

### How LOAD DATA handles rejected rows

With `LOAD DATA LOCAL`, MySQL continues after duplicate keys and data-interpretation errors. It skips a row that duplicates a primary key or unique index, and it turns a value that doesn't fit the column into a warning. Other errors still stop the load. With **Load Rows With LOAD DATA** on, the **MySQL** node runs the load in a transaction and checks the result. What happens next depends on **Skip on Conflict**.

With **Skip on Conflict** off, the node rolls back the load when MySQL skips a row or reports a warning or an error. It then stops with this error:

```text
LOAD DATA rejected rows: <inserted> of <sent> inserted, <count> warnings
```

`<inserted>` is the number of rows that MySQL loaded before the rollback, `<sent>` is the number of input items, and `<count>` is the number of server warnings. The error details list up to five of the warnings.

An InnoDB table keeps none of the rows. A table that can't roll back a load, such as a MyISAM table, keeps the rows that loaded before the error. Fix the data, or turn on **Skip on Conflict**.

With **Skip on Conflict** on, the node sends `LOAD DATA ... IGNORE`. MySQL skips the rejected rows, and stores an adjusted value where a value doesn't fit the column, as with `INSERT IGNORE`. The node commits the valid rows and lists the server warnings in `warnings`.

If MySQL stops the load with an error, for example when a column doesn't exist or the connection drops, the node rolls back the load and stops with that error. This happens with any **Skip on Conflict** setting. A MyISAM table keeps the rows that loaded before the error.

MySQL notes don't stop the load, for example when MySQL rounds a value to fit a `DECIMAL` column.

### Other LOAD DATA errors and differences

With **Load Rows With LOAD DATA** on, the **MySQL** node stops with this error when no input item has a column value:

```text
Load Rows With LOAD DATA needs at least one column value
```

In **Auto-Map Input Data to Columns** mode, this means the input items have no fields. In **Map Each Column Manually** mode, add at least one column to **Values to Send**.

Some values go into the table differently than with `INSERT`:

- An object or an array goes in as JSON text.
- In a `BIT` column, the text `1` stores the number 1, where `INSERT` stores the code of the character `1`. A non-integer value, such as `1.5`, gives a warning, so with **Skip on Conflict** off the load stops.

Before every load, the node reads the table's columns with a prepared statement. A server or proxy that doesn't support prepared statements can't use **Load Rows With LOAD DATA**.

## Map columns for Update and Insert or Update

{% hint style="info" %}
**Feature availability**

The **Columns** resource mapper in the **MySQL** node is available from n8n 3.6.0, on node version 2.7 and higher. No n8n 2.x release includes it.
{% endhint %}

The **Update** and **Insert or Update** operations of the **MySQL** node take the values to write and the column to match on from the **Columns** parameter. A new **MySQL** node uses node version 2.7. Workflows with node version 2.6 and earlier keep **Data Mode**, **Column to Match On**, **Value of Column to Match On**, and **Values to Send**, and run as before.

An existing **MySQL** node keeps its node version. To use **Columns** in an existing workflow, add a new **MySQL** node in place of the old one and set it up again. Refer to [Node versions](../../node-versions.md).

To set the columns:

1. In **Columns**, choose a **Mapping Column Mode**:
    - **Map Each Column Manually**: Set the value for each column yourself. This is the default.
    - **Map Automatically**: The node sends the fields of the input item, so the field names must match the column names. If they don't match, use an [**Edit Fields (Set)** node](../../core-nodes/n8n-nodes-base.set.md) before the **MySQL** node to rename the fields.
2. In **Column to match on**, choose one column. If the primary key of the table is one column, n8n selects it for you.
3. In **Map Each Column Manually** mode, enter the values in **Values to Update** (**Update**) or **Values to Send** (**Insert or Update**).

The column to match on follows these rules:

- You can choose only one column.
- **Update** can match on any column. The node writes it into the `WHERE` clause and never changes it.
- **Insert or Update** can only match on a column that has the primary key or a unique index on that column alone. MySQL finds the existing row by the whole index, so a column of a unique index on several columns isn't in the list.
- To match on several columns, use the **Execute SQL** operation. Refer to [Update rows by composite key](common-issues.md#update-rows-by-composite-key).

**Columns** shows every column as a text field. The node sends each value as you enter it, and MySQL converts it to the column type, the same as in node version 2.6. If you never fill in a field, or remove the column from the list, the node leaves that column out of the statement. **Update** then keeps the current value of the column. **Insert or Update** keeps it for an existing row, and a new row gets the column default.

A field that you fill in and then clear keeps an empty string. The node writes the empty string to the column. For a number column, MySQL stores `0` or stops with an error, depending on the SQL mode. To keep the current value of a column, remove the column from the list instead of clearing the field. When you open the node again, n8n can remove a cleared value, so to write an empty string on purpose, enter the expression `{{ "" }}` in the field.

The node checks **Columns** for each input item and stops with one of these errors:

| Error | Cause | Fix |
| --- | --- | --- |
| `Select a column to match on` | **Columns** has no column to match on. | Choose a column in **Column to match on**. |
| `Select only one column to match on` | **Columns** has more than one column to match on. The editor offers one, so this can happen in a workflow that you import or edit as JSON. | Keep one column to match on. To match on several columns, use **Execute SQL**. |
| `The column to match on, "<column>", has no value` | The column to match on has no value for the item. The value is missing, `null`, or text that's empty or has only spaces. `<column>` is the name of your column to match on. The node stops because MySQL turns empty text into `0` for a number column, so the node would change the row where the column is `0`. | In **Map Automatically** mode, add the field to the input item. In **Map Each Column Manually** mode, set a value for the column in **Columns**. |
| `There are no columns to update` | The item has no column other than the column to match on. | Give at least one other column a value. |

When you set **On Error** to continue, the node outputs an item with `message`, `item`, and `itemIndex` for the item that failed, and runs the other items.

## How long the node waits to connect <a href="#how-long-the-node-waits-to-connect" id="how-long-the-node-waits-to-connect"></a>

{% hint style="info" %}
**Feature availability**

The **MySQL** node applies the **Connection Timeout** option and the credential's **Connect Timeout** field from n8n 2.50.0 and n8n 3.4.0, on node version 2 and higher. Before n8n 2.50.0, and in n8n 3.0.x to 3.3.x, these node versions ignore both settings. The MySQL driver then waits 10 seconds.

The node ignores a **Connection Timeout** that you added before you upgraded. Add the option again, in seconds.
{% endhint %}

Two settings control how long the node waits to connect, and the node takes the first one it finds:

1. The **Connection Timeout** option on the node, in seconds.
2. The **Connect Timeout** field of the [MySQL credential](../../credentials/mysql.md), in milliseconds. It defaults to 10000, so this is what applies until you add the option on the node.

Clear both and the MySQL driver waits 10 seconds.

Version 1 of the node has no **Connection Timeout** option. It reads **Connect Timeout** from the credential.

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>


[Browse n8n-nodes-base.mysql integration templates](https://n8n.io/integrations/mysql) or [search all templates](https://n8n.io/workflows/)

## Related resources <a href="#related-resources" id="related-resources"></a>

Refer to [MySQL's Connectors and APIs documentation](https://dev.mysql.com/doc/index-connectors.html) for more information about the service.

Refer to MySQL's [SELECT statement documentation](https://dev.mysql.com/doc/refman/8.4/en/select.html) for more information on writing SQL queries.

## Use query parameters <a href="#use-query-parameters" id="use-query-parameters"></a>

When creating a query to run on a MySQL database, you can use the **Query Parameters** field in the **Options** section to load data into the query. n8n sanitizes data in query parameters, which prevents SQL injection.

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
users, {{ $json.email }} 
```

## Common issues <a href="#common-issues" id="common-issues"></a>

For common errors or issues and suggested resolution steps, refer to [Common issues](common-issues.md).
