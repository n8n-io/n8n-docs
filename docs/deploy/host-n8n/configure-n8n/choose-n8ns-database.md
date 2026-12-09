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

Each n8n process (main instance, worker, or webhook processor) opens its own connection pool. Executions running on a worker share that worker's pool, so the number of connections doesn't grow with worker concurrency. `DB_POSTGRESDB_POOL_SIZE` sets the pool size per process. It defaults to `2`.

To estimate the connections n8n needs, multiply the number of n8n processes by the pool size, then add headroom for migrations, monitoring, and admin connections:

```
max_connections = (main instances + workers + webhook processors) × DB_POSTGRESDB_POOL_SIZE + headroom
```

Raising `DB_POSTGRESDB_POOL_SIZE` lets each process run more queries in parallel, at the cost of more connections. If you run many workers and their connections approach PostgreSQL's `max_connections`, put a connection pool, such as PgBouncer, in front of PostgreSQL.

### Use PgBouncer for connection pooling

[PgBouncer](https://www.pgbouncer.org/) in transaction pooling mode lets many n8n connections share fewer PostgreSQL server connections. Point `DB_POSTGRESDB_HOST` and `DB_POSTGRESDB_PORT` at PgBouncer instead of at PostgreSQL.

By default, n8n sends its `search_path` and `statement_timeout` settings with every query, which works with transaction pooling. From n8n 3.5.0, you can set `DB_POSTGRESDB_SESSION_SETTINGS_MODE=per-connection` to send them only once for each new connection, which saves round trips. With transaction pooling, a later query can run on a server connection that never received those settings. Before you turn this on:

1. Set the same values as defaults on the database role n8n uses. If they don't match, n8n logs a warning at startup with the `ALTER ROLE` statements to run.
1. Restart PgBouncer so it opens new server connections with the role defaults.

### Run PostgreSQL at high availability

n8n connects to a single PostgreSQL host and sends all reads and writes to it. To survive the loss of that host, run PostgreSQL with a standby and automatic failover, and point `DB_POSTGRESDB_HOST` at an endpoint that follows the primary after a failover. Managed services provide this, for example Amazon RDS Multi-AZ, Azure Database for PostgreSQL flexible server with zone-redundant high availability, or Cloud SQL for PostgreSQL with high availability. n8n doesn't send queries to read replicas.

During a failover, n8n's database connection recovery reconnects without a restart. Refer to [How database connection recovery works](basic-configuration/use-environment-variables/database.md#how-database-connection-recovery-works).

## SQLite <a href="#sqlite" id="sqlite"></a>

This is the default database that gets used if nothing is defined.

The database file is located at:
`~/.n8n/database.sqlite`

## Related resources

* [Configure n8n](./)
