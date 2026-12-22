---
status: preview
description: >-
  Set the instance workflow execution limit in Instance settings, set project
  limits with the n8n public API, and understand how n8n counts executions and
  handles refusals.
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
tags:
  - tag: preview
    primary: true
---

# Limit workflow executions

Workflow execution limits cap how many production workflow executions an instance or a project can run in a day, week, or month.

{% hint style="info" %}
**Preview status**

Workflow execution limits are in Preview and may change in future releases. Avoid relying on them in production. See [Understand feature availability](../understand-feature-availability.md#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

{% hint style="info" %}
**Feature availability**

Workflow execution limits are available on:

* **n8n Cloud:** Enterprise
* **Self-hosted:** Enterprise

Workflow execution limits are available from n8n 3.7.0 through the public API. The **Instance policy** page in **Instance settings** is available from n8n 3.8.0.
{% endhint %}

Instance owners and admins set the instance limit in [**Instance settings**](limit-workflow-executions.md#set-the-instance-limit-in-instance-settings). They set project limits and read usage through the [n8n public API](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/execution-limits). While an instance or project is at its limit, most polling triggers skip new events, and those events don't replay later. Read [What happens when usage reaches a limit](limit-workflow-executions.md#what-happens-when-usage-reaches-a-limit) before you set a limit on a project that uses polling triggers.

## What counts toward a limit

n8n counts each production workflow execution once when it starts. Workflow execution limits are separate from your plan's [execution quota](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/understand-workflows/understand-executions#how-executions-count-towards-quotas). For example, each turn with an agent counts toward your plan's quota but not toward workflow execution limits.

Periods use UTC boundaries: a day starts at 00:00 UTC, a week starts on Monday at 00:00 UTC, and a month is the UTC calendar month.

| Counts toward a limit (n8n can refuse it)                                              | Doesn't count (n8n never refuses it)                                            |
| -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| Executions started by app triggers, polling triggers, and the **Schedule Trigger**     | Manual executions started from the editor                                       |
| Webhook, form, and hosted chat trigger executions                                      | Error workflows                                                                 |
| Retries from the **Executions** list or the public API                                 | Sub-workflows called by another workflow                                        |
| CLI executions (`n8n execute`)                                                         | Executions already in progress, such as workflows resuming from a **Wait** node |
| Evaluation executions                                                                  | Agent messages and agent executions                                             |
| MCP `execute_workflow` in `production` mode with a trigger other than **Chat Trigger** | MCP `execute_workflow` in `manual` mode or with **Chat Trigger**                |

If another policy blocks a workflow execution before its first node runs, n8n doesn't count that execution toward your limit.

## How instance and project limits combine

Each counted execution counts once toward its project and once toward the instance. The execution runs only if both are under their limits.

You can set these limits:

* One limit for the instance.
* One limit for each team project.
* One limit for personal projects. Each personal project gets this limit separately.

A project can use a different period from the instance. For example, a project can have a weekly limit and the instance a monthly limit. If both use the same period, or if the project uses a daily period, the project limit can't be higher than the instance limit.

## Set the instance limit in Instance settings

{% hint style="info" %}
**Feature availability**

The **Instance policy** page is available from n8n 3.8.0. In earlier versions, use the [public API](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/execution-limits#set-the-instance-limit) to set the instance limit.
{% endhint %}

Instance owners and admins set the instance limit in **Instance settings** > **Policies** > **Workflow limits** > **Instance policy**.

Select a **Period** (**Daily**, **Weekly**, or **Monthly**) and enter a **Hard limit**, then select **Save limits**.

To remove the instance limit, select **Remove instance limits**. n8n removes the maximum and keeps the period. Project limits don't change.

To do the same with the API, refer to [Set the instance limit](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/execution-limits#set-the-instance-limit).

## Set limits with the API

Instance owners and admins set project limits, set the instance limit, and read usage with the n8n public API. Project admins can't change their own project's limit.

A limit has a period (`day`, `week`, or `month`) and a maximum number of executions. A team project gets its limit in one of two ways:

* **A named policy:** a limit with a name that you assign to several projects. Each project counts its own executions against the policy's maximum. Change the policy once, and every project that uses it gets the new limit.
* **Its own limits:** a period and a maximum that apply to that one project only.

You can also give every new team project a policy when someone creates it, and set one shared limit for all personal projects.

For the endpoints, API key scopes, request examples, and how to read usage, refer to [Execution limits and usage API](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/execution-limits).

## What happens when usage reaches a limit

When an instance or project reaches its limit, n8n refuses new counted executions before they start. Refused executions create no execution record, so they don't appear as failed executions in the **Executions** list and don't add to usage.

{% hint style="warning" %}
**Soft limits**

Usage counts can be up to about 10 seconds old. After a project or the instance reaches its limit, new executions can still start for about 10 seconds, so usage can go over the maximum. If n8n can't read the limits or the usage, for example during a database outage, it lets executions run.
{% endhint %}

What the caller sees depends on how the execution started:

* **Webhooks:** n8n returns `429 Too Many Requests` with a `Retry-After` header in seconds. Streaming webhooks send an error event and close the stream.
* **Forms and hosted chat:** the user sees the refusal message. Hosted chat sends an error event and closes the stream.
* **MCP `execute_workflow`:** the tool call returns the refusal message.
* **Retries:** a retry from the **Executions** list or the public API fails with the refusal message. The public API returns `429` with a `Retry-After` header.
* **CLI (`n8n execute`):** n8n prints the refusal message and exits with a non-zero status.
* **Schedules and event-driven triggers:** n8n skips the execution. It runs the next scheduled tick or trigger event once the limit resets.
* **Polling triggers:** n8n skips the events. Refer to the warning below.

The refusal message names the limit that the project or instance hit and when it resets, in UTC. For example, a webhook call to a project that reached its weekly limit gets this response:

```http
HTTP/1.1 429 Too Many Requests
Retry-After: 52310
```

The response body's `message` field reads:

```
The execution limit of this project is reached (500 of 500). It resets at 2026-12-14T00:00:00.000Z.
```

If the project and the instance both hit their limits, the message starts with `Blocked by policy:` and lists both, separated by a semicolon.

{% hint style="warning" %}
**Polling triggers skip events while a limit is active**

When an instance or project reaches its execution limit, most polling triggers move past incoming items and drop them instead of building a backlog. Those skipped events don't replay after the limit resets. Only polling triggers that fetch in bounded batches, such as **Gmail Trigger** (node version 1.4 and later), keep their place and process pending items after reset.
{% endhint %}

## What happens when you move a workflow to another project

When you [move a workflow to another project](../manage-users-and-access/organize-work-in-projects/move-workflows-and-credentials.md) during a period:

* Past executions stay counted against the original project. Moving a workflow doesn't transfer past usage.
* The target project's limit applies from the workflow's next execution. For a personal project, that's the shared personal project limit, if you set one.
* [Insights](../observe-and-log/track-usage-with-insights.md) shows execution history under the workflow's current project, while execution limit usage keeps each execution on the project where it ran. Because of this, totals in **Insights** and execution limit usage can differ after a move.

## Monitor refused executions

Because refused executions don't appear in the **Executions** list, use [log streaming](../observe-and-log/stream-logs-to-external-systems.md#policy-events) or server logs to detect and alert on them.

* **Log streaming:** subscribe your destination to `n8n.audit.policy.decision.blocked` (under the **Audit** group in **Instance settings** > **Log streaming** > **Events**). Filter for execution limit refusals with `point: "executionAdmission"` and `violations[].kind: "executionLimit"`. Inspect `violations[].scope` (`"project"` or `"instance"`) and `projectId` to see which limit triggered the refusal. On `executionAdmission` refusals, `executionId` isn't present because n8n refuses the execution before creating a record.
* **Server logs (self-hosted):** n8n logs each refusal at `warn` level in the `policy` log scope. Set [`N8N_LOG_FORMAT`](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/basic-configuration/use-environment-variables/logs) to `json` to include structured fields, or set `N8N_LOG_SCOPES` to `policy` to isolate policy decision logs.

## Limitations

* **Only the instance limit in Instance settings:** you set project limits, manage named policies, and read usage through the [n8n public API](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/execution-limits).
* **Daily usage retention (self-hosted):** n8n keeps daily execution limit usage counts for 430 days by default and deletes older rows once a day. You can set this retention window from 31 to 36,500 days with [`N8N_EXECUTION_LIMITS_USAGE_RETENTION_DAYS`](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/basic-configuration/use-environment-variables/executions).

## Related resources

* [Set policies and limits](./)
* [Node and credential policies](control-node-availability/)
* [Manage users and access](../manage-users-and-access/)
* [Organize work in projects](../manage-users-and-access/organize-work-in-projects/)
* [Move workflows and credentials](../manage-users-and-access/organize-work-in-projects/move-workflows-and-credentials.md)
* [Track usage with Insights](../observe-and-log/track-usage-with-insights.md)
* [Stream logs to external systems](../observe-and-log/stream-logs-to-external-systems.md)
* [Execution limits and usage API](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/execution-limits)
* [n8n API reference](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/api-reference)
