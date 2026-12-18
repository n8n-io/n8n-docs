---
description: >-
  Publish an n8n app, manage its versions, title, and web address, control who
  can open it, and delete it.
status: preview
tags:
  - tag: preview
    primary: true
layout:
  description:
    visible: false
---

# Publish and share an app

Publish an app to make it available at its own web address to everyone in its project, then manage its versions, address, and access.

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

## Publish an app

When the app is ready, publish it:

1. Open the app and test the latest version in the **Preview** tab.
2. Select **Publish**.
3. In the **Publish app** dialog, enter a **Version name**. You can also add a description in **Describe changes (optional)**.
4. Check the connections listed in the dialog:
	* Connections under **When you publish the app, these connections will be published too** are workflows and agents that aren't published yet. n8n publishes them with the app.
	* Connections under **These connections can't be published yet, so they'll be skipped** are workflows or agents you don't have permission to publish. Parts of the app that use them show an error until someone with permission publishes them.
5. Select **Publish**.

After you publish, the button shows **Published** until you make another change. You can only publish a version that built without errors.

Publishing an app doesn't publish new changes to workflows and agents that were already published. If you changed a connected workflow or agent, publish it from its own editor. See [Connect workflows, data tables, and agents](connect-workflows-data-tables-and-agents.md#publish-connected-workflows-and-agents).

## Open and share a published app

To open the published app, select the arrow next to **Publish**, then **Open app**.

To share the app, select the share icon next to **Publish** and copy the **Link**. Send the link to people in the app's project. They sign in with their n8n account the first time they open it. See [How people sign in to an app](#how-people-sign-in-to-an-app).

## Manage app versions

Every change to an app's code or connections creates a version. To see them, select the arrow next to **Publish**, then **View versions**. The **Versions** panel lists each version with its name and age, and marks it as **Published**, **Building**, or **Build failed**.

From a version's actions menu, you can:

* **Publish version**: make this version the published app. Use this to roll back the published app to an earlier version.
* **Restore**: create a new version with the same code and connections as this version, then build it. Use this to undo changes and continue editing from an earlier version.

n8n keeps the 20 most recent versions of each app. It always keeps the published version, the latest version, and the latest version that built without errors.

## Unpublish an app

To stop people from opening an app without deleting it:

1. Select the arrow next to **Publish**, then **Unpublish**.
2. Confirm with **Unpublish app?**.

People can't open the app until you publish it again. You can keep editing and previewing it.

## Change an app's title or web address

Change how the app appears in the browser in the app's **Configure** tab, under **General**:

* **App title**: the name people see.
* **App URL**: the part of the web address you control. Use lowercase letters, numbers, and single hyphens between them. On n8n Cloud, n8n adds your instance name to the address, so the maximum length can be less than 54 characters.

{% hint style="warning" %}
When you change the **App URL** of a published app, links to the old address stop working and everyone using the app has to sign in again. n8n asks you to confirm with **Change the app URL?**.
{% endhint %}

## Who can open an app

There are no public apps. To open an app, people must sign in with an account on your n8n instance and have access to the app's project:

| Role | Open the published app | Create, edit, preview, publish, and delete apps |
|------|------------------------|--------------------------------------------------|
| Instance owner or admin | Yes, in every project | Yes, in every project |
| Project admin or editor | Yes | Yes |
| Project viewer | Yes | No |
| Chat user | No | No |

On self-hosted Enterprise, you can also control access to apps with custom roles:

* **Custom project roles:** in the **Apps** section of the **Project roles** editor, **View** lets people open the published app and see its versions. **Edit** lets them edit, preview, and publish apps. **Create** and **Delete** control creating and deleting apps. Selecting **View** also selects **List**, which shows the **Apps** tab. Refer to [Custom project roles](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/manage-users-and-access/set-permissions-and-roles-rbac/create-custom-project-roles).
* **Custom instance roles:** in the **Instance roles** editor, **Apps** > **View** lets people open apps in every project. **Manage** lets them create, edit, and delete apps in every project. Refer to [Custom instance roles](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/manage-users-and-access/set-permissions-and-roles-rbac/create-custom-instance-roles).

Only the project's owner and instance owners and admins can open an app in a personal project. To share an app with others, build it in a team project and add people to that project. You can't make an app available to everyone on the instance. See [Understand project roles](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/manage-users-and-access/set-permissions-and-roles-rbac/understand-project-roles) and [Organize work in projects](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/manage-users-and-access/organize-work-in-projects).

When you add someone to a project, remove them, or change their role, the change applies to apps within about 30 seconds.

Everyone who can open an app can use all its connections, and workflows run with the project's credentials. Check what an app can do before you add people to its project. See [Connect workflows, data tables, and agents](connect-workflows-data-tables-and-agents.md#how-connections-work).

## How people sign in to an app

When someone opens an app for the first time, n8n asks them to sign in to your n8n instance if they aren't already signed in. n8n then shows **Sign in to "{app name}"** with a warning that the app runs as them and can use their access in n8n. They select **Continue to app** to open it.

n8n remembers this choice, so people don't see the screen again each time they open the app. Their app session expires after a while, and n8n signs them in again automatically while they're still signed in to n8n.

## Delete an app

1. Open the **Apps** tab, or open the app.
2. Open the app's actions menu, then select **Delete**.
3. Confirm with **Delete app?**.

Deleting an app removes it, all its versions, and everyone's access to it. You can't undo this. Connected workflows, data tables, and agents stay in your project.

You can't delete an app while it's building. Wait for the build to finish, then try again.

Deleting a project also deletes the apps in it.

## Related resources

* [Build apps](./)
* [Create and edit an app](create-and-edit-an-app.md)
* [Connect workflows, data tables, and agents](connect-workflows-data-tables-and-agents.md)
* [App limits and troubleshooting](app-limits-and-troubleshooting.md)
* [Save and publish workflows](../understand-workflows/save-and-publish-workflows.md)

