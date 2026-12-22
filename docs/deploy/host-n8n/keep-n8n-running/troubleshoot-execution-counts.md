---
description: Diagnose missing execution counts on self-hosted n8n, monitor the execution ledger, and replay parked rows.
layout:
  description:
    visible: false
---

# Troubleshoot execution counts

n8n doesn't update its execution counts when a workflow runs. It records each execution in the execution ledger and adds it to the counts later. These counts drive the usage n8n reports for your license and your [workflow execution limit](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/policies-and-limits/limit-workflow-executions) usage. They also appear in the `n8n_production_executions`, `n8n_production_root_executions`, and `n8n_manual_executions` metrics on your [Prometheus `/metrics` endpoint](monitor-n8n.md#metrics).

If your workflows ran but these counts are lower than expected, n8n either hasn't processed those executions yet or set them aside after an error. Use this page to find which, and to recover set-aside executions without rerunning workflows.

{% hint style="info" %}
**Feature availability**

The `execution-ledger:replay` command and the parked rows metric are available from n8n 3.7.0. This release also enables the `execution-ledger` and `execution-limits` modules by default.
{% endhint %}

The execution ledger records when workflow executions start and end. It isn't a list of workflow runs or a backup of execution data. This page uses these terms:

* **Fold**: the background task that processes ledger records in batches and updates the counts.
* **Step**: one count the fold keeps up to date, such as workflow statistics. Refer to [Fold steps](#fold-steps).
* **Registered step**: a step n8n can run on your instance because its module is enabled.
* **Parked**: a row set aside after a step fails again following a retry, or when a main instance can't read a value written by a newer main during a rolling upgrade. Parked rows wait for you to replay them.

## Fold steps

The execution ledger fold runs each batch of records through one or more *steps*. Each step keeps its own count up to date, and a failure in one step doesn't stop the others. Metrics, logs, and the replay command use the step name:

| Step | What it updates |
| --- | --- |
| `workflow_statistics` | Workflow statistics, which n8n uses for license usage. |
| `execution_limit_usage` | Usage counts for execution limits. This step runs unless you add `execution-limits` to `N8N_DISABLED_MODULES`. |

## Diagnose missing execution counts

Check the [execution ledger metrics](#execution-ledger-metrics) to distinguish a backlog from a counting error:

| What you see | What to do |
| --- | --- |
| The oldest unprocessed row keeps getting older. | Check your main instance logs for errors in the `execution-ledger` scope. The fold isn't keeping up. Replay doesn't process rows in the backlog. |
| The parked rows metric shows a nonzero count for a `step`. | Check the logs for the error from that step and fix it before replaying. When a step fails again after a retry, n8n sets the batch aside (*parks* it) for that step. Other steps can still count those rows. |
| The `step` label shows `_unreadable`. | Finish upgrading all main instances before replaying. During a rolling upgrade, an older main may not recognize values from a newer main. |

If you haven't enabled metrics, check your main instance logs. By default, n8n logs errors in the `execution-ledger` scope and includes the failed step's name in the `step` field.

{% hint style="warning" %}
Setting `N8N_LOG_SCOPES=execution-ledger` hides all log entries outside this scope, including errors from other parts of n8n. Remove the setting after you finish diagnosing.
{% endhint %}

## Replay parked execution ledger rows

Replay updates counts. It doesn't rerun workflows, and you don't need to stop n8n. Run the [Server CLI](../configure-n8n/use-the-command-line.md#running-cli-commands) with the same n8n version, database settings, and enabled modules as your main instances.

1. Fix the cause of the failure, then pass the step name from the metric or log to `--step`. For example, to recover workflow statistics, use the `workflow_statistics` step from the [fold steps](#fold-steps) table:

	```shell
	n8n execution-ledger:replay --step workflow_statistics
	```

	This updates only the named step, so other steps don't count the same records again.

	For `_unreadable` rows, wait until all main instances finish upgrading, then run:

	```shell
	n8n execution-ledger:replay --step _unreadable
	```

	n8n sends rows it can now read to every registered step. Rows it still can't read stay parked.

2. Check the CLI summary for the number of replayed and remaining rows. Replay only processes rows n8n parked for the selected step before the command started. If a batch fails, earlier successful batches stay counted. Fix the error, then run the command again to process the remaining rows.

If the command reports that a step isn't registered, check whether its module is disabled. If the step is no longer available, you can't replay its rows. They stay parked until they expire.

## Parked row retention

n8n prunes expired parked rows once a day. By default, it keeps rows for 430 days, based on when the execution event occurred, not when n8n parked the row. You can change the retention period with [`N8N_EXECUTION_LEDGER_PARKED_RETENTION_DAYS`](../configure-n8n/basic-configuration/use-environment-variables/executions.md).

{% hint style="warning" %}
Replay parked rows before they expire. You can't replay pruned rows, and the affected cumulative counts can stay permanently low. Don't delete parked rows by hand.
{% endhint %}

## Execution ledger metrics

To expose execution ledger metrics on your [Prometheus `/metrics` endpoint](monitor-n8n.md#metrics), set both variables on your main instances:

```shell
N8N_METRICS=true
N8N_METRICS_INCLUDE_EXECUTION_LEDGER_METRICS=true
```

Only main instances expose these metrics. The metric names use the default `n8n_` prefix.

| Metric | Type | What it measures |
| --- | --- | --- |
| `n8n_execution_ledger_backlog_rows` | Gauge | Upper-bound estimate of rows the fold hasn't picked up yet. |
| `n8n_execution_ledger_backlog_oldest_row_age_seconds` | Gauge | Age in seconds of the oldest unprocessed row. Zero when the ledger has no backlog. |
| `n8n_execution_ledger_fold_last_success_timestamp_seconds` | Gauge | Unix timestamp in seconds of the most recent fold that completed, even if it found no rows. A completed fold can still have parked rows. |
| `n8n_execution_ledger_fold_rows_total` | Counter | Rows the fold picked up, including rows it parked. |
| `n8n_execution_ledger_fold_step_failures_total{step}` | Counter | Failed attempts by step, including failed retries. This counts attempts, not rows. |
| `n8n_execution_ledger_parked_rows{step}` | Gauge | Parked rows by step. Includes `_unreadable` and steps that aren't registered. |

Only the main instance that runs the fold updates its timestamp and counters. If you run multiple main instances, use `max()` across them for the last successful fold timestamp and `sum()` for each `_total` counter.

To find steps with parked rows in a single n8n deployment, use this PromQL query. Use `max`, not `sum`, because all main instances read the same counts:

```promql
max by (step) (n8n_execution_ledger_parked_rows) > 0
```

The parked row gauge can lag changes by up to 60 seconds. Once a step has no parked rows, its series disappears rather than reporting zero. During a database outage, the gauge can report `NaN` after the cached count expires. Don't treat an unknown count as zero.

## Related resources

* [Keep n8n running](./)
* [Set up logging](set-up-logging.md)
* [Monitor n8n](monitor-n8n.md)
* [Visualize metrics with Grafana](visualize-metrics-with-grafana.md)
* [Back up and restore](backup-and-restore.md)
* [Update n8n](update-n8n.md)
* [Trace executions with OpenTelemetry](trace-executions-with-opentelemetry/README.md)
