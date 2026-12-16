---
title: Endpoints environment variables
description: >-
  Customize the application's API and webhook endpoints with environment
  variables for your self-hosted n8n instance.
contentType: reference
tags:
  - environment variables
hide:
  - toc
  - tags
nodeTitle: Endpoints
originalFilePath: hosting/configuration/environment-variables/endpoints.md
originalUrl: 'https://docs.n8n.io/hosting/configuration/environment-variables/endpoints'
url: >-
  https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/use-environment-variables/endpoints
layout:
  description:
    visible: false
---

# Endpoints environment variables <a href="#endpoints-environment-variables" id="endpoints-environment-variables"></a>

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/ASsLuMLGKMy2O0q7awMF/" %}

This page lists environment variables for customizing endpoints in n8n.

| Variable | Type  | Default  | Description |
| :------- | :---- | :------- | :---------- |
| `N8N_PAYLOAD_SIZE_MAX` | Number | `16` | The maximum payload size in MiB. The default is 16 MiB, but this can be increased by adjusting the variable to a higher value. The n8n instance needs to be restarted to apply the new setting. Note: Increasing the payload size requires more memory and CPU resources and may impact performance. Ensure your infrastructure can handle larger payloads. |
| `N8N_FORMDATA_FILE_SIZE_MAX` | Number | `200` | Max payload size for files in form-data webhook payloads in MiB. |
| `N8N_METRICS` | Boolean | `false` | Whether to enable the `/metrics` endpoint. |
| `N8N_METRICS_PREFIX` | String | `n8n_` | Optional prefix for n8n specific metrics names. |
| `N8N_METRICS_INCLUDE_DEFAULT_METRICS` | Boolean | `true` | Whether to expose default system and node.js metrics. |
| `N8N_METRICS_INCLUDE_CACHE_METRICS` | Boolean | false | Whether to include metrics (true) for cache hits and misses, or not include them (false). |
| `N8N_METRICS_INCLUDE_MESSAGE_EVENT_BUS_METRICS` | Boolean | `false` | Whether to include metrics (true) for events, or not include them (false). |
| `N8N_METRICS_INCLUDE_WORKFLOW_ID_LABEL` | Boolean | `false` | Whether to include a label for the workflow ID on workflow metrics. |
| `N8N_METRICS_INCLUDE_NODE_TYPE_LABEL` | Boolean | `false` | Whether to include a label for the node type on node metrics. |
| `N8N_METRICS_INCLUDE_CREDENTIAL_TYPE_LABEL` | Boolean | `false` | Whether to include a label for the credential type on credential metrics. |
| `N8N_METRICS_INCLUDE_API_ENDPOINTS` | Boolean | `false` | Whether to expose metrics for API endpoints. |
| `N8N_METRICS_INCLUDE_API_PATH_LABEL` | Boolean | `false` | Whether to include a label for the path of API invocations. |
| `N8N_METRICS_INCLUDE_API_METHOD_LABEL` | Boolean | `false` | Whether to include a label for the HTTP method (GET, POST, ...) of API invocations. |
| `N8N_METRICS_INCLUDE_API_STATUS_CODE_LABEL` | Boolean | `false` | Whether to include a label for the HTTP status code (200, 404, ...) of API invocations. |
| `N8N_METRICS_INCLUDE_QUEUE_METRICS` | Boolean | `false` | Whether to include metrics for jobs in scaling mode. |
| `N8N_METRICS_QUEUE_METRICS_INTERVAL` | Integer | `20` | How often (in seconds) to update queue metrics. |
| `N8N_METRICS_INCLUDE_SCHEDULER_METRICS` | Boolean | `false` | Whether to include metrics for the durable scheduler, such as queue depth, scheduling lag, dispatch throughput, retries, and dead-letters. Main instances only. For what each metric means, see [Durable scheduler observability](../../durable-scheduler.md#observability). |
| `N8N_METRICS_SCHEDULER_INTERVAL` | Integer | `20` | How often (in seconds) to refresh the queue-health gauges for the durable scheduler. See [Durable scheduler observability](../../durable-scheduler.md#observability). |
| `N8N_METRICS_INCLUDE_POLL_TRIGGER_METRICS` | Boolean | `false` | Whether to include metrics for trigger nodes that poll, such as poll duration, poll errors, overlapping polls, and cursor commits. Main instances only. For what each metric means, see [Poll trigger metrics](../../durable-scheduler.md#poll-trigger-metrics). |
| `N8N_METRICS_INCLUDE_SYSTEM_TASK_METRICS` | Boolean | `false` | Whether to include metrics for n8n's internal maintenance tasks, such as run duration, last success, skipped occurrences, and timer lag. Main instances only. For what each metric means, see [System task observability](../../system-tasks.md#observability). |
| `N8N_METRICS_INCLUDE_SSRF_METRICS` | Boolean | `false` | Whether to include metrics for SSRF protection checks. |
| `N8N_METRICS_INCLUDE_DNS_CACHE_METRICS` | Boolean | `false` | Whether to include metrics for the DNS cache (currently only used by SSRF protection). |
| `N8N_METRICS_INCLUDE_WORKFLOW_NAME_LABEL` | Boolean | `false` | Whether to include a label for the workflow name on workflow metrics. Available from n8n 1.103.0. |
| `N8N_METRICS_INCLUDE_WORKFLOW_EXECUTION_DURATION` | Boolean | `true` | Whether to include a histogram of workflow execution duration. Available from n8n 2.13.0. |
| `N8N_METRICS_INCLUDE_WORKFLOW_STATISTICS` | Boolean | `false` | Whether to include workflow execution statistics as metrics. Available from n8n 1.122.0. |
| `N8N_METRICS_WORKFLOW_STATISTICS_INTERVAL` | Integer | `300` | How often (in seconds) to update the workflow statistics metrics. |
| `N8N_METRICS_ACTIVE_WORKFLOW_METRIC_INTERVAL` | Integer | `60` | How often (in seconds) to update the active workflow count metric. |
| `N8N_METRICS_INCLUDE_WORKFLOW_INFO` | Boolean | `false` | Whether to include a gauge that maps workflow IDs to their human-readable names. Available from n8n 2.28.0. See [Workflow name lookup](../../../keep-n8n-running/visualize-metrics-with-grafana.md#workflow-name-lookup). |
| `N8N_METRICS_WORKFLOW_INFO_METRIC_INTERVAL` | Integer | `60` | How often (in seconds) to refresh the workflow info metric cache. |
| `N8N_METRICS_INCLUDE_WEBHOOK_METRICS` | Boolean | `false` | Whether to include a duration histogram for webhook requests. Available from n8n 2.28.0. See [Webhook observability](../../../keep-n8n-running/visualize-metrics-with-grafana.md#webhook-observability). |
| `N8N_METRICS_INCLUDE_FORM_METRICS` | Boolean | `false` | Whether to include a duration histogram for form submissions. Available from n8n 2.28.0. See [Form submission observability](../../../keep-n8n-running/visualize-metrics-with-grafana.md#form-submission-observability). |
| `N8N_METRICS_INCLUDE_EXECUTION_DATA_METRICS` | Boolean | `false` | Whether to include metrics for execution data reads and writes. Available from n8n 2.26.0. |
| `N8N_METRICS_INCLUDE_DB_POOL_METRICS` | Boolean | `false` | Whether to include database pool metrics for usage, acquisition, connection state, and recovery. Available from n8n 2.29.0. |
| `N8N_METRICS_INCLUDE_WORKFLOW_PUBLICATION_METRICS` | Boolean | `false` | Whether to include metrics for the workflow publication service. Main instances only. Available from n8n 2.30.0. |
| `N8N_METRICS_WORKFLOW_PUBLICATION_METRIC_INTERVAL` | Integer | `60` | How often (in seconds) to refresh the cached workflow publication outbox gauges. |
| `N8N_METRICS_INCLUDE_ENCRYPTION_METRICS` | Boolean | `false` | Whether to include metrics for decryption and key-lookup latency. Available from n8n 2.40.0. |
| `N8N_METRICS_INCLUDE_MCP_POST_SAVE_METRICS` | Boolean | `false` | Whether to include metrics for failures after the MCP workflow builder saves a workflow. Available from n8n 2.41.0. |
| `N8N_METRICS_INCLUDE_AGENT_METRICS` | Boolean | `false` | Whether to include metrics for agent runs, including n8n Assistant runs. They cover run counts and duration, tool calls, token use, and estimated cost. Available from n8n 2.50.0. |
| `N8N_METRICS_INCLUDE_EXECUTION_LEDGER_METRICS` | Boolean | `false` | Whether to expose [execution ledger metrics](../../../keep-n8n-running/troubleshoot-execution-counts.md#execution-ledger-metrics) on main instances when the execution ledger is on. Backlog and fold metrics are available from n8n 2.50.0. The `n8n_execution_ledger_parked_rows` metric reports parked rows by step and is available from n8n 3.7.0. |
| `N8N_ENDPOINT_REST` | String | `rest` | The path used for REST endpoint. |
| `N8N_ENDPOINT_WEBHOOK` | String | `webhook` | The path used for webhook endpoint. |
| `N8N_ENDPOINT_WEBHOOK_TEST` | String | `webhook-test` | The path used for test-webhook endpoint. |
| `N8N_ENDPOINT_WEBHOOK_WAIT` | String | `webhook-waiting` | The path used for waiting-webhook endpoint. |
| `N8N_ENDPOINT_FORM` | String | `form` | The path used for the form endpoint. |
| `N8N_ENDPOINT_FORM_TEST` | String | `form-test` | The path used for the test-form endpoint. |
| `N8N_ENDPOINT_FORM_WAIT` | String | `form-waiting` | The path used for the waiting-form endpoint. |
| `N8N_ENDPOINT_HEALTH` | String | `healthz` | The path used for health check endpoint. |
| `N8N_ENDPOINT_AGENT_WEBHOOK` | String | `agent-webhook` | The path used for the endpoint of the agent API channel. Available from n8n 2.49.0. See [Manage the API channel](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-and-manage-agents/api/manage-the-api-channel#self-hosted-configuration). |
| `N8N_WEBHOOK_URL` | String | - | Sets the base URL for both test and production webhooks when running n8n behind a reverse proxy. Use this instead of the `N8N_ENDPOINT_*` variables above, which set only the endpoint _path_, not a URL. See [Configure webhook URLs with reverse proxy](../configuration-examples/configure-webhook-urls-with-reverse-proxy.md). |
| `N8N_AGENT_WEBHOOK_URL` | String | - | Sets the base URL for the endpoint of the agent API channel. When unset, n8n uses the editor base URL, then `N8N_WEBHOOK_URL`. Only main instances serve this endpoint, so set it when `N8N_WEBHOOK_URL` points at webhook processes. Available from n8n 2.49.0. |
| `WEBHOOK_URL` (deprecated) | String | - | Deprecated from n8n 2.35.0; alias of `N8N_WEBHOOK_URL`. Still works, but n8n logs a deprecation warning on startup. |
| `N8N_DISABLE_PRODUCTION_MAIN_PROCESS` | Boolean | `false` | Disable production webhooks from main process. This helps ensure no HTTP traffic load to main process when using webhook-specific processes. |

## Related resources

* [Environment variables](./)
