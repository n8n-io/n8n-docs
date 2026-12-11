---
description: >-
  Connect workflows, data tables, and agents to an n8n app, set what the app can
  do with them, and meet the requirements each connected resource has.
status: preview
layout:
  description:
    visible: false
---

# Connect workflows, data tables, and agents

An app uses your workflows, data tables, and agents through connections, and you manage them in the app's **Configure** tab under **Connections**.

{% hint style="info" %}
**Feature availability**

Apps are available on:

- **n8n Cloud:** Starter, Pro
- **Self-hosted:** Community, Registered Community, Business, Enterprise

Apps aren't available on n8n Cloud Enterprise. On self-hosted n8n, an instance admin needs to set up apps before people can use them. Apps are available from n8n 3.7.0. On n8n Cloud, they're rolling out gradually, so you might not see them in your instance yet.
{% endhint %}

{% hint style="info" %}
**Preview status**

Apps are in Preview. They may change in future releases, so avoid relying on them for critical work. Refer to [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

## How connections work

A connection gives an app access to one workflow, data table, or agent. n8n Assistant usually creates connections for you while it builds the app, and asks for your approval first. See [Create and edit an app](create-and-edit-an-app.md#approve-the-resources-an-app-uses).

Connections follow these rules:

* An app can only connect to workflows, data tables, and agents in its own project.
* An app can have up to 50 connections.
* Connections are part of an app version. When you add or remove a connection, n8n creates a new version, and the change reaches the published app only when you publish again.
* The app's code refers to each connection by name. If you add a connection yourself, the app doesn't use it until you ask n8n Assistant to update the app.

{% hint style="warning" %}
Everyone who can open an app can use all of its connections. Workflows and data tables run on behalf of the app's project and use the project's credentials, not the visitor's. For example, if a connected workflow sends email from a shared Gmail account, anyone who can open the app can trigger those emails. Only connect what the app needs, and control who can open it. See [Publish and share an app](publish-and-share-an-app.md#who-can-open-an-app).
{% endhint %}

## View and change connections

1. Open the app, then select the **Configure** tab.
2. Under **Connections**, find the **Workflows**, **Data tables**, and **Agents** the app uses.
3. Select a connection to see what the app can do with it, for example "The Assistant set up the app to read, insert rows in this table". From here, you can open the resource or select **Remove**.

To add a connection, select **Add workflow**, **Add data table**, or **Add agent**, then search for the resource. Then ask n8n Assistant to use it in the app.

When you remove a connection, n8n asks you to confirm with **Remove {name}?**. Parts of the app that use the resource show an error until n8n Assistant updates them.

If a connection needs your attention, for example because the resource isn't published, the **Configure** tab shows a badge with the number of connections that need attention.

## Connect a workflow

An app can run a connected workflow, pass it inputs, and show the result. A workflow needs all of these before an app can run it:

* **The right trigger.** The workflow must start with an [Execute Sub-workflow Trigger](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/core-nodes/n8n-nodes-base.executeworkflowtrigger), shown on the canvas as **When Executed by Another Workflow**. The trigger's input fields define what the app can send to the workflow.
* **No Form nodes.** A workflow that contains a Form node can't run from an app.
* **Published.** The app always runs the published version of the workflow. Changes you haven't published don't affect the app. See [Save and publish workflows](../understand-workflows/save-and-publish-workflows.md).
* **Allows the project to call it.** The workflow's [This workflow can be called by](../manage-workflows/configure-workflow-settings.md#this-workflow-can-be-called-by) setting must allow workflows from the app's project.

The workflow's result is what the last node returns. To show a clear error message in the app when something goes wrong, end the failing branch with a **Stop and Error** node. For any other error, people using the app only see "The workflow failed."

### Executions from apps

Each time an app runs a workflow, n8n creates an execution. n8n follows the workflow's **Save successful production executions** and **Save failed production executions** settings, so you find app runs in the workflow's executions list only if the workflow saves them. See [Configure workflow settings](../manage-workflows/configure-workflow-settings.md).

## Connect a data table

An app can work with the rows of a connected [data table](../work-with-data/data-tables.md) directly, without a workflow. Each data table connection has one or more of these permissions:

| Permission | What the app can do |
|------------|---------------------|
| **read** | List and filter rows. |
| **insert** | Add new rows, up to 100 at a time. |
| **update** | Change existing rows. |
| **delete** | Delete rows. |

When you add a data table yourself in the **Configure** tab, the connection gets the **read** permission only. To give the app more permissions, ask n8n Assistant.

### Keep data private to each person

Everyone who can open the app sees every row in a connected data table. This works well when everyone shares the same data, such as a team dashboard. If each person should only see or change their own rows, don't connect the data table directly. Instead, ask n8n Assistant to connect a workflow that reads and writes the table on behalf of each person. For example:

```
Each person should only see the requests they submitted. Don't connect the
Requests table to the app. Use a workflow that saves and lists requests for
the person using the app.
```

n8n tells the workflow who's using the app, so the workflow can filter rows by person. The person using the app can't change this value.

## Connect an agent

An app can chat with a connected [agent](../build-and-manage-agents/README.md), for example to build a support chat page. Each agent connection has one or more of these permissions:

| Permission | What the app can do |
|------------|---------------------|
| **chat** | Send messages to the agent and show its replies. |
| **history** | Show each person their own past conversations with the agent. |

When you add an agent yourself in the **Configure** tab, the connection gets the **chat** permission only.

The agent must be published. The app chats with the published version.

Each person who uses the app gets their own conversations with the agent. People never see each other's conversations. Messages to the agent can be up to 8,000 characters, and n8n limits how often each person can send messages. See [App limits and troubleshooting](app-limits-and-troubleshooting.md).

## Publish connected workflows and agents

When you publish an app, n8n also publishes any connected workflows and agents that have never been published. Workflows and agents that are already published keep their current published version. If you've changed one of them since you last published it, publish it yourself to make those changes reach the app.

To publish a workflow or agent, you need permission to publish it. If you don't have that permission, n8n skips it, and parts of the app that use it show an error until someone publishes it. See [Publish and share an app](publish-and-share-an-app.md#publish-an-app).

## Related resources

* [Build apps](./)
* [Create and edit an app](create-and-edit-an-app.md)
* [Publish and share an app](publish-and-share-an-app.md)
* [App limits and troubleshooting](app-limits-and-troubleshooting.md)
* [Data tables](../work-with-data/data-tables.md)
* [Build and manage agents](../build-and-manage-agents/README.md)
