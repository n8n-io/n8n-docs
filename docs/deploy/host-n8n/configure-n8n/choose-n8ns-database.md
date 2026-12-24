---
contentType: reference
nodeTitle: Choose n8n's database
originalFilePath: hosting/configuration/supported-databases-settings.md
originalUrl: 'https://docs.n8n.io/hosting/configuration/supported-databases-settings'
url: 'https://docs.n8n.io/deploy/host-n8n/configure-n8n/choose-n8ns-database'
layout:
  description:
    visible: false
---

# Supported databases <a href="#supported-databases" id="supported-databases"></a>

By default, n8n uses SQLite to save credentials, past executions, and workflows. n8n also supports PostgresDB. Refer to [Supported PostgreSQL versions](#supported-postgresql-versions) for n8n's PostgreSQL version policy.

## Database type by n8n installation <a href="#database-type-by-n8n-installation" id="database-type-by-n8n-installation"></a>

The database type used varies depending on your n8n installation:

### Self-hosted n8n <a href="#self-hosted-n8n" id="self-hosted-n8n"></a>
By default, self-hosted installations use **SQLite**. You can optionally configure PostgreSQL by setting the appropriate environment variables (see [PostgresDB configuration](#postgresdb)).

### n8n Cloud <a href="#n8n-cloud" id="n8n-cloud"></a>

n8n Cloud installations use different databases depending on your plan tier:

- **SQLite**: Starter, Pro, and legacy Enterprise plans
- **PostgreSQL**: Enterprise Scaling plans only

## Shared settings <a href="#shared-settings" id="shared-settings"></a>

The following environment variables get used by all databases:

 - `DB_TABLE_PREFIX` (default: -) - Prefix for table names

## PostgresDB <a href="#postgresdb" id="postgresdb"></a>

### Supported PostgreSQL versions <a href="#supported-postgresql-versions" id="supported-postgresql-versions"></a>

n8n supports:

- The latest two actively maintained PostgreSQL major versions (**17** and **18**, as of July 2026).
- One additional major version for compatibility (**16**).

{% hint style="warning" %}
PostgreSQL 16 support ends when PostgreSQL 19.1 comes out, expected in February 2027. After that, n8n supports PostgreSQL 18 and 19, with 17 for compatibility. Upgrade to PostgreSQL 17 or newer before then.
{% endhint %}

Run the latest minor release within your major version.

Amazon Aurora PostgreSQL is **experimental**. n8n's hosting templates offer it for high-availability setups, where Aurora recovers faster when the primary database goes down. n8n doesn't test or certify Aurora, and n8n's PostgreSQL version support doesn't extend to it. Use upstream PostgreSQL unless you specifically need what Aurora offers.

n8n doesn't support other PostgreSQL-compatible derivatives, such as AlloyDB, CockroachDB, or YugabyteDB.

n8n's supported version range shifts once a year, when a new PostgreSQL major version gets its first minor release. In most years, this happens in November. Check this page for the current supported versions, rather than relying on a specific version number you've seen elsewhere.

To use PostgresDB as the database, you can provide the following environment variables:

 - `DB_TYPE=postgresdb`
 - `DB_POSTGRESDB_DATABASE` (default: 'n8n')
 - `DB_POSTGRESDB_HOST` (default: 'localhost')
 - `DB_POSTGRESDB_PORT` (default: 5432)
 - `DB_POSTGRESDB_USER` (default: 'postgres')
 - `DB_POSTGRESDB_PASSWORD` (default: empty)
 - `DB_POSTGRESDB_SCHEMA` (default: 'public')
 - `DB_POSTGRESDB_SSL_CA` (default: undefined): Path to the server's CA certificate used to validate the connection (opportunistic encryption isn't supported)
 - `DB_POSTGRESDB_SSL_CERT` (default: undefined): Path to the client's TLS certificate
 - `DB_POSTGRESDB_SSL_KEY` (default: undefined): Path to the client's private key corresponding to the certificate
 - `DB_POSTGRESDB_SSL_REJECT_UNAUTHORIZED` (default: true): If TLS connections that fail validation should be rejected

```bash
export DB_TYPE=postgresdb
export DB_POSTGRESDB_DATABASE=n8n
export DB_POSTGRESDB_HOST=postgresdb
export DB_POSTGRESDB_PORT=5432
export DB_POSTGRESDB_USER=n8n
export DB_POSTGRESDB_PASSWORD=n8n
export DB_POSTGRESDB_SCHEMA=n8n

# optional: <a href="#optional" id="optional"></a>
export DB_POSTGRESDB_SSL_CA_FILE=$(pwd)/ca.crt
export DB_POSTGRESDB_SSL_REJECT_UNAUTHORIZED=false

n8n start
```

### Required permissions <a href="#required-permissions" id="required-permissions"></a>

n8n needs to create and modify the schemas of the tables it uses.

Recommended permissions:

```sql
CREATE DATABASE n8n-db;
CREATE USER n8n-user WITH PASSWORD 'random-password';
GRANT ALL PRIVILEGES ON DATABASE n8n-db TO n8n-user;
```

### TLS <a href="#tls" id="tls"></a>

You can choose between these configurations:

- Not declaring (default): Connect with `SSL=off`
- Declaring only the CA and unauthorized flag: Connect with `SSL=on` and verify the server's signature
- Declaring `_{CERT,KEY}` and the above: Use the certificate and key for client TLS authentication

### Size PostgreSQL connections

Each n8n process opens its own connection pool. [`DB_POSTGRESDB_POOL_SIZE`](basic-configuration/use-environment-variables/database.md) sets the pool size per process. It defaults to `2`. Raising it lets each process run more queries in parallel, at the cost of more connections. If every connection in the pool stays busy for longer than `DB_PING_TIMEOUT_MS`, n8n's database health check fails and [`/healthz/readiness`](../keep-n8n-running/monitor-n8n.md#healthz-and-healthzreadiness) returns 503 until a check succeeds.

In regular mode, n8n runs as one process. In [queue mode](scaling/enable-queue-mode.md), every main instance, worker, and webhook processor opens its own pool. The total number of connections can be up to the number of processes multiplied by the pool size. Count the maximum number of processes, including during a rolling update, when old and new processes run at the same time, and when autoscaling adds processes. Executions running on a worker share that worker's pool, so worker concurrency doesn't add connections. Make sure PostgreSQL's `max_connections` covers this total, plus your own monitoring and admin connections.

### Use n8n with PgBouncer

If you run [PgBouncer](https://www.pgbouncer.org/) in front of PostgreSQL, point `DB_POSTGRESDB_HOST` and `DB_POSTGRESDB_PORT` at PgBouncer instead of at PostgreSQL.

Before n8n 2.29.0, n8n sends `statement_timeout` as a startup parameter, which PgBouncer rejects unless you list it in PgBouncer's `ignore_startup_parameters`. On n8n 2.7.0 to 2.8.x, also add `options`. From n8n 2.29.0, n8n sets `statement_timeout` with `SET`, so you don't need these entries.

By default, n8n sets `search_path` and, unless `DB_POSTGRESDB_STATEMENT_TIMEOUT` is `0`, `statement_timeout` when it takes a connection from the pool. From n8n 3.5.0, you can set `DB_POSTGRESDB_SESSION_SETTINGS_MODE=per-connection` to apply these settings only when n8n opens a new pooled connection, which saves round trips. With PgBouncer in transaction pooling mode, `SET` statements don't persist to the server connection that runs the next query. Refer to [PgBouncer features](https://www.pgbouncer.org/features.html). PgBouncer can't track `statement_timeout`, and tracks `search_path` only from PgBouncer 1.26.0 with PostgreSQL 18. If the settings don't apply, queries fail with `relation does not exist` or run without a timeout. Session pooling mode doesn't have this problem, so you only need the following steps in transaction pooling mode:

1. Set the same values as defaults on the PostgreSQL role n8n uses. Connect as the n8n database user and run the following, replacing `<database-name>` with the real database name, `<schema>` with your `DB_POSTGRESDB_SCHEMA` value, and `300000` with your `DB_POSTGRESDB_STATEMENT_TIMEOUT` value:

    ```sql
    ALTER ROLE CURRENT_USER IN DATABASE "<database-name>" SET search_path = "<schema>", public;
    ALTER ROLE CURRENT_USER IN DATABASE "<database-name>" SET statement_timeout = 300000;
    ```

    For the default `public` schema, use `SET search_path = public` in the first statement. Behind PgBouncer, the database name n8n connects to can be an alias, so use the name of the database on the PostgreSQL server. When `per-connection` is on, n8n also checks the role defaults at startup, and logs a warning with these statements if they don't match.
1. Restart PgBouncer, or run `RECONNECT` in the PgBouncer admin console, so it opens new server connections with the role defaults.

### PostgreSQL failover

n8n connects to the single PostgreSQL host in `DB_POSTGRESDB_HOST` and sends all reads and writes to it. n8n doesn't send queries to read replicas. If you run PostgreSQL with automatic failover, set `DB_POSTGRESDB_HOST` to an endpoint that follows the primary after a failover.

Expect query errors during a failover. While PostgreSQL is unreachable, new queries can fail immediately or hit `DB_POSTGRESDB_CONNECTION_TIMEOUT`. Once the new primary is reachable, n8n can reconnect without a restart. If n8n needs to rebuild its connection pool, `DB_CONNECTION_ACQUISITION_TIMEOUT_MS` controls how long new queries wait for that rebuild. Refer to [How database connection recovery works](basic-configuration/use-environment-variables/database.md#how-database-connection-recovery-works).

If the old primary can stay reachable as a read-only standby, configure your failover setup to close n8n's connections to it. n8n checks its connection with `SELECT 1`, which doesn't detect that the server is read-only. Until n8n replaces those connections, writes fail with `cannot execute ... in a read-only transaction`. n8n replaces a busy pooled connection only after `DB_POSTGRESDB_MAX_CONNECTION_LIFETIME_MS` (one hour by default), and an idle one after `DB_POSTGRESDB_IDLE_CONNECTION_TIMEOUT` (30 seconds by default). On a busy instance, writes can keep failing for up to an hour. Lower `DB_POSTGRESDB_MAX_CONNECTION_LIFETIME_MS` to shorten that window.

## SQLite <a href="#sqlite" id="sqlite"></a>

This is the default database that gets used if nothing is defined.

The database file is located at:
`~/.n8n/database.sqlite`

## Related resources

* [Configure n8n](./)
