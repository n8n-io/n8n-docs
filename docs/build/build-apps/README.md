---
description: >-
  Build web apps, such as dashboards, forms, and trackers, with n8n Assistant.
  Apps use your workflows, data tables, and agents as their backend.
status: preview
layout:
  description:
    visible: false
tags:
  - tag: preview
    primary: true
---

# Build apps

An n8n app is a small web app, such as a dashboard, form, or tracker, that n8n Assistant builds for you and that people in your project open in their browser.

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

## What you can build with apps

Use an app when you want to give people a simple screen on top of the work you've already built in n8n. For example:

* A dashboard that shows sales, sign-ups, or other numbers from your data tables.
* A lead form that saves each lead to a data table and runs a workflow to send a follow-up email.
* A chat page where people talk to one of your agents.
* A list of overdue invoices with a button that runs a workflow to send a reminder.

## How apps work

You build an app by chatting with [n8n Assistant](../ways-of-building-workflows/n8n-assistant.md). You describe what you want, review the plan the Assistant suggests, and the Assistant writes and builds the app. You don't write code yourself. Apps need n8n Assistant, so they're only available where the Assistant is.

An app has no logic or storage of its own. It uses n8n as its backend through **connections** to resources in the same project:

| Connection | What the app can do |
|------------|---------------------|
| **Workflow** | Run the workflow and show its result. |
| **Data table** | Read, insert, update, or delete rows, depending on the permissions the app has. |
| **Agent** | Chat with the agent, and optionally show each visitor their own past conversations. |

When someone uses the app, n8n first checks that they can open it. Connected workflows and data tables then run with the project's credentials, not the person's own. Each person gets their own conversations with a connected agent. Each app belongs to one project, and it can only connect to workflows, data tables, and agents in that project.

## Drafts, previews, and published apps

Every change to an app's code or connections creates a new version. You test the latest version in the **Preview** tab while you work on it. People only see the app once you publish it, and later changes don't reach them until you publish again.

## Who can open an app

People open a published app at its own web address and sign in with their n8n account. There are no public apps. Only these people can open an app:

* Members of the app's project whose role lets them view apps.
* Instance owners and admins.

To let more people use an app, add them to the app's project. Only you and instance owners and admins can open an app in your personal project.

## In this section

* [Create and edit an app](create-and-edit-an-app.md): build an app with n8n Assistant, change it, and test it in the preview.
* [Connect workflows, data tables, and agents](connect-workflows-data-tables-and-agents.md): what an app can use from your project and what each connected resource needs.
* [Publish and share an app](publish-and-share-an-app.md): publish an app, manage its versions and address, control who can open it, and delete it.
* [App limits and troubleshooting](app-limits-and-troubleshooting.md): limits that apply to apps, and how to fix common errors.

## Related resources

* [Build](../README.md)
* [Build and manage agents](../build-and-manage-agents/README.md)
* [Use n8n Assistant](../ways-of-building-workflows/n8n-assistant.md)
* [Data tables](../work-with-data/data-tables.md)
* [Save and publish workflows](../understand-workflows/save-and-publish-workflows.md)

