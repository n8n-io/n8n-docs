---
description: >-
  Limits that apply to n8n apps, such as connections, versions, agent messages,
  and request rates, and how to fix common app errors.
status: preview
tags:
  - tag: preview
    primary: true
layout:
  description:
    visible: false
---

# App limits and troubleshooting

This page lists the limits that apply to n8n apps and explains how to fix common errors you and the people using your apps might see.

{% hint style="info" %}
**Feature availability**

Apps are available on:

- **n8n Cloud:** Starter, Pro
- **Self-hosted:** All editions

Apps aren't available on n8n Cloud Enterprise. Apps are available from n8n 3.7.0. On self-hosted n8n, an instance admin needs to [set up apps](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/set-up-apps). On n8n Cloud, apps are rolling out gradually, so you might not see them in your instance yet.
{% endhint %}

{% hint style="info" %}
**Preview status**

Apps are in Preview and may change in future releases. Avoid relying on them in production. Refer to [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

{% hint style="info" %}
**Limited enterprise readiness**

Apps have Limited enterprise readiness. They partially support the following Enterprise capabilities:

- **SSO**
- **RBAC and project scoping**
- **Queue mode and multi-main**

Other Enterprise capabilities either don't apply to apps or apps don't support them yet. Refer to [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#enterprise-capabilities) for the full list of Enterprise capabilities.
{% endhint %}

## App limits

These are the default limits. On self-hosted n8n, an instance admin can change most of them with [apps environment variables](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/basic-configuration/use-environment-variables/apps).

### Limits for each app

| Limit | Value |
|-------|-------|
| Connections | 50 |
| Versions n8n keeps | 20 most recent, plus the published version and the latest version that built without errors |
| **App title** length | 128 characters |
| **App URL** length | 54 characters. On n8n Cloud, 52 characters minus the length of your instance name |
| Build time | 10 minutes. A build that takes longer fails. |

### Limits for people using an app

| Limit | Value |
|-------|-------|
| Rows inserted into a data table in one request | 100 |
| Size of one request from the app, such as workflow inputs or new rows | 1 MB |
| Length of one message to an agent | 8,000 characters |
| Messages to an agent, for each person in each app | 100 an hour |
| Agent replies in progress at once, for each person in each app | 2 |
| Agent replies in progress at once, across all apps | 20 |
| Workflow runs in progress at once, across all apps | 20 |

A new message to an agent and an answer to a question the agent asked both count as messages.

On self-hosted n8n with multiple main instances, n8n counts these limits separately on each main instance. For example, with two main instances, apps can run up to 40 workflows at once.

n8n also limits how many requests and sign-ins can come from one network address each minute. These limits are high enough for normal use. People who use an app from the same office network share the same network address and the same limits.

### Long-running workflows

When an app runs a workflow, n8n waits up to 60 seconds for the result. If the workflow takes longer, it keeps running, and the app checks for the result until the workflow finishes. Design the app to show that the workflow is still running, for example by asking n8n Assistant to add a loading message.

## Troubleshoot errors in the app editor

### App build failed

The preview shows **App build failed**. n8n couldn't build the latest version of the app. Ask n8n Assistant to fix it, for example "The build failed, please fix it". The published app isn't affected. If the Assistant can't fix the build after three tries, it stops and explains the problem. Describe the change you want in a different way, or restore an earlier version from **View versions**.

### Can't preview an app

The **Preview** tab shows **You can't preview this app**. Only people who can edit an app can preview it. Ask a project admin to give you the project editor or admin role. You can still open the published app.

### A connection needs your attention

The **Configure** tab shows a badge when a connection has a problem:

* `This workflow hasn't been published yet` or `This agent hasn't been published yet`: publish the workflow or agent. Parts of the app that use it show an error until you do.
* `This resource is no longer in the project`: someone deleted the resource or moved it to another project. Move it back, or ask n8n Assistant to change the app so it doesn't use the resource, then remove the connection.

### App draft changed

n8n shows `The app draft changed` followed by a request to reload. Someone else changed the app while you were working on it. Reload the page to get the latest version, then make your change again.

### Can't delete an app

You can't delete an app while it's building. Wait for the build to finish, then try again.

## Troubleshoot errors when using an app

How an app shows errors depends on how n8n Assistant built it. Most apps show the message n8n sends, so the messages below are what people most often see.

### No access to an app

The app shows `You don't have access to this app. Contact your project administrator.` The person doesn't have access to the app's project, or their project role doesn't let them view apps, for example the Chat user role. Add them to the project with the viewer, editor, or admin role. The change applies within about 30 seconds. See [Who can open an app](publish-and-share-an-app.md#who-can-open-an-app).

### Sign-in didn't finish

The app shows one of these messages:

* `App sign-in expired or is invalid. Open the app again to restart sign-in.`
* `App sign-in was canceled. Open the app again to restart sign-in.`
* `Restart app sign-in in this browser.`

Sign-in didn't finish, or it started in a different browser or tab that has since closed. Open the app again in the browser you're using now to restart sign-in.

### App address doesn't open

The app isn't published, or someone changed its **App URL**. Check that the app shows **Published**, and share the current link from the share icon next to **Publish**.

### Workflow or agent isn't published

The app shows `The bound workflow is not published. Publish it so the app can run it.` or `The bound agent is not published. Publish it so the app can chat with it.` Publish the workflow or agent, or publish the app again to publish connected workflows and agents that aren't published yet.

### Workflow doesn't allow the app to call it

The app shows `The bound workflow does not allow this app to call it. Check its "This workflow can be called by" setting.` Open the workflow's settings and change **This workflow can be called by** so it allows workflows from the app's project. See [Configure workflow settings](../manage-workflows/configure-workflow-settings.md#this-workflow-can-be-called-by).

### Workflow can't run from an app

The app shows `The bound workflow cannot run from an app. Check its trigger and nodes in n8n.` The workflow doesn't start with an **Execute Sub-workflow Trigger**, or it contains a Form node. See [Connect a workflow](connect-workflows-data-tables-and-agents.md#connect-a-workflow) for the requirements.

### Workflow failed

The app shows `The workflow failed.` The workflow ran but stopped with an error. For security, the app doesn't show the details. Open the workflow's executions to find the error, if the workflow saves failed executions. To show a specific message in the app, end the failing branch with a **Stop and Error** node.

### Agent errors

| Message | Cause and fix |
|---------|---------------|
| `The agent is busy. Try again in a moment.` | n8n has reached its limit of 20 agent replies in progress from apps. Wait and try again. |
| `Too many agent chats are in progress. Wait for one to finish, then try again.` | The person already has two replies in progress with agents in this app. Wait for a reply to finish. |
| `You sent too many messages to the agent. Try again later.` | The person reached the limit of 100 messages an hour in this app. Wait and try again. |
| `The agent is waiting for an answer in this session. Resume it before you send a new message.` | The agent asked a question. Answer it before you send a new message. |
| `The agent could not answer.` | The agent ran into an error. Check the agent's sessions in n8n for details. |

### Resource is no longer in the project

The app shows `The bound workflow is no longer in the app project.` The same applies to data tables and agents, with `data table` or `agent` in place of `workflow`. Someone deleted the resource or moved it to another project. Move it back, or ask n8n Assistant to change the app.

## Related resources

* [Build apps](./)
* [Create and edit an app](create-and-edit-an-app.md)
* [Connect workflows, data tables, and agents](connect-workflows-data-tables-and-agents.md)
* [Publish and share an app](publish-and-share-an-app.md)

