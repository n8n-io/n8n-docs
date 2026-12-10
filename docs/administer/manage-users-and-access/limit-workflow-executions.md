---
description: Set workflow execution limits for an instance or a project with the n8n public API, and understand how n8n counts executions and handles refusals.
status: preview
tags:
  - tag: preview
    primary: true
layout:
  description:
    visible: false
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

- **n8n Cloud:** Enterprise
- **Self-hosted:** Enterprise

Workflow execution limits are available from n8n 3.7.0.
{% endhint %}

Instance owners and admins set limits and read usage through the [n8n public API](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/execution-limits). While an instance or project is at its limit, most polling triggers skip new events, and those events don't replay later. Read [What happens when usage reaches a limit](#what-happens-when-usage-reaches-a-limit) before you set a limit on a project that uses polling triggers.

## What counts toward a limit

n8n counts each production workflow execution once when it starts. Periods use UTC boundaries: a day runs from 00:00 UTC to 00:00 UTC, a week starts on Monday at 00:00 UTC, and a month is the UTC calendar month.

| Counts toward a limit (n8n can refuse it) | Doesn't count (n8n never refuses it) |
| --- | --- |
| Executions started by app triggers, polling triggers, and the **Schedule Trigger** | Manual executions started from the editor |
| Webhook, form, and hosted chat trigger executions | Error workflows |
| Retries from the **Executions** list or the public API | Sub-workflows called by another workflow |
| CLI executions (`n8n execute`) | Executions already in progress, such as workflows resuming from a **Wait** node |
| Evaluation executions | |

If another policy blocks a workflow execution before its first node runs, n8n doesn't count that execution toward your limit.

## How instance and project limits combine

You can set one instance limit, one limit for each team project, and one shared limit for all personal projects.

- Each counted execution adds one to its project's usage and one to the instance's usage.
- The personal project limit applies to each personal project on its own. For example, with a limit of 100 executions a day, every personal project can run 100 executions a day, as long as the instance is under its limit.
- n8n checks both limits before each execution. The execution runs only if both the project and the instance are under their limits.
- A project and the instance can use different periods. For example, a project can have a weekly limit while the instance has a monthly limit.
- n8n rejects a project limit that's higher than the instance limit when both use the same period, or when the project uses a daily period.
- Lowering the instance limit later doesn't change existing project limits. The instance limit still applies to every execution.

## Set limits with the API

Instance owners and admins set limits and read usage with the n8n public API. Project admins can't change their own project's limit.

A limit has a period (`day`, `week`, or `month`) and a maximum number of executions. A team project gets its limit in one of two ways:

- **A named policy:** a limit with a name that you assign to several projects. Each project counts its own executions against the policy's maximum. Change the policy once, and every project that uses it gets the new limit.
- **Its own limits:** a period and a maximum that apply to that one project only.

You can also give every new team project a policy when someone creates it, and set one shared limit for all personal projects.

For the endpoints, API key scopes, request examples, and how to read usage, refer to [Execution limits and usage API](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/execution-limits).

## How n8n enforces limits

Workflow execution limits are soft limits. n8n refreshes usage counts about every 5 seconds, not on every execution.

After an instance or project reaches its limit, new executions can still start for up to about 10 seconds. Under high traffic, those extra executions finish and count toward the period total, so usage can go over the configured maximum.

If n8n can't read the limit settings or usage counts, for example during a database outage, it lets executions run. n8n doesn't block production traffic because of its own errors.

## What happens when usage reaches a limit

When an instance or project reaches its limit, n8n refuses new counted executions before they start. Refused executions create no execution record, so they don't appear as failed executions in the **Executions** list and don't add to usage.

What the caller sees depends on how the execution started:

- **Webhooks:** n8n returns `429 Too Many Requests` with a `Retry-After` header in seconds. Streaming webhooks send an error event and close the stream.
- **Forms and hosted chat:** the user sees the refusal message. Hosted chat sends an error event and closes the stream.
- **MCP `execute_workflow`:** the tool call returns the refusal message.
- **Retries:** a retry from the **Executions** list or the public API fails with the refusal message. The public API returns `429` with a `Retry-After` header.
- **CLI (`n8n execute`):** n8n prints the refusal message and exits with a non-zero status.
- **Schedules and event-driven triggers:** n8n skips the execution. It runs the next scheduled tick or trigger event once the limit resets.
- **Polling triggers:** n8n skips the events. Refer to the warning below.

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

When you [move a workflow to another project](organize-work-in-projects/move-workflows-and-credentials.md) during a period:

- Past executions stay counted against the original project. Moving a workflow doesn't transfer past usage.
- The target project's limit applies from the workflow's next execution. For a personal project, that's the shared personal project limit, if you set one.
- [Insights](../observe-and-log/track-usage-with-insights.md) shows execution history under the workflow's current project, while execution limit usage keeps each execution on the project where it ran. Because of this, totals in **Insights** and execution limit usage can differ after a move.

## Monitor refused executions

Because refused executions don't appear in the **Executions** list, use [log streaming](../observe-and-log/stream-logs-to-external-systems.md#policy-events) or server logs to detect and alert on them.

- **Log streaming:** subscribe your destination to `n8n.audit.policy.decision.blocked` (under the **Audit** group in **Instance settings** > **Log streaming** > **Events**). Filter for execution limit refusals with `point: "executionAdmission"` and `violations[].kind: "executionLimit"`. Inspect `violations[].scope` (`"project"` or `"instance"`) and `projectId` to see which limit triggered the refusal. On `executionAdmission` refusals, `executionId` isn't present because n8n refuses the execution before creating a record.
- **Server logs (self-hosted):** n8n logs each refusal at `warn` level in the `policy` log scope. Set [`N8N_LOG_FORMAT`](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/basic-configuration/use-environment-variables/logs) to `json` to include structured fields, or set `N8N_LOG_SCOPES` to `policy` to isolate policy decision logs.

## Limitations

- **No settings page yet:** you configure execution limits and read usage through the [n8n public API](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/execution-limits). A settings page is planned.
- **Soft enforcement:** high-traffic bursts can go over the configured limit for up to about 10 seconds before all processes begin refusing new executions.
- **Daily usage retention (self-hosted):** n8n keeps daily execution limit usage counts for 430 days by default and deletes older rows once a day. You can set this retention window from 31 to 36,500 days with [`N8N_EXECUTION_LIMITS_USAGE_RETENTION_DAYS`](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/basic-configuration/use-environment-variables/executions).

## Related resources

* [Manage users and access](./)
* [Manage users](manage-users/README.md)
* [Organize work in projects](organize-work-in-projects/README.md)
* [Set permissions and roles (RBAC)](set-permissions-and-roles-rbac/README.md)
* [Verify user identity](verify-user-identity/README.md)
* [Control node availability](control-node-availability.md)
* [Follow best practices](follow-best-practices.md)
* [Move workflows and credentials](organize-work-in-projects/move-workflows-and-credentials.md)
* [Track usage with Insights](../observe-and-log/track-usage-with-insights.md)
* [Stream logs to external systems](../observe-and-log/stream-logs-to-external-systems.md)
* [Execution limits and usage API](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/execution-limits)
* [n8n API reference](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/api-reference)
