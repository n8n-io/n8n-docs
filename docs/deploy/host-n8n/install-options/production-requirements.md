---
description: Check the database, operating system, runtime, storage, and software requirements for a production n8n deployment, and complete the pre-deployment checklist.
layout:
  description:
    visible: false
---

# Production requirements

Before you run a production n8n deployment that you manage yourself, confirm that your database, operating system, runtime, storage, and deployment tooling meet n8n's requirements.

{% hint style="info" %}
**Looking for a quickstart?** You don't need this page. [One-line setup](one-line-setup.md) only needs Docker and handles the database and storage for you. [Install using Docker Compose](install-using-docker-compose.md) starts with the built-in SQLite database, with PostgreSQL as an optional step. Use this page when you move to production, run your own PostgreSQL, use queue mode, or deploy to Kubernetes or bare metal.
{% endhint %}

## Database

This section applies when you run n8n in production. [One-line setup](one-line-setup.md) and the [Docker Compose](install-using-docker-compose.md) guide start with n8n's built-in SQLite database, which suits testing and small setups.

n8n needs a database to store workflows, credentials, and execution history.

- **PostgreSQL:** n8n recommends PostgreSQL for production, on a [supported PostgreSQL version](../configure-n8n/choose-n8ns-database.md#supported-postgresql-versions).
- **SQLite:** n8n doesn't support SQLite in queue mode, and doesn't recommend it for multi-user production use.
- **Database user permissions:** the n8n database user must be able to connect to the database, use and create objects in the configured schema, and alter or drop n8n's tables during migrations. The simplest setup is to let the n8n user own the tables it creates. Refer to [Required permissions](../configure-n8n/choose-n8ns-database.md#required-permissions) for an example.

Refer to [Choose n8n's database](../configure-n8n/choose-n8ns-database.md) for the environment variables that configure PostgreSQL, how to [size PostgreSQL connections](../configure-n8n/choose-n8ns-database.md#size-postgresql-connections) for many workers, and how to [run PostgreSQL at high availability](../configure-n8n/choose-n8ns-database.md#run-postgresql-at-high-availability).

## Operating system and runtime

- **Operating system:** n8n recommends a 64-bit Linux host for production.
- **Node.js:** in n8n 2.x, you only need Node.js for [npm installations](install-with-npm.md). Docker and Kubernetes installations include the correct version. Refer to [Install with npm](install-with-npm.md) for the supported Node.js versions. From n8n 3.0, n8n no longer supports npm installations, so you need a Docker-based deployment. Refer to [v3.0 breaking changes](https://app.gitbook.com/s/hhM8Cox90Piiv0u0EgHM/v30-breaking-changes#docker-based-deployment-required-for-self-hosted-n8n).

## Storage

[One-line setup](one-line-setup.md) and the [Docker Compose](install-using-docker-compose.md) guide store n8n's data in a Docker volume, so you don't need to set up storage for them. If you adapt either setup, keep a volume for n8n's data. This section applies to production deployments and to deployments that [enable queue mode](../configure-n8n/scaling/enable-queue-mode.md), where you manage storage yourself.

For those deployments, plan for the following:

- **n8n data directory:** a persistent volume for the n8n data directory, which holds the encryption key and file logs, when enabled. It also holds local binary data in [filesystem mode](../configure-n8n/scaling/handle-binary-data.md#binary-data-storage-mode), the default in regular mode from n8n 2.0.
- **PostgreSQL data:** if you run PostgreSQL yourself, a persistent volume for PostgreSQL data.
- **Binary data in queue mode:** n8n stores binary data in the database by default unless you configure another storage mode. If your license includes the relevant [external storage](../configure-n8n/scaling/use-external-storage.md) option, you can use AWS S3 or Azure Blob Storage. If you use filesystem storage, all main instances, workers, and webhook processors that handle binary data must access the same shared volume at the same configured path. Database mode increases the size of your PostgreSQL database. If your license includes external storage, prefer it for queue mode. Refer to [Handle binary data](../configure-n8n/scaling/handle-binary-data.md) for details.

## Redis

This section applies only if you [enable queue mode](../configure-n8n/scaling/enable-queue-mode.md).

In queue mode, Redis holds the queue state for pending executions between the main n8n instance and its workers. PostgreSQL holds your workflows and execution data. If Redis loses queued jobs, n8n doesn't rebuild them from PostgreSQL. It marks the affected executions as crashed instead. Configure Redis persistence and availability to match how much lost work you can tolerate. Provision a Redis instance that the main instance and every worker can reach. Refer to [Start Redis](../configure-n8n/scaling/enable-queue-mode.md#start-redis) for the connection settings.

### Redis persistence and memory

If you run Redis yourself, turn on both append-only file (AOF) and RDB snapshot persistence, so the queue survives a Redis restart:

```
appendonly yes
appendfsync everysec
save 3600 1 300 100 60 10000
```

Set `maxmemory-policy` to `noeviction`. Under memory pressure, Redis then rejects new writes with an out-of-memory error instead of silently evicting queue keys, such as job locks. Plan Redis memory for the queue and n8n's cache together, since both share the same instance.

Managed Redis services handle persistence differently. Amazon ElastiCache, for example, doesn't offer AOF and relies on replicas instead. Check your provider's options.

### Redis high availability

n8n supports two ways to keep Redis available:

- **A single endpoint with automatic failover:** a primary with one or more replicas behind an endpoint that always points at the current primary, such as an Amazon ElastiCache replication group or a Standard-tier Google Cloud Memorystore instance. Set `QUEUE_BULL_REDIS_HOST` and `QUEUE_BULL_REDIS_PORT` to that endpoint. When a failover leaves n8n connected to a former primary that's now read-only, n8n reconnects. `QUEUE_BULL_REDIS_RECONNECT_ON_FAILOVER` controls this, and it's on by default.
- **Redis Cluster:** set `QUEUE_BULL_REDIS_CLUSTER_NODES` to a comma-separated list of cluster nodes, such as `redis-node-1:6379,redis-node-2:6379,redis-node-3:6379`. n8n then ignores `QUEUE_BULL_REDIS_HOST` and `QUEUE_BULL_REDIS_PORT`. n8n keeps all queue keys in one hash slot, so Redis Cluster gives you failover but doesn't spread the queue across nodes.

n8n doesn't support Redis Sentinel. `QUEUE_BULL_REDIS_CLUSTER_NODES` creates a Redis Cluster client, so pointing it at Sentinel addresses doesn't work.

During a failover, n8n exits a process when Redis stays unreachable for longer than `QUEUE_BULL_REDIS_TIMEOUT_THRESHOLD` (10 seconds by default), and your orchestrator restarts it. To ride out a failover without restarts, raise the threshold. For an example with measured values, refer to [Avoid restarts during a failover](use-a-cloud-provider/deploy-to-aws-with-terraform/scale-and-run-at-high-availability.md#avoid-restarts-during-a-failover).

For managed Redis that requires TLS, set `QUEUE_BULL_REDIS_TLS=true`. Refer to [Queue mode environment variables](../configure-n8n/basic-configuration/use-environment-variables/queue-mode.md) for all Redis settings.

## Network

This section applies to production deployments that you expose to users or to external services.

### Ports

| Port | Component | Purpose |
| --- | --- | --- |
| 5678 | n8n | HTTP API, editor UI, and webhooks. This is the default value of `N8N_PORT`. |
| 5432 | PostgreSQL | Database connections. This is the PostgreSQL default. |
| 6379 | Redis | Queue communication in queue mode. This is the Redis default. Use the port and TLS settings of your Redis service, since managed services often use a different port for TLS. |
| 5679 | n8n task broker | Connections from external task runners. This is the default value of `N8N_RUNNERS_BROKER_PORT`. The broker listens on `127.0.0.1` by default. If runners can’t connect through loopback, set `N8N_RUNNERS_BROKER_LISTEN_ADDRESS` to a bind address they can reach. Keep the port private and restrict access to the runners. |

### Firewall rules

At a minimum, configure your firewall so that:

- The main n8n instance and workers can reach PostgreSQL and, in queue mode, Redis.
- Your load balancer or reverse proxy can reach the main n8n instance on port 5678.
- n8n has outbound internet access to reach the external services your workflows use. This doesn't apply if you run n8n in an air-gapped environment where workflows only call internal services.
- Users can reach the editor UI through your load balancer or reverse proxy, from their networks.
- Services that call your webhooks can reach the webhook URLs, on the internet if those callers are external.
- If you run more than one main instance, your load balancer uses sticky sessions. Refer to [Enable queue mode](../configure-n8n/scaling/enable-queue-mode.md#multi-main-setup).

Don't expose the n8n process directly to the internet. Put a reverse proxy or load balancer in front of it.

### DNS

Create a DNS record that points a hostname, such as `n8n.example.com`, at your load balancer or reverse proxy. You use this hostname in the `N8N_HOST`, `N8N_EDITOR_BASE_URL`, and `N8N_WEBHOOK_URL` environment variables. `N8N_HOST` takes the hostname (`n8n.example.com`). `N8N_EDITOR_BASE_URL` and `N8N_WEBHOOK_URL` take full URLs (`https://n8n.example.com/`). `N8N_WEBHOOK_URL` is available from n8n 2.30.0; on earlier versions, use `WEBHOOK_URL`.

Behind a reverse proxy, also set `N8N_PROXY_HOPS`, which controls whether n8n trusts forwarded headers for the client IP and protocol. Refer to [Configure webhook URLs with reverse proxy](../configure-n8n/basic-configuration/configuration-examples/configure-webhook-urls-with-reverse-proxy.md) for how n8n builds webhook URLs behind a proxy and how to set `N8N_PROXY_HOPS`.

### TLS

Provision a TLS certificate for your hostname. n8n recommends terminating TLS at a reverse proxy or load balancer, which can also renew certificates if you configure it to. Refer to [Set up SSL](../configure-n8n/security/set-up-ssl.md) for how to set up SSL for n8n. On Kubernetes, [cert-manager](https://cert-manager.io/docs/) can issue and renew certificates.

## Software dependencies

Choose the subsection that matches how you deploy n8n.

### Docker

- A supported version of [Docker Engine](https://docs.docker.com/engine/install/) or [Docker Desktop](https://docs.docker.com/desktop/).
- The Docker Compose v2 plugin, for the Compose-based setups.

Refer to [Install using Docker Compose](install-using-docker-compose.md) for installation steps.

### Kubernetes

- A Kubernetes version that the [official n8n Helm chart](https://github.com/n8n-io/n8n-hosting/tree/main/charts/n8n) supports. The chart declares its supported range in `Chart.yaml`.
- [`kubectl`](https://kubernetes.io/docs/tasks/tools/) configured with access to your cluster.
- [Helm](https://helm.sh/docs/intro/install/), for Helm-based deployments.
- A supported Ingress controller, such as the AWS Load Balancer Controller.

### Bare metal

{% hint style="warning" %}
**Feature availability**

Bare metal installations with npm are removed from n8n 3.0. You can still install n8n 2.x with npm. From n8n 3.0, you need a Docker-based deployment. Refer to [v3.0 breaking changes](https://app.gitbook.com/s/hhM8Cox90Piiv0u0EgHM/v30-breaking-changes#docker-based-deployment-required-for-self-hosted-n8n).
{% endhint %}

- A supported Node.js version. Refer to [Install with npm](install-with-npm.md).
- npm, which comes with Node.js.
- A process manager, such as PM2 or `systemd`.
- A reverse proxy, such as NGINX or Caddy, for SSL termination.

## Pre-deployment checklist

Use this checklist for production deployments. Skip items that don't apply to your setup, such as Redis if you don't use queue mode, or external storage if you don't use it.

- [ ] [License key](../configure-n8n/manage-your-license.md) obtained and ready to activate, if you use Business or Enterprise features.
- [ ] [PostgreSQL](#database) provisioned and accessible, on a supported version.
- [ ] [Redis](#redis) provisioned and accessible (queue mode only).
- [ ] [External storage](#storage) bucket or container created, if you use external storage.
- [ ] [DNS record](#dns) pointing to your load balancer.
- [ ] [TLS certificate](#tls) provisioned, or cert-manager configured.
- [ ] [Firewall rules](#firewall-rules) configured.
- [ ] [Persistent volumes](#storage) available.
- [ ] [Encryption key](../configure-n8n/basic-configuration/configuration-examples/set-a-custom-encryption-key.md) generated, stored securely, and set to the same value on every n8n instance. Run `openssl rand -hex 32` to generate one.
- [ ] [Backup strategy](../keep-n8n-running/backup-and-restore.md) decided.
- [ ] [Security checklist for production](../configure-n8n/security/security-checklist.md) completed.

If you need n8n to stay available through infrastructure failures, also check:

- [ ] PostgreSQL runs with a standby and automatic failover. Refer to [Run PostgreSQL at high availability](../configure-n8n/choose-n8ns-database.md#run-postgresql-at-high-availability).
- [ ] PostgreSQL `max_connections` covers every n8n process's pool, or PgBouncer sits in front of PostgreSQL. Refer to [Size PostgreSQL connections](../configure-n8n/choose-n8ns-database.md#size-postgresql-connections).
- [ ] Redis runs with replication and automatic failover, or as a Redis Cluster, with persistence and `noeviction` configured. Refer to [Redis high availability](#redis-high-availability).
- [ ] More than one main instance runs in [multi-main setup](../configure-n8n/scaling/enable-queue-mode.md#multi-main-setup) (Enterprise), behind a load balancer with sticky sessions.
- [ ] Your load balancer or orchestrator checks `/healthz/readiness` on every instance. Refer to [Monitor n8n](../keep-n8n-running/monitor-n8n.md).
- [ ] On Kubernetes, a pod disruption budget and anti-affinity spread main pods across nodes.
- [ ] You've tested a database and Redis failover, and recorded the date of the last test.

## Related resources

* [Install options](./)
* [One-line setup](one-line-setup.md)
* [Install using Docker Compose](install-using-docker-compose.md)
* [Install with npm](install-with-npm.md)
* [Install with Helm](install-with-helm.md)
* [Use a cloud provider](use-a-cloud-provider/README.md)
* [Choose n8n's database](../configure-n8n/choose-n8ns-database.md)
* [Enable queue mode](../configure-n8n/scaling/enable-queue-mode.md)
