---
description: >-
  Create an n8n app by describing it to n8n Assistant, review the plan, approve
  the resources it connects, and test the app in the preview.
status: preview
tags:
  - tag: preview
    primary: true
layout:
  description:
    visible: false
---

# Create and edit an app

You create and change an app by chatting with n8n Assistant, then test it in the app's **Preview** tab.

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

## Before you create an app

To create or edit an app, you need:

* Access to [n8n Assistant](../ways-of-building-workflows/n8n-assistant.md). n8n Assistant writes and builds every app.
* A project role that lets you create and edit apps, such as project admin or editor. In your personal project, you can always create apps.

Decide which project the app belongs to before you start. An app can only use workflows, data tables, and agents from its own project, and only people with access to that project can open it.

## Create an app

1. Open the **Overview** page or a project, then select the **Apps** tab.
2. Select **Create app**. You can also select **+** in the side menu, then **New app**. n8n opens n8n Assistant with the prompt **Build an app with workflows, data tables and agents**.
3. Describe the app you want. Say what people should see and do, and which workflows, data tables, or agents it should use. You can also start from one of the suggestions, such as **One dashboard for my numbers** or **Collect leads with a form**.
4. Answer any questions the Assistant asks.
5. Review the plan in the **Review the app plan** card:
	* **App title**: the name of the app. You can change it here.
	* **Connections**: the workflows, data tables, and agents the app will use. Each one is marked **Existing** if it's already in your project, or **To be created** if the Assistant will build it for you.
	* To change the plan, describe what you want in the text box, for example "Remove the agent" or "Show the total at the top."
6. Select **Start building**. n8n creates the app, and the Assistant starts building it.

The Assistant builds the app in stages. It creates the layout first, then creates any new workflows, data tables, or agents, connects them to the app, and fills the app with real data. The preview updates after each stage.

### Example prompt

A specific prompt gives you a better first version and fewer rounds of changes:

```
Build a tracker for our support requests. List the requests from the Support
requests data table, with filters for status and priority. Let me open a
request, change its status, and assign it to someone on the team. When I mark
a request as resolved, run the "Notify customer" workflow. Add a summary page
that shows how many requests are open for each priority.
```

## Approve the resources an app uses

Before the Assistant connects a workflow, data table, or agent to your app, it asks for your approval. The request names the resource and the permissions, for example "Give the app access to data table 'Leads' (read, insert)."

* **Allow once**: connect this resource now.
* **Always allow**: connect this resource now, and don't ask again during this session for the same app, resource, and permissions. If the Assistant later asks for more permissions on the same resource, such as delete as well as read, it asks you again.
* **Deny**: don't connect the resource. The Assistant doesn't try again and continues without it.

Only allow the permissions the app needs. Everyone who can open the app can use what its connections allow. See [Connect workflows, data tables, and agents](connect-workflows-data-tables-and-agents.md) for what each permission does.

## Edit an app

To change an app, open it from the **Apps** tab. n8n opens the app next to an n8n Assistant chat. Describe the change you want, and the Assistant updates and rebuilds the app.

To point at a specific part of the app:

1. In the **Preview** tab, select **Select**.
2. Select the element in the preview. n8n adds it to the chat.
3. Describe what to change about it, for example "Make this button red" or "Sort this table by date."

Each change creates a new version of the app. Changes don't reach people using the published app until you publish again. See [Publish and share an app](publish-and-share-an-app.md).

## Test an app in the preview

The **Preview** tab shows the latest version of your app, including changes you haven't published. The preview uses your real workflows, data tables, and agents, so actions you take in it have real effects, such as inserting rows or sending emails.

Use the toolbar to check the app in different conditions:

| Control | What it does |
|---------|--------------|
| **Screen size** | Shows the app at **Desktop**, **Tablet**, or **Mobile** width. |
| **Theme** | Shows the app in the **Light** or **Dark** theme. |
| **Reload preview** | Reloads the app. |
| **Open in new tab** | Opens the preview in a separate browser tab. |

### Confirm before a new version runs

The preview runs the app as you, so it can use your access to run workflows and agents and change data tables. When you open a version of the app for the first time, n8n asks you to confirm with **Run {name}?** before it loads. Select **Run app** to continue.

n8n doesn't ask about versions your own Assistant chat created. It asks when the version came from someone else, for example a teammate who edited the app.

### Who can use the preview

Only people who can edit the app can preview it. Project viewers can open the published app, but see **You can't preview this app** in the **Preview** tab.

## When a build fails

If n8n can't build a version of your app, the preview shows **App build failed**. Ask n8n Assistant to fix it, for example "The build failed, please fix it." If the build fails three times in a row, the Assistant stops and tells you what went wrong, so you can change your request.

A failed build doesn't affect the published app. People keep using the last published version.

## Related resources

* [Build apps](./)
* [Connect workflows, data tables, and agents](connect-workflows-data-tables-and-agents.md)
* [Publish and share an app](publish-and-share-an-app.md)
* [App limits and troubleshooting](app-limits-and-troubleshooting.md)
* [Use n8n Assistant](../ways-of-building-workflows/n8n-assistant.md)

