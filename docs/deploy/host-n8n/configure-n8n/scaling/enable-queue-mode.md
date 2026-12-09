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

You can run n8n in different modes depending on your needs. The queue mode provides the best scalability.

{% hint style="info" %}
**Binary data storage**

In queue mode, n8n stores binary data in the database by default unless you configure another storage mode. If your license includes the relevant [external storage](use-external-storage.md) option, you can use AWS S3 or Azure Blob Storage. If you use filesystem storage, all main instances, workers, and webhook processors that handle binary data must access the same shared volume at the same configured path. Refer to [Handle binary data](handle-binary-data.md) for details.
{% endhint %}

## How it works <a href="#how-it-works" id="how-it-works"></a>

When running in queue mode, you have multiple n8n instances set up, with one main instance receiving workflow information (such as triggers) and the worker instances performing the executions. 

Each worker is its own Node.js instance, running in `main` mode, but able to handle multiple simultaneous workflow executions due to their high IOPS (input-output operations per second). 

By using worker instances and running in queue mode, you can scale n8n up (by adding workers) and down (by removing workers) as needed to handle the workload.

This is the process flow:

1. The main n8n instance handles timers and webhook calls, generating (but not running) a workflow execution. 
1. It passes the execution ID to a message broker, [Redis](#start-redis), which maintains the queue of pending executions and allows the next available worker to pick them up.
1. A worker in the pool picks up message from Redis.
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

Running n8n with execution mode set to `queue` with an SQLite database isn't recommended. 
{% endhint %}

Set the environment variable `EXECUTIONS_MODE` to `queue` on the main instance and any workers using the following command.

```bash
export EXECUTIONS_MODE=queue
```

Alternatively, you can set `executions.mode` to `queue` in the [configuration file](../basic-configuration/use-environment-variables/README.md).

### Start Redis <a href="#start-redis" id="start-redis"></a>

{% hint style="info" %}
**Running Redis on a separate machine**

You can run Redis on a separate machine, just make sure that it's accessible by the n8n instance.
{% endhint %}

To run Redis in a Docker container, follow the instructions below:

Run the following command to start a Redis instance:

```
docker run --name some-redis -p 6379:6379  -d redis
```

By default, Redis runs on `localhost` on port `6379` with no password. Based on your Redis configuration, set the following configurations for the main n8n process. These will allow n8n to interact with Redis.

| Using configuration file | Using environment variables | Description |
| ------ | ------ | ----- |
| `queue.bull.redis.host:localhost` | `QUEUE_BULL_REDIS_HOST=localhost` | By default, Redis runs on `localhost`. |
| `queue.bull.redis.port:6379` | `QUEUE_BULL_REDIS_PORT=6379` | The default port is `6379`. If Redis is running on a different port, configure the value. |

You can also set the following optional configurations:

| Using configuration file | Using environment variables | Description |
| ------ | ------ | ----- |
| `queue.bull.redis.username:USERNAME` | `QUEUE_BULL_REDIS_USERNAME` | By default, Redis doesn't require a username. If you're using a specific user, configure it variable. |
| `queue.bull.redis.password:PASSWORD` | `QUEUE_BULL_REDIS_PASSWORD` | By default, Redis doesn't require a password. If you're using a password, configure it variable. |
| `queue.bull.redis.db:0` | `QUEUE_BULL_REDIS_DB` | The default value is `0`. If you change this value, update the configuration. |
| `queue.bull.redis.timeoutThreshold:10000ms` | `QUEUE_BULL_REDIS_TIMEOUT_THRESHOLD` | Tells n8n how long it should wait if Redis is unavailable before exiting. The default value is `10000` (ms). |
| `queue.bull.gracefulShutdownTimeout:30` | `N8N_GRACEFUL_SHUTDOWN_TIMEOUT` | A graceful shutdown timeout for workers to finish executing jobs before terminating the process. The default value is `30` seconds. |


Now you can start your n8n instance and it will connect to your Redis instance.

### Start workers <a href="#start-workers" id="start-workers"></a>

You will need to start worker processes to allow n8n to execute workflows. If you want to host workers on a separate machine, install n8n on the machine and make sure that it's connected to your Redis instance and the n8n database.

Start worker processes by running the following command from the root directory:

```
./packages/cli/bin/n8n worker
```

If you're using Docker, use the following command:

```
docker run --name n8n-queue -p 5679:5678 n8nio/n8n worker
```

You can set up multiple worker processes. Make sure that all the worker processes have access to Redis and the n8n database.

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

## Running n8n with queues <a href="#running-n8n-with-queues" id="running-n8n-with-queues"></a>

When running n8n with queues, all the production workflow executions get processed by worker processes. For webhooks, this means the HTTP request is received by the main/webhook process, but the actual workflow execution is passed to a worker, which can add some overhead and latency.

Redis acts as the message broker, and the database persists data, so access to both is required. Running a distributed system with this setup over SQLite isn't supported.

{% hint style="info" %}
**Migrate data**

If you want to migrate data from one database to another, you can use the Export and Import commands. Refer to the [CLI commands for n8n](../use-the-command-line.md#export-workflows-and-credentials) documentation to learn how to use these commands.
{% endhint %}

## Webhook processors <a href="#webhook-processors" id="webhook-processors"></a>

{% hint style="info" %}
**Keep in mind**

Webhook processes rely on Redis and need the `EXECUTIONS_MODE` environment variable set too. Follow the [configure the workers](#configuring-workers) section above to setup webhook processor nodes.
{% endhint %}

Webhook processors are another layer of scaling in n8n. Configuring the webhook processor is optional, and allows you to scale the incoming webhook requests.

This method allows n8n to process a huge number of parallel requests. All you have to do is add more webhook processes and workers accordingly. The webhook process will listen to requests on the same port (default: `5678`). Run these processes in containers or separate machines, and have a load balancing system to route requests accordingly.

n8n doesn't recommend adding the main process to the load balancer pool. If you add the main process to the pool, it will receive requests and possibly a heavy load. This will result in degraded performance for editing, viewing, and interacting with the n8n UI.

You can start the webhook processor by executing the following command from the root directory:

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

When using multiple webhook processes you will need a load balancer to route requests. If you are using the same domain name for your n8n instance and the webhooks, you can set up your load balancer to route requests as follows:

- Redirect webhook triggers to the webhook servers pool. Paths to consider:
  - `/webhook/*`: Webhook trigger node endpoints
  - `/webhook-waiting/*`: Human-in-the-loop webhook endpoints used by nodes that perform "send and wait" operations (for example, the Slack node).
- All other paths (the n8n internal API, the static files for the editor, etc.) should get routed to the main process

**Note:** The default URL for manual workflow executions is `/webhook-test/*`. Make sure that these URLs route to your main process.

You can change this path in the configuration file `endpoints.webhook` or using the `N8N_ENDPOINT_WEBHOOK` environment variable. If you change these, update your load balancer accordingly.

### Disable webhook processing in the main process (optional) <a href="#disable-webhook-processing-in-the-main-process-optional" id="disable-webhook-processing-in-the-main-process-optional"></a>

You have webhook processors to execute the workflows. You can disable the webhook processing in the main process. This will make sure to execute all webhook executions in the webhook processors. In the configuration file set `endpoints.disableProductionWebhooksOnMainProcess` to `true` so that n8n doesn't process webhook requests on the main process.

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

You can define the number of jobs a worker can run in parallel by using the `concurrency` flag. It defaults to `10`. To change it:

```bash
n8n worker --concurrency=5
```

## Concurrency and scaling recommendations <a href="#concurrency-and-scaling-recommendations" id="concurrency-and-scaling-recommendations"></a>

n8n recommends setting concurrency to 5 or higher for your worker instances. Setting low concurrency values with a large numbers of workers can exhaust your database's connection pool, leading to processing delays and failures.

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

If two or more n8n deployments share one Redis, set a different [`N8N_REDIS_KEY_PREFIX`](../basic-configuration/use-environment-variables/queue-mode.md) value for each deployment. Use the same value on every `main` and `worker` process of a deployment. This keeps leader election and messages between instances inside one deployment. Before n8n 2.3.0, the prefix doesn't apply to pub/sub channels, so use a separate Redis for each deployment.

If needed, you can adjust the leader key options:

| Using configuration file | Using environment variables | Description |
| ------ | ------ | ----- |
| `multiMainSetup.ttl:10` | `N8N_MULTI_MAIN_SETUP_KEY_TTL=10` | Time to live (in seconds) for leader key in multi-main setup. |
| `multiMainSetup.interval:3` | `N8N_MULTI_MAIN_SETUP_CHECK_INTERVAL=3` | Interval (in seconds) for leader check in multi-main setup. |

### Configure sticky sessions for multi-main

Your load balancer needs session persistence (sticky sessions), so that each browser session stays connected to the same `main` instance. Configure it to send traffic only to instances whose `/healthz/readiness` endpoint returns `200`. Refer to [Monitor n8n](../../keep-n8n-running/monitor-n8n.md) for what the readiness check covers.

This NGINX example uses `ip_hash` for sticky sessions and passes the WebSocket upgrade headers that the editor needs:

```nginx
upstream n8n_main {
	ip_hash;
	server n8n-main-1:5678;
	server n8n-main-2:5678;
}

server {
	listen 443 ssl;
	server_name <your-n8n-domain>;

	ssl_certificate <path-to-fullchain.pem>;
	ssl_certificate_key <path-to-privkey.pem>;

	location / {
		proxy_pass http://n8n_main;
		proxy_http_version 1.1;
		proxy_set_header Upgrade $http_upgrade;
		proxy_set_header Connection "upgrade";
		proxy_set_header Host $host;
		proxy_set_header X-Real-IP $remote_addr;
		proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
		proxy_set_header X-Forwarded-Proto $scheme;
	}
}
```

`ip_hash` groups clients by IP address. If many users reach NGINX through one IP address, for example through another proxy or a corporate NAT, they all land on one `main` instance. In that case, use cookie-based stickiness instead, such as an application load balancer's stickiness setting. If you also run [webhook processors](#webhook-processors), route the webhook paths to them as described in [Configure load balancer](#configure-load-balancer).

### Run multi-main on Kubernetes

On Kubernetes, keep at least one `main` pod running during node drains and cluster upgrades, and spread `main` pods across nodes, so one node failure doesn't take down every `main` instance. The [n8n Helm chart](../../install-options/install-with-helm.md) does this when you set `multiMain.enabled: true`: it creates a pod disruption budget for `main` pods with `minAvailable: 1`, and applies preferred pod anti-affinity across nodes. Use `multiMain.topologySpreadConstraints` to spread `main` pods across zones, and the chart's [`node-placement.yaml`](https://github.com/n8n-io/n8n-hosting/blob/main/charts/n8n/examples/node-placement.yaml) example to keep `main` pods and workers on separate node pools.

For a reference multi-main deployment on AWS, including worker autoscaling and Redis high availability, see [Scale and run at high availability on AWS](../../install-options/use-a-cloud-provider/deploy-to-aws-with-terraform/scale-and-run-at-high-availability.md).



## Related resources

* [Scaling](../scaling.md)
* [Measure performance](measure-performance.md)
* [Control concurrency](control-concurrency.md)
* [Manage execution data](manage-execution-data.md)
* [Handle binary data](handle-binary-data.md)
* [Use external storage](use-external-storage.md)
* [Fix memory issues](fix-memory-issues.md)
