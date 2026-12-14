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
| Main instance or webhook processor | n8n has a database connection, migrations have run, and the instance has finished starting up. |
| Worker | n8n has a database connection, migrations have run, n8n has a Redis connection, and the worker has finished starting up. |

Neither main instances nor webhook processors check Redis in `/healthz/readiness`. In queue mode, monitor Redis directly. If a worker loses its Redis connection, its readiness endpoint returns 503 while it retries. If retries exceed `QUEUE_BULL_REDIS_TIMEOUT_THRESHOLD` (10 seconds by default), the process exits and the endpoint stops responding.

For a main instance or webhook processor, access the endpoint at:

```
<your-instance-url>/healthz/readiness
```

For a worker, set `QUEUE_HEALTH_CHECK_ACTIVE=true`, then access the endpoint at the address below. Replace `5678` if you changed `QUEUE_HEALTH_CHECK_PORT`.

```
http://<worker-host>:5678/healthz/readiness
```

Configure load balancer health checks and Kubernetes readiness probes for main instances and webhook processors to use `/healthz/readiness`. For workers, use a Kubernetes readiness probe on the worker's health check port to report pod readiness. Workers pull jobs from Redis, so the probe doesn't control which worker gets a job.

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

## Related resources

* [Keep n8n running](./)
* [Set up logging](set-up-logging.md)
* [Visualize metrics with Grafana](visualize-metrics-with-grafana.md)
* [Back up and restore](backup-and-restore.md)
* [Update n8n](update-n8n.md)
* [Trace executions with OpenTelemetry](trace-executions-with-opentelemetry/README.md)
