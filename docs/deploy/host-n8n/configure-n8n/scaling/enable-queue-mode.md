---
contentType: howto
nodeTitle: Enable queue mode
originalFilePath: hosting/scaling/queue-mode.md
originalUrl: 'https://docs.n8n.io/hosting/scaling/queue-mode'
url: 'https://docs.n8n.io/deploy/host-n8n/configure-n8n/scaling/enable-queue-mode'
layout:
  description:
    visible: false
---

# Queue mode <a href="#queue-mode" id="queue-mode"></a>

Queue mode lets you run n8n at scale: a main instance receives triggers and webhooks, Redis queues the executions, and you scale by adding or removing workers.

{% hint style="info" %}
**Binary data storage**

In queue mode, n8n stores binary data in the database by default unless you configure another storage mode. If your license includes the relevant [external storage](use-external-storage.md) option, you can use AWS S3 or Azure Blob Storage. If you use filesystem storage, all main instances, workers, and webhook processors that handle binary data must access the same shared volume at the same configured path. Refer to [Handle binary data](handle-binary-data.md) for details.
{% endhint %}

## How it works <a href="#how-it-works" id="how-it-works"></a>

In queue mode, you run a main instance and one or more worker instances. The main instance receives workflow information, such as triggers, and the workers run the executions.

Each worker is its own Node.js process and runs up to its [configured concurrency](#configure-worker-concurrency) of queued execution jobs at the same time.

To match your workload, add workers to scale up, or remove workers to scale down.

This is the process flow:

1. The main n8n instance handles timers and webhook calls, generating (but not running) a workflow execution. 
1. It passes the execution ID to a message broker, [Redis](#start-redis), which maintains the queue of pending executions and allows the next available worker to pick them up.
1. A worker in the pool picks up the message from Redis.
1. The worker uses the execution ID to get workflow information from the database.
1. After completing the workflow execution, the worker:
	- Writes the results to the database.
	- Posts to Redis, saying that the execution has finished.
1. Redis notifies the main instance.


![Diagram showing the flow of data between the main n8n instance, Redis, the n8n workers, and the n8n database](../../../.gitbook/assets/queue-mode-flow.png)

## Configuring workers <a href="#configuring-workers" id="configuring-workers"></a>

Workers are n8n instances that do the actual work. They receive information from the main n8n process about the workflows that have to get executed, execute the workflows, and update the status after each execution is complete.

{% hint style="info" %}
**Per-process event log files**

If your workers share a writable filesystem, give each worker process a unique event log path. Refer to [Per-process event log files](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/observe-and-log/stream-logs-to-external-systems#per-process-event-log-files) for details.
{% endhint %}

### Set encryption key <a href="#set-encryption-key" id="set-encryption-key"></a>

n8n automatically generates an encryption key upon first startup. You can also provide your own custom key using [environment variable](../basic-configuration/use-environment-variables/README.md) if desired.

The encryption key of the main n8n instance must be shared with all worker and webhooks processor nodes to ensure these worker nodes are able to access credentials stored in the database.

Set the encryption key for each worker node in a [configuration file](../basic-configuration.md) or by setting the corresponding environment variable:

```bash
export N8N_ENCRYPTION_KEY=<main_instance_encryption_key>
```

### Set executions mode <a href="#set-executions-mode" id="set-executions-mode"></a>

{% hint style="info" %}
**Database considerations**
Refer to [Supported PostgreSQL versions](../choose-n8ns-database.md#supported-postgresql-versions) for n8n's supported PostgreSQL versions.

n8n doesn't officially support SQLite in queue mode. Use PostgreSQL.
{% endhint %}

Set the environment variable `EXECUTIONS_MODE` to `queue` on the main instance and any workers using the following command.

```bash
export EXECUTIONS_MODE=queue
```

Alternatively, you can set `executions.mode` to `queue` in the [configuration file](../basic-configuration/use-environment-variables/README.md).

### Start Redis <a href="#start-redis" id="start-redis"></a>

{% hint style="info" %}
**Running Redis on a separate machine**

You can run Redis on a separate machine, as long as every n8n instance can reach it.
{% endhint %}

To run Redis in a Docker container, run:

```
docker network create <network-name>
docker run --name some-redis --network <network-name> -p 6379:6379 -d redis
```

By default, n8n tries to connect to Redis at `localhost:6379` with no password. Inside an n8n container, `localhost` refers to that container, not the Redis container. Put the n8n and Redis containers on the same user-defined Docker network, for example with `--network <network-name>`, and set `QUEUE_BULL_REDIS_HOST` to the Redis container name, such as `some-redis`.

Set the following to match your Redis configuration, so n8n can connect to Redis:

| Using configuration file | Using environment variables | Description |
| ------ | ------ | ----- |
| `queue.bull.redis.host:localhost` | `QUEUE_BULL_REDIS_HOST=localhost` | By default, n8n connects to Redis on `localhost`. |
| `queue.bull.redis.port:6379` | `QUEUE_BULL_REDIS_PORT=6379` | The default port is `6379`. If Redis is running on a different port, configure the value. |

You can also set the following optional configurations:

| Using configuration file | Using environment variables | Description |
| ------ | ------ | ----- |
| `queue.bull.redis.username:USERNAME` | `QUEUE_BULL_REDIS_USERNAME` | By default, Redis doesn't require a username. If you use a specific user, set this variable. |
| `queue.bull.redis.password:PASSWORD` | `QUEUE_BULL_REDIS_PASSWORD` | By default, Redis doesn't require a password. If you use a password, set this variable. |
| `queue.bull.redis.db:0` | `QUEUE_BULL_REDIS_DB` | The default value is `0`. If you change this value, update the configuration. |
| `queue.bull.redis.timeoutThreshold:10000ms` | `QUEUE_BULL_REDIS_TIMEOUT_THRESHOLD` | Tells n8n how long it should wait if Redis is unavailable before exiting. The default value is `10000` (ms). |
| `queue.bull.gracefulShutdownTimeout:30` | `N8N_GRACEFUL_SHUTDOWN_TIMEOUT` | A graceful shutdown timeout for workers to finish executing jobs before terminating the process. The default value is `30` seconds. |


When you start n8n, it connects to your Redis instance.

#### Redis Cluster, Sentinel, and failover

- **Redis Cluster:** set `QUEUE_BULL_REDIS_CLUSTER_NODES` to a comma-separated list of `host:port` entries with no spaces, such as `redis-node-1:6379,redis-node-2:6379,redis-node-3:6379`. n8n then creates a Redis Cluster client. It ignores `QUEUE_BULL_REDIS_HOST` and `QUEUE_BULL_REDIS_PORT`. n8n keeps all queue keys in one hash slot, so adding shards doesn't spread the queue across nodes.
- **Redis Sentinel:** n8n doesn't support Redis Sentinel. Because `QUEUE_BULL_REDIS_CLUSTER_NODES` creates a Redis Cluster client, pointing it at Sentinel addresses doesn't work.
- **Failover:** if a failover leaves n8n connected to a former primary that's now read-only, n8n reconnects when it gets a `READONLY` error. `QUEUE_BULL_REDIS_RECONNECT_ON_FAILOVER` controls this, and it's on by default.
- **Redis outages:** when the n8n process exits after `QUEUE_BULL_REDIS_TIMEOUT_THRESHOLD`, your process manager or orchestrator needs to restart it. For AWS failover configuration guidance, refer to [Avoid restarts during a failover](../../install-options/use-a-cloud-provider/deploy-to-aws-with-terraform/scale-and-run-at-high-availability.md#avoid-restarts-during-a-failover).

Refer to [Queue mode environment variables](../basic-configuration/use-environment-variables/queue-mode.md) for more Redis settings, including TLS.

### Start workers <a href="#start-workers" id="start-workers"></a>

Start worker processes so n8n can run workflow executions. To host workers on a separate machine, install n8n on that machine.

Start worker processes by running the following command from the root directory:

```
./packages/cli/bin/n8n worker
```

If you're using Docker, use the following command:

```
docker run --name n8n-queue -p 5679:5678 n8nio/n8n worker
```

You can run one or more worker processes. Every worker process needs access to Redis and the n8n database.

#### Worker server <a href="#worker-server" id="worker-server"></a>

Each worker process runs a server that exposes optional endpoints:

- `/healthz`: returns whether the worker is up, if you enable the `QUEUE_HEALTH_CHECK_ACTIVE` environment variable
- `/healthz/readiness`: returns whether worker's DB and Redis connections are ready, if you enable the `QUEUE_HEALTH_CHECK_ACTIVE` environment variable
- [credentials overwrite endpoint](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/manage-credentials/credential-overwrites)
- [`/metrics`](../basic-configuration/configuration-examples/enable-prometheus-metrics.md)

{% hint style="info" %}
**Customizing health check endpoints**

You can customize the health check endpoint path using the [`N8N_ENDPOINT_HEALTH`](../basic-configuration/use-environment-variables/endpoints.md) environment variable.
{% endhint %}

#### View running workers <a href="#view-running-workers" id="view-running-workers"></a>

{% hint style="info" %}
**Feature availability**

Viewing running workers is available on:

- **Self-hosted:** Enterprise

On n8n Cloud Enterprise, [contact n8n](https://n8n-community.typeform.com/to/y9X2YuGa) to enable it.
{% endhint %}

You can view running workers and their performance metrics in n8n by selecting **Instance settings** > **Workers**.

On n8n Cloud, refer to [See the workers of a queue-mode instance](../../../use-n8n-cloud/understand-concurrency.md#see-the-workers-of-a-queue-mode-instance).

## Running n8n with queues <a href="#running-n8n-with-queues" id="running-n8n-with-queues"></a>

In queue mode, worker processes run all production workflow executions. For webhooks, the main or webhook process receives the HTTP request, then passes the execution to a worker, which can add some overhead and latency.

{% hint style="info" %}
**Migrate data**

If you want to migrate data from one database to another, you can use the Export and Import commands. Refer to the [CLI commands for n8n](../use-the-command-line.md#export-workflows-and-credentials) documentation to learn how to use these commands.
{% endhint %}

## Webhook processors <a href="#webhook-processors" id="webhook-processors"></a>

{% hint style="info" %}
**Keep in mind**

Webhook processes rely on Redis and need the `EXECUTIONS_MODE` environment variable set too. Follow the [configure the workers](#configuring-workers) section to set up webhook processor nodes.
{% endhint %}

Webhook processors are an optional layer of scaling that lets n8n handle many incoming webhook requests in parallel. To handle more requests, add more webhook processes and workers. Each webhook process listens on the same port as n8n (default: `5678`). Run them in containers or on separate machines, behind a load balancer. Refer to [Configure load balancer](#configure-load-balancer).

n8n doesn't recommend adding the main process to the load balancer's webhook pool. Under heavy webhook load, the main process slows down, and so does the editor UI.

To start a webhook processor, run the following command from the root directory:

```
./packages/cli/bin/n8n webhook
```

If you're using Docker, use the following command:

```
docker run --name n8n-queue -p 5679:5678 -e "EXECUTIONS_MODE=queue" n8nio/n8n webhook
```

### Configure webhook URL <a href="#configure-webhook-url" id="configure-webhook-url"></a>

To configure your webhook URL, execute the following command on the machine running the main n8n instance:

```bash
export N8N_WEBHOOK_URL=https://your-webhook-url.com
```

`N8N_WEBHOOK_URL` is available from n8n 2.30.0; on earlier versions, use `WEBHOOK_URL`.

You can also set this value in the configuration file.

### Configure load balancer <a href="#configure-load-balancer" id="configure-load-balancer"></a>

If you run more than one webhook process, use a load balancer to route requests. If you use the same domain name for your n8n instance and the webhooks, set up your load balancer to route requests as follows:

- Redirect webhook triggers to the webhook servers pool. Paths to consider:
  - `/webhook/*`: Webhook trigger node endpoints
  - `/webhook-waiting/*`: Human-in-the-loop webhook endpoints used by nodes that perform "send and wait" operations (for example, the Slack node).
- Route all other paths, such as the n8n internal API and the static files for the editor, to the main process.

**Note:** The default URL for manual workflow executions is `/webhook-test/*`. Route these URLs to your main process.

You can change this path in the configuration file `endpoints.webhook` or using the `N8N_ENDPOINT_WEBHOOK` environment variable. If you change these, update your load balancer accordingly.

### Disable webhook processing in the main process (optional) <a href="#disable-webhook-processing-in-the-main-process-optional" id="disable-webhook-processing-in-the-main-process-optional"></a>

If you run webhook processors, you can turn off webhook processing in the main process, so the webhook processors handle all production webhook requests. In the configuration file set `endpoints.disableProductionWebhooksOnMainProcess` to `true` so that n8n doesn't process webhook requests on the main process.

Alternatively, you can use the following command:

```bash
export N8N_DISABLE_PRODUCTION_MAIN_PROCESS=true
```

When disabling the webhook process in the main process, run the main process and don't add it to the load balancer's webhook pool.

## Large webhook responses

In queue mode, a worker runs the execution, but the client that sent the webhook request stays connected to the main or webhook instance. A response from a **Respond to Webhook** node travels from the worker back to that instance inside a queue message, so Redis holds the whole response while the message is in flight.

`N8N_WEBHOOK_RESPONSE_RELAY_SIZE_MAX` sets how large that message can be, in MiB. It defaults to `64`. Redis holds several copies of a response in flight, so budget about 1.5 times this value in Redis memory for each response in flight. Without offloading, a response above the limit fails the node.

The same limit applies to a tool result an MCP Trigger workflow returns from a worker. You can't offload a tool result, so an oversized one reaches the MCP client as a tool error naming the limit.

### Offload a large response body to storage

{% hint style="info" %}
**Available from n8n 2.34.0**
{% endhint %}

Set `N8N_WEBHOOK_RESPONSE_RELAY_OFFLOAD_ENABLED=true` on your workers to store a response body above the limit in [binary data storage](../basic-configuration/use-environment-variables/binary-data.md) instead of failing the node. The queue message then carries a reference, the main instance streams the body from storage to the client, and n8n deletes the stored body once it delivers the response.

Offloading needs storage that every instance can read. In queue mode, `N8N_DEFAULT_BINARY_DATA_MODE` defaults to `database`, which works. For large responses, set it to `s3` or `azure`:

```bash
export N8N_WEBHOOK_RESPONSE_RELAY_SIZE_MAX=64
export N8N_WEBHOOK_RESPONSE_RELAY_OFFLOAD_ENABLED=true
export N8N_DEFAULT_BINARY_DATA_MODE=s3
```

n8n recommends `s3` or `azure` for large responses. Both stream the body, so the main instance holds one chunk at a time. Refer to [External storage](use-external-storage.md) for how to configure them. In `database` mode, the main instance loads the whole body into memory before sending it, and the response passes through your primary database. In `filesystem` mode, every instance needs to mount the same disk, which n8n doesn't recommend. The `default` mode keeps binary data in memory, so there's nothing for the main instance to read, and a response above the limit still fails the node.

n8n only offloads the response body. It measures the rest of the response, its headers and status code, against the same limit, so a response whose headers alone exceed the limit fails either way.

### Turn on offloading during an upgrade

Only main and webhook instances running n8n 2.34.0 or later fully handle an offloaded body. An older instance can still stream the body to the client, but it sends status code `200` instead of the response's own status code. It also doesn't delete the stored body. Upgrade every main and webhook instance first, then set `N8N_WEBHOOK_RESPONSE_RELAY_OFFLOAD_ENABLED` on your workers. A worker with the variable unset sends every response inline and fails one above the limit.

### Troubleshoot large webhook responses

| Error | Cause | Fix |
| :---- | :---- | :-- |
| `The response is too large to be sent back from the worker`, naming `N8N_WEBHOOK_RESPONSE_RELAY_OFFLOAD_ENABLED` | Offloading is off on the worker. | Set the variable on your workers, or raise `N8N_WEBHOOK_RESPONSE_RELAY_SIZE_MAX`. |
| `The response is too large for the binary-data store to hold` | `database` mode refused the body for its own size limit. | Raise `N8N_BINARY_DATA_DATABASE_MAX_FILE_SIZE`, up to the 1 GB a database column holds, or switch to `filesystem`, `s3`, or `azure`, which apply no limit of their own. |
| `The stored webhook response body could not be read` | The main instance can't read the storage the worker wrote to. | Point every instance at the same storage. In `filesystem` mode, every instance needs to mount the same disk, which n8n doesn't recommend. |

## Configure worker concurrency <a href="#configure-worker-concurrency" id="configure-worker-concurrency"></a>

The `concurrency` flag sets how many jobs a worker runs in parallel. It defaults to `10`. To change it:

```bash
n8n worker --concurrency=5
```

### Concurrency and scaling recommendations <a href="#concurrency-and-scaling-recommendations" id="concurrency-and-scaling-recommendations"></a>

n8n recommends setting concurrency to 5 or higher. Each worker opens its own database connection pool, so many workers with low concurrency can exhaust your database's connections, leading to processing delays and failures. Refer to [Size PostgreSQL connections](../choose-n8ns-database.md#size-postgresql-connections).

## Multi-main setup <a href="#multi-main-setup" id="multi-main-setup"></a>

{% hint style="info" %}
**Feature availability**

Multi-main setup is available on:

- **Self-hosted:** Enterprise

It isn't available on n8n Cloud.
{% endhint %}

In queue mode you can run more than one `main` process for high availability.

In a single-mode setup, the `main` process does two sets of tasks: 

- **regular tasks**, such as running the API, serving the UI, and listening for webhooks, and 
- **at-most-once tasks**, such as running non-HTTP triggers (timers, pollers, and persistent connections like RabbitMQ and IMAP), and pruning executions and binary data.

In a multi-main setup, there are two kinds of `main` processes:

- **followers**, which run **regular tasks**, and
- the **leader**, which runs **both regular and at-most-once tasks**.

### Leader designation <a href="#leader-designation" id="leader-designation"></a>

In a multi-main setup, all main instances handle the leadership process transparently to users. In case the current leader becomes unavailable, for example because it crashed or its event loop became too busy, other followers can take over. If the previous leader becomes responsive again, it becomes a follower.

### Configuring multi-main setup <a href="#configuring-multi-main-setup" id="configuring-multi-main-setup"></a>

To deploy n8n in multi-main setup, ensure: 

- All `main` processes are running in queue mode and are connected to Postgres and Redis.
- All `main` and `worker` processes are running the same version of n8n.
- All `main` processes have set the environment variable `N8N_MULTI_MAIN_SETUP_ENABLED` to `true`.
- All `main` processes are running behind a load balancer with session persistence (sticky sessions) enabled.
- The load balancer uses [`/healthz/readiness`](../../keep-n8n-running/monitor-n8n.md#healthz-and-healthzreadiness) to check each `main` process, treats HTTP `200` as a passing check, and routes traffic to processes it considers healthy.

If two or more n8n deployments share one Redis, set a different [`N8N_REDIS_KEY_PREFIX`](../basic-configuration/use-environment-variables/queue-mode.md) value for each deployment. Use the same value on every `main` and `worker` process of a deployment. This keeps leader election and messages between instances inside one deployment. Before n8n 2.3.0, the prefix doesn't apply to pub/sub channels, so use a separate Redis for each deployment.

If needed, you can adjust the leader key options:

| Using configuration file | Using environment variables | Description |
| ------ | ------ | ----- |
| `multiMainSetup.ttl:10` | `N8N_MULTI_MAIN_SETUP_KEY_TTL=10` | Time to live (in seconds) for leader key in multi-main setup. |
| `multiMainSetup.interval:3` | `N8N_MULTI_MAIN_SETUP_CHECK_INTERVAL=3` | Interval (in seconds) for leader check in multi-main setup. |

For a reference multi-main deployment on AWS, including worker autoscaling and Redis high availability, see [Scale and run at high availability on AWS](../../install-options/use-a-cloud-provider/deploy-to-aws-with-terraform/scale-and-run-at-high-availability.md).

## Related resources

* [Scaling](../scaling.md)
* [Measure performance](measure-performance.md)
* [Control concurrency](control-concurrency.md)
* [Manage execution data](manage-execution-data.md)
* [Handle binary data](handle-binary-data.md)
* [Use external storage](use-external-storage.md)
* [Fix memory issues](fix-memory-issues.md)
