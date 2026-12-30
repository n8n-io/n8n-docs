---
status: preview
description: >-
  Set instance, project, and personal project execution limits, manage named
  policies, and read limit status with the n8n public API.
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

# Execution limits and usage

Use the n8n public API to set production workflow execution limits and read their status for your instance, each team project, and each personal project.

{% hint style="info" %}
**Preview status**

The execution limits endpoints are in Preview and may change in future releases without a major version change. Avoid relying on them in production. Refer to [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

{% hint style="info" %}
**Feature availability**

Workflow execution limits are available on:

* **n8n Cloud:** Enterprise
* **Self-hosted:** Enterprise

Workflow execution limits are available from n8n 3.7.0.
{% endhint %}

To learn which executions count and what happens when you reach a limit, refer to [Limit workflow executions](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/policies-and-limits/limit-workflow-executions).

## How instance limits, project limits, and policies fit together

n8n checks two limits before each counted workflow execution: the instance limit and the limit of the execution's project. The execution runs only if both are under their maximum. Counts can be about 10 seconds behind, so a few executions can still start just after a limit is reached.

| Limit                    | What it covers                                            | How you set it                                                                  |
| ------------------------ | --------------------------------------------------------- | ------------------------------------------------------------------------------- |
| Instance limit           | Every counted execution on the instance, in all projects  | `PUT /api/v1/execution-limits/instance`                                         |
| Named policy             | Each team project that has the policy, counted on its own | Create the policy, then assign it to projects                                   |
| Project's own limits     | One team project only                                     | `PUT /api/v1/execution-limits/projects/<project-id>` with `"source": "project"` |
| `newProjects` scope      | Each team project created after you set it                | `PUT /api/v1/execution-limits/scopes/newProjects`                               |
| `personalProjects` scope | Each personal project, counted on its own                 | `PUT /api/v1/execution-limits/scopes/personalProjects`                          |

Each counted execution adds one to the instance usage and one to the usage of its project.

### Named policies

A named policy has a name, a period, and a maximum. You assign one policy to more than one team project. Each project counts its own executions against the policy's maximum: projects don't share the number. For example, a policy with a maximum of 1,000 executions a week lets each of its projects run 1,000 executions a week.

When you change a policy's period or maximum, the change applies to every project that has the policy.

### A project's own limits

A team project can have its own limits instead of a named policy. Own limits have a period and a maximum, like a policy, but apply to that one project only. Use them for a project that needs a limit no other project shares.

A team project has a named policy, its own limits, or no limit. Setting one replaces the other.

### Limits for new projects

Assign a policy to the `newProjects` scope to give every new team project that policy when someone creates it. Projects that already exist keep their current limit. Changing or removing the scope's policy later doesn't change projects that already got it.

### Limits for personal projects

Assign a policy to the `personalProjects` scope to limit every personal project. Each personal project counts its own executions against the policy's maximum. Personal projects can't have their own limits or a different policy: requests that set or remove the limit of one personal project return `400`.

### Periods

The instance limit, each policy, and each own limit have a period: `day`, `week`, or `month`. A project and the instance can use different periods. For example, a project can have a limit for each week while the instance has a limit for each month.

A policy or project maximum can't be higher than the instance maximum when both use the same period, or when the policy or project uses the `day` period. n8n rejects such a request with `400`.

## Authentication and permissions

Send an API key in the `X-N8N-API-KEY` header. Refer to [Authentication](authentication.md).

Only instance owners and admins can use these endpoints. The API key needs one of these scopes:

| Request                                       | API key scope           |
| --------------------------------------------- | ----------------------- |
| `GET` requests, including status              | `executionLimit:read`   |
| `POST`, `PUT`, `PATCH`, and `DELETE` requests | `executionLimit:update` |

## Endpoints

All paths start with `/api/v1/execution-limits`. For the instance endpoints, refer to the [Execution limits endpoint reference](https://docs.n8n.io/connect/n8n-api/instance-settings/execution-limits). For every other endpoint, refer to the [Endpoint reference](api-reference.md).

| Endpoint                                                   | What it does                                                 |
| ---------------------------------------------------------- | ------------------------------------------------------------ |
| `GET` and `PUT /instance`                                  | Read or set the instance limit                               |
| `GET /instance/status`                                     | Read the status of the instance limit                        |
| `GET /projects/<project-id>`                               | Read the limit of a project                                  |
| `PUT` and `DELETE /projects/<project-id>`                  | Set or remove the limit of a team project                    |
| `GET /projects/<project-id>/status`                        | Read the limit status of one project                         |
| `GET /projects/status`                                     | List the limit status of every team project that has a limit |
| `GET`, `PUT`, and `DELETE /scopes/newProjects`             | Read, set, or remove the policy for new team projects        |
| `GET`, `PUT`, and `DELETE /scopes/personalProjects`        | Read, set, or remove the policy for all personal projects    |
| `GET` and `POST /policies`                                 | List or create named policies                                |
| `GET`, `PATCH`, and `DELETE /policies/<policy-id>`         | Read, change, or delete a named policy                       |
| `POST /policies/<policy-id>/duplicate`                     | Copy a policy with a new name                                |
| `GET`, `POST`, and `DELETE /policies/<policy-id>/projects` | List, add, or remove the projects of a policy                |

The list endpoints use cursor pagination. Refer to [Pagination](pagination.md). The `POST` endpoints accept an `Idempotency-Key` header. Refer to [Idempotency](idempotency.md).

## How writes work

* **No version field.** No endpoint takes a `version` field. n8n applies the last write. Two admins who change the same limit at once can overwrite each other.
* **`PUT` replaces.** A `PUT` replaces all the values of the limit. Send every field, not only the one you change.
* **`PATCH` changes some fields.** Only policies use `PATCH`. Fields that aren't in the body keep their values.
* **Policy assignments are added and removed.** `POST /policies/<policy-id>/projects` adds projects to a policy, and `DELETE` removes them. No request replaces the full list of a policy's projects.
* **A `GET` body isn't always a valid `PUT` body.** It's valid for the instance limit. For a project limit or a scope, send only the fields that the `PUT` accepts.

## Set the instance limit

You can also set the instance limit in the n8n UI. Refer to [Set the instance limit in Instance settings](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/policies-and-limits/limit-workflow-executions#set-the-instance-limit-in-instance-settings).

This request caps the instance at 100,000 executions each month. Send it with `PUT /api/v1/execution-limits/instance`:

```json
{
	"periodUnit": "month",
	"maxExecutions": 100000
}
```

Send both fields. To remove the instance limit, send the same request with `"maxExecutions": null`. A new instance has `"periodUnit": "month"` and `"maxExecutions": null`.

## Create and assign a named policy

1.  Create the policy with `POST /api/v1/execution-limits/policies`:

    ```json
    {
    	"name": "Standard team",
    	"periodUnit": "week",
    	"maxExecutions": 1000
    }
    ```

    The response has the policy `id` and a `projectCount` of 0. Each policy name must be unique. A name already in use returns `409`.
2.  Assign the policy to team projects with `POST /api/v1/execution-limits/policies/<policy-id>/projects`:

    ```json
    {
    	"projectIds": ["<project-id-1>", "<project-id-2>"]
    }
    ```

    You can send from 1 to 100 project IDs. The policy replaces the policy or own limits that each project had. If one ID doesn't exist, the whole request fails with `404` and no project changes. A personal project ID returns `400`.

To assign a policy to one project, you can also send `PUT /api/v1/execution-limits/projects/<project-id>`:

```json
{
	"source": "policy",
	"policyId": "<policy-id>"
}
```

### Change, remove, or delete a policy

* **Change it:** send `PATCH /api/v1/execution-limits/policies/<policy-id>` with the fields to change, for example `{ "maxExecutions": 2000 }`. The new values apply to every project of the policy.
* **Remove it from projects:** send `DELETE /api/v1/execution-limits/policies/<policy-id>/projects?projectIds=<project-id-1>,<project-id-2>`. A project that has a different policy keeps it. A removed project has no limit.
* **Delete it:** send `DELETE /api/v1/execution-limits/policies/<policy-id>`. If a project, the `newProjects` scope, or the `personalProjects` scope still uses the policy, n8n returns `409`. Remove the policy from them first.
* **Copy it:** send `POST /api/v1/execution-limits/policies/<policy-id>/duplicate` with `{ "name": "<new-name>" }`. The copy has the same description, period, and maximum, and no projects or scopes.

## Give a project its own limits

This request caps one team project at 500 executions each week. Send it with `PUT /api/v1/execution-limits/projects/<project-id>`:

```json
{
	"source": "project",
	"periodUnit": "week",
	"maxExecutions": 500
}
```

The own limits replace any policy that the project had. To remove the project's limit, policy or own limits, send `DELETE /api/v1/execution-limits/projects/<project-id>`.

`GET /api/v1/execution-limits/projects/<project-id>` returns what the limit is in `policy` and where the limit comes from in `source`:

| `source`  | Meaning                                                                |
| --------- | ---------------------------------------------------------------------- |
| `policy`  | The project has a named policy. `policy.id` and `policy.name` name it. |
| `project` | The project has its own limits.                                        |
| `none`    | The project has no limit.                                              |

## Apply a policy to new projects

This request gives every new team project a policy. Send it with `PUT /api/v1/execution-limits/scopes/newProjects`:

```json
{
	"policyId": "<policy-id>"
}
```

Send only `policyId`. It's required, and `null` returns `400`. The response, which `GET /api/v1/execution-limits/scopes/newProjects` also returns, has the policy of the scope:

```json
{
	"policy": {
		"id": "<policy-id>",
		"name": "Standard team",
		"description": null,
		"periodUnit": "week",
		"maxExecutions": 1000
	}
}
```

To stop giving new projects a policy, send `DELETE /api/v1/execution-limits/scopes/newProjects`. Setting or removing the policy of this scope doesn't change the limit of existing projects.

## Apply a policy to personal projects

This request gives every personal project a policy, including existing ones. Send it with `PUT /api/v1/execution-limits/scopes/personalProjects`:

```json
{
	"policyId": "<policy-id>"
}
```

To remove the limit, send `DELETE /api/v1/execution-limits/scopes/personalProjects`.

`GET /api/v1/execution-limits/projects/<project-id>` for a personal project returns the policy of this scope with `source` set to `policy`, or `source` set to `none` when the scope has no policy.

## Read the status of execution limits

The status endpoints return a limit, the executions that remain in the current period, and when the next period starts.

### Instance status

`GET /api/v1/execution-limits/instance/status` returns the status of the instance limit:

```json
{
	"periodUnit": "month",
	"maxExecutions": 100000,
	"remaining": 58750,
	"resetsAt": "2027-01-01T00:00:00.000Z"
}
```

| Field           | Meaning                                                             |
| --------------- | ------------------------------------------------------------------- |
| `periodUnit`    | The period of the limit: `day`, `week`, or `month`                  |
| `maxExecutions` | The maximum for the period, or `null` for no maximum                |
| `remaining`     | The executions left in the current period, or `null` for no maximum |
| `resetsAt`      | When the next period starts, at 00:00 UTC                           |

### Project status

`GET /api/v1/execution-limits/projects/<project-id>/status` returns the status of one team project or personal project:

```json
{
	"projectId": "<project-id>",
	"policy": {
		"id": "<policy-id>",
		"name": "Standard team",
		"periodUnit": "week",
		"maxExecutions": 1000,
		"remaining": 640,
		"resetsAt": "2027-01-04T00:00:00.000Z"
	}
}
```

| Field                  | Meaning                                                                          |
| ---------------------- | -------------------------------------------------------------------------------- |
| `projectId`            | The ID of the project                                                            |
| `policy`               | The limit of the project and its status, or `null` when the project has no limit |
| `policy.id`            | The ID of the named policy, or `null` when the project has its own limits        |
| `policy.name`          | The name of the named policy, or `null` when the project has its own limits      |
| `policy.periodUnit`    | The period of the limit: `day`, `week`, or `month`                               |
| `policy.maxExecutions` | The maximum for the period, or `null` for no maximum                             |
| `policy.remaining`     | The executions left in the current period, or `null` for no maximum              |
| `policy.resetsAt`      | When the next period starts, at 00:00 UTC                                        |

Each project counts over the period of its own policy or own limits, so `periodUnit` and `resetsAt` can differ between projects and from the instance. A personal project uses the policy of the `personalProjects` scope.

Project status doesn't show the instance limit, which can also stop the project's executions. To check it, send `GET /api/v1/execution-limits/instance/status`.

### Status of all team projects

`GET /api/v1/execution-limits/projects/status` lists the status of every team project that has a policy or its own limits, sorted by project ID:

```json
{
	"data": [
		{
			"projectId": "<project-id-1>",
			"policy": {
				"id": "<policy-id>",
				"name": "Standard team",
				"periodUnit": "week",
				"maxExecutions": 1000,
				"remaining": 640,
				"resetsAt": "2027-01-04T00:00:00.000Z"
			}
		},
		{
			"projectId": "<project-id-2>",
			"policy": {
				"id": null,
				"name": null,
				"periodUnit": "week",
				"maxExecutions": 500,
				"remaining": 0,
				"resetsAt": "2027-01-04T00:00:00.000Z"
			}
		}
	],
	"nextCursor": null
}
```

The list doesn't include personal projects or team projects with no limit.

### How n8n calculates status

* **Periods use UTC.** A day starts at 00:00 UTC. A week starts on Monday at 00:00 UTC. A month is the UTC calendar month.
* **Counts can be about 10 seconds behind.** `remaining` might not reflect the most recent executions yet.
* **Counting starts when execution limits turn on.** n8n counts executions from the moment execution limits are on for the instance. The first period can be incomplete.
* **Only workflow executions count.** Agent messages and agent executions don't count. For the full list of what counts, refer to [What counts toward a limit](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/policies-and-limits/limit-workflow-executions#what-counts-toward-a-limit).
* **No limit means `null`.** When the instance or a policy has no maximum, `maxExecutions` and `remaining` are `null`. When a project has no policy and no limits of its own, `policy` is `null`.
* **`remaining` is never below `0`.** Usage can go over the maximum, for example after you lower a limit. `remaining` is then `0`.

## Errors

| Status | When n8n returns it                                                                                                                                                              |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `400`  | The body isn't valid, you set or remove the limit of one personal project, a maximum is higher than the instance maximum, or the scope isn't `newProjects` or `personalProjects` |
| `401`  | The API key is missing or not valid                                                                                                                                              |
| `403`  | The API key doesn't have the scope, the user isn't an owner or admin, or the instance doesn't have the license                                                                   |
| `404`  | The project or policy doesn't exist                                                                                                                                              |
| `409`  | A policy name is already in use, or you delete a policy that a project or scope still uses                                                                                       |
| `503`  | Execution limits are off for the instance                                                                                                                                        |

## Related resources

* [n8n API](./)
* [Authentication](authentication.md)
* [Pagination](pagination.md)
* [Idempotency](idempotency.md)
* [Rate limits](rate-limits.md)
* [Use an API playground](use-an-api-playground.md)
* [Endpoint reference](api-reference.md)
* [Execution limits endpoint reference](https://docs.n8n.io/connect/n8n-api/instance-settings/execution-limits)
* [Limit workflow executions](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/policies-and-limits/limit-workflow-executions)
