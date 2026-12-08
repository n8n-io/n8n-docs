---
description: Route a project's workflow executions to a dedicated group of workers in queue mode.
layout:
  description:
    visible: false
---

# Use worker pools

Worker pools let you send a project's workflow executions to a dedicated group of workers, instead of the shared default queue.

{% hint style="info" %}
**Feature availability**

Worker pools are available on:

- **Self-hosted:** Enterprise

They aren't available on n8n Cloud. Worker pools are available from n8n 2.39.0.
{% endhint %}

## When to use worker pools

In [queue mode](enable-queue-mode.md), any available worker picks up any execution by default. Worker pools let you reserve workers for specific projects. Use them to:

* Isolate high-priority workloads so other projects can't delay them.
* Give resource-intensive workflows their own workers with more CPU or memory.
* Keep a project's executions on workers in a specific network zone or location, for example to keep them inside a compliance scope.

You assign pools at the project level. Every execution in a project runs on the same pool.

## Before you begin

To use worker pools, you need:

* n8n 2.39.0 or later on every main and worker process.
* n8n running in [queue mode](enable-queue-mode.md), with Redis and at least one worker.
* A license that includes worker pools. Contact your n8n representative if you're not sure.
* Access to set environment variables on every main and worker process.

## How worker pools work

A worker pool is a group of workers that share the same pool name. You set the pool name on each worker with an environment variable. Workers with the same name form one pool, and you add capacity to a pool by starting more workers with that name.

Workers without a pool name stay on the default queue. Projects without an assigned pool keep using the default queue.

When you assign a project to a pool, executions from that project run only on workers in that pool.

{% hint style="warning" %}
**Keep at least one worker online in every pool**

If no worker in a project's pool is online, that project's executions stay queued and never run. They don't fall back to the default queue.
{% endhint %}

## Worker pool environment variables

You set up worker pools with two environment variables:

| Variable | Set on | Type | Default | Description |
| :------- | :----- | :--- | :------ | :---------- |
| `N8N_WORKER_POOLS_ENABLED` | Every main and worker process | Boolean | `false` | Set to `true` to turn on worker pools. |
| `N8N_WORKER_POOL_NAME` | Each worker you want in a pool | String | - | The name of the pool the worker joins. Workers with the same value form one pool. If unset or empty, the worker stays on the default queue. |

Restart each process after you set or change these variables. The following sections show how to use each one.

## Turn on worker pools

Set this environment variable on **every** main and worker process, including workers that stay on the default queue:

```bash
N8N_WORKER_POOLS_ENABLED=true
```

Restart the processes for the change to take effect.

## Add workers to a pool

On each worker you want in a pool, set the pool name:

```bash
N8N_WORKER_POOL_NAME=<pool-name>
```

For example, to add a worker to a pool called `heavy-jobs`:

```bash
N8N_WORKER_POOL_NAME=heavy-jobs
```

Restart each worker after you add or change the variable.

Pool names must:

* Contain only lowercase letters, numbers, and hyphens.
* Be from 1 to 63 characters long.
* Start with a letter or number.

| Pool name | Valid | Reason |
| :-------- | :---- | :----- |
| `heavy-jobs` | Yes | Lowercase letters and a hyphen. |
| `pci-zone-1` | Yes | Lowercase letters, numbers, and hyphens. |
| `Heavy-Jobs` | No | Contains uppercase letters. |
| `heavy_jobs` | No | Contains an underscore. |
| `-heavy-jobs` | No | Starts with a hyphen. |

If `N8N_WORKER_POOL_NAME` is unset or empty, the worker stays on the default queue.

## Assign a project to a pool

A pool appears in project settings only after at least one worker with that pool name is running.

To assign a project to a pool:

1. Open the project in n8n.
2. Go to **Settings** > **Worker Pools**.
3. Select the pool.
4. Save your changes.

Executions from the project now run only on workers in the selected pool.

Instance owners, instance admins, and project admins can assign a project to a pool. Refer to [Understand project roles](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/manage-users-and-access/set-permissions-and-roles-rbac/understand-project-roles) for more on project roles.

### Move a project back to the default queue

To stop using a pool for a project, open **Settings** > **Worker Pools** in the project, clear the selected pool, and save. Executions from the project then run on the default queue.

## Check your worker pool setup

After you assign a project to a pool:

1. Confirm that the workers in the pool are running and connected.
2. Run a test workflow in the project.
3. Check the logs of the workers in the pool to confirm that one of them picked up the execution.
4. Repeat for each pool.

## Example worker pool configuration

This example has one main process, one worker on the default queue, and two workers in a `heavy-jobs` pool.

Main process:

```bash
N8N_WORKER_POOLS_ENABLED=true
```

Default worker:

```bash
# No pool name, so this worker stays on the default queue
N8N_WORKER_POOLS_ENABLED=true
```

Both `heavy-jobs` workers:

```bash
# Both workers use the same name, so they form one pool
N8N_WORKER_POOLS_ENABLED=true
N8N_WORKER_POOL_NAME=heavy-jobs
```

Projects assigned to `heavy-jobs` run on the two `heavy-jobs` workers. All other projects run on the default worker.

## Troubleshoot worker pools

### The pool doesn't appear in project settings

* Check that at least one worker is running with `N8N_WORKER_POOL_NAME` set to the pool name.
* Check that `N8N_WORKER_POOLS_ENABLED=true` is set on every main and worker process.
* Check that the pool name follows the [naming rules](#add-workers-to-a-pool).
* Restart the processes after you change environment variables.

### Executions stay queued and never run

If a project's executions stay queued, no worker in its pool is picking them up.

* Check that at least one worker in the project's pool is online.
* Check that the pool selected in project settings exactly matches the worker's `N8N_WORKER_POOL_NAME` value.
* Check the worker logs for connection or startup errors.

## Related resources

* [Scaling](../scaling.md)
* [Measure performance](measure-performance.md)
* [Enable queue mode](enable-queue-mode.md)
* [Control concurrency](control-concurrency.md)
* [Manage execution data](manage-execution-data.md)
* [Handle binary data](handle-binary-data.md)
* [Use external storage](use-external-storage.md)
* [Fix memory issues](fix-memory-issues.md)
* [Queue mode environment variables](../basic-configuration/use-environment-variables/queue-mode.md)
