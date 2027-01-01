---
description: Get metrics for a health check
contentType: howto
nodeTitle: Monitor n8n
originalFilePath: hosting/logging-monitoring/monitoring.md
originalUrl: 'https://docs.n8n.io/hosting/logging-monitoring/monitoring'
url: 'https://docs.n8n.io/deploy/host-n8n/keep-n8n-running/monitor-n8n'
layout:
  description:
    visible: false
---

# Monitoring <a href="#monitoring" id="monitoring"></a>

There are three API endpoints you can call to check the status of your instance: `/healthz`, `healthz/readiness`, and `/metrics`.


## healthz and healthz/readiness <a href="#healthz-and-healthzreadiness" id="healthz-and-healthzreadiness"></a>

The `/healthz` endpoint returns a standard HTTP status code. 200 indicates the instance is reachable. It doesn't indicate DB status. It's available for both self-hosted and Cloud users.

Access the endpoint:

```
<your-instance-url>/healthz
```

The `/healthz/readiness` endpoint is similar to the `/healthz` endpoint, but it returns an HTTP status code of 200 only when the instance is ready to accept traffic. Otherwise, it returns 503. What "ready" covers depends on the instance type:

| Instance type | Returns 200 when |
| --- | --- |
| Main instance or webhook processor | The latest database health check ping succeeded, migrations have run, and the instance has finished starting up. |
| Worker | The latest database health check ping succeeded, migrations have run, n8n has a Redis connection, and the worker has finished starting up. |

The database health check ping waits up to `DB_PING_TIMEOUT_MS` for a free connection from the pool. If every pooled connection stays busy for longer than that, the ping fails and `/healthz/readiness` returns 503 until the next successful ping, even when the database is healthy. Refer to [Size PostgreSQL connections](../configure-n8n/choose-n8ns-database.md#size-postgresql-connections).

Neither main instances nor webhook processors check Redis in `/healthz/readiness`. During a Redis outage, their readiness endpoint keeps returning 200, so a load balancer health check doesn't show the outage. In queue mode, monitor Redis directly. If a worker loses its Redis connection, its readiness endpoint returns 503 while it retries. Every n8n process retries its Redis connection. If the total retry time exceeds `QUEUE_BULL_REDIS_TIMEOUT_THRESHOLD` (10 seconds by default), the process exits and its endpoints stop responding.

For a main instance or webhook processor, access the endpoint at:

```
<your-instance-url>/healthz/readiness
```

For a worker, set `QUEUE_HEALTH_CHECK_ACTIVE=true`, then access the endpoint at the address below. The worker listens on `QUEUE_HEALTH_CHECK_PORT` (`5678` by default). Use the port your container runtime or process manager exposes, which can differ.

```
http://<worker-host>:<exposed-health-check-port>/healthz/readiness
```

Configure load balancer health checks and Kubernetes readiness probes for main instances and webhook processors to use `/healthz/readiness`. For workers, use a Kubernetes readiness probe with the `/healthz/readiness` path on the worker's health check port to report pod readiness. Workers pull jobs from Redis, so the probe doesn't control which worker gets a job.

A worker's `/healthz` endpoint returns `{ "status": "ok" }` without checking anything else. It only shows that the worker's HTTP server is up.

{% hint style="info" %}
**Customizing health check endpoints**

You can customize the health check endpoint path using the [`N8N_ENDPOINT_HEALTH`](../configure-n8n/basic-configuration/use-environment-variables/endpoints.md) environment variable.
{% endhint %}

## metrics <a href="#metrics" id="metrics"></a>

The `/metrics` endpoint provides more detailed information about the current status of the instance.

Access the endpoint:

```
<your-instance-url>/metrics
```

{% hint style="info" %}
**Feature availability**

The `/metrics` endpoint is available on:

- **Self-hosted:** All editions

It isn't available on n8n Cloud.
{% endhint %}


## How do I enable metrics and health checks? <a href="#enable-metrics-and-health-checks-for-self-hosted-n8n" id="enable-metrics-and-health-checks-for-self-hosted-n8n"></a>

The `/metrics` endpoint is disabled by default. The health endpoint is always enabled on the main n8n server. For worker servers in [queue mode](../configure-n8n/scaling/enable-queue-mode.md), the health endpoint is disabled by default.

To enable them, configure your n8n instance:

```shell
# metrics <a href="#metrics" id="metrics"></a>
N8N_METRICS=true
# healthz <a href="#healthz" id="healthz"></a>
QUEUE_HEALTH_CHECK_ACTIVE=true
```

Refer to [Configuration methods](../configure-n8n/basic-configuration.md) for more information on how to configure your instance using environment variables.

To diagnose missing execution counts, [enable and check execution ledger metrics](troubleshoot-execution-counts.md#execution-ledger-metrics).

## Related resources

* [Keep n8n running](./)
* [Set up logging](set-up-logging.md)
* [Troubleshoot execution counts](troubleshoot-execution-counts.md)
* [Visualize metrics with Grafana](visualize-metrics-with-grafana.md)
* [Back up and restore](backup-and-restore.md)
* [Update n8n](update-n8n.md)
* [Trace executions with OpenTelemetry](trace-executions-with-opentelemetry/README.md)
