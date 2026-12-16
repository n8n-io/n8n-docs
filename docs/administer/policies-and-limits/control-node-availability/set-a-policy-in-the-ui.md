---
description: Use the n8n UI to allow or restrict nodes and credential types for the whole instance.
status: preview
layout:
  description:
    visible: false
---

# Set an instance policy in the UI

Instance owners and admins can set the instance policy for nodes and credential types in the n8n UI. You can change one type at a time, or many at once.

{% hint style="info" %}
**Preview status**

Node type policies and credential type policies are in Preview and may change in future releases. Avoid relying on them in production. Refer to [Understand feature availability](../../understand-feature-availability.md#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

{% hint style="info" %}
**Feature availability**

The **Node and credential policies** settings page is available from n8n 2.50.0 on 2.x and from n8n 3.4.0 on 3.x. Selecting **Projects decide** and the **Projects** column are available from n8n 3.7.0.
{% endhint %}

This page covers the instance policy. To give a team project its own policy, refer to [Set a project policy in the UI](set-a-project-policy-in-the-ui.md). For rules that the UI doesn't support, refer to [What the UI can't do](#what-the-ui-cant-do).

## Open the policy pages

1. Go to **Instance settings** > **Policies**.
2. In the **Access control** section, select **Configure** on **Node and credential policies**.
3. Select **Global instance policy**.

The **Node and credential policies** page shows how many nodes and credential types the instance policy restricts, out of the total available.

## Find a node or credential type

The **Global instance policy** page has a **Nodes** tab and a **Credentials** tab. Each tab lists the types in a table with these columns:

| Column | Shows |
|--------|-------|
| **Name** | The display name of the node or credential type. Community nodes show **Community node** below the name, from n8n 3.6.0. |
| **Access** | **Allowed**, **Restricted**, or **Projects decide**. |
| **Uses**, **Workflows**, **Active workflows** | How many nodes use the type, in how many workflows, and how many of those workflows are active. |
| **Projects** | How many team projects restrict the type, for example **Restricted in 2 projects** or **Not restricted in any project**. Select the value to see the access of the type in each team project. |

To find a type:

- Use the search box. It matches the display name and the type name.
- Use the access filter to show **All**, **Allowed**, **Projects decide**, or **Restricted** types. Each option shows how many types have that access.
- On the **Nodes** tab, the same filter also has a source section: **All**, **Built-in**, or **Community**. The source section is available from n8n 3.6.0.

## Allow or restrict a type

To change the access of one type, use the dropdown in the **Access** column and select one of these options. n8n saves the change at once. There's no **Save** button.

| Access | Effect in team projects |
|--------|-------------------------|
| **Allowed** | Allowed. A project policy can restrict it. |
| **Projects decide** | Restricted until a project policy allows it. |
| **Restricted** | Restricted. A project policy can't allow it. |

n8n first removes the rules that name the type. If the remaining rules already give the type the access you chose, n8n adds no rule. Otherwise, it adds one rule for the type name. The other types in the package don't change.

**Projects decide** means the instance delegates the type to team projects. An instance admin can allow it on the [project policy page](set-a-project-policy-in-the-ui.md), and a user with the **Admin** role in a team project can allow it with the [public API](set-a-policy-with-the-api.md). Personal projects always follow the instance policy, so the type stays blocked there. In n8n 3.5 and earlier, the page calls this access **Open to project opt-in**. In n8n 3.5 and 3.6, the page shows it read-only for a type that a rule delegates, and you can't select it.

### Review a change before you restrict

When you restrict a type that workflows use, or when n8n can't load how many workflows use it, n8n opens a review dialog before it saves the change. The dialog shows:

- How many uses of the type exist, in how many workflows.
- How many of those workflows are active.
- What happens next: affected workflows can't be published. Published workflows stay published, but their executions fail.

Select **Restrict** to save the change, or **Cancel** to keep the old access. If no workflow uses the type, n8n saves the change without a dialog. Allowing a type never opens a dialog.

When you change an allowed type to **Projects decide**, and workflows use it or n8n can't load how many do, n8n opens a similar review dialog first, because the type becomes restricted in every project that doesn't allow it. Select **Let projects decide** to save the change. Changing a restricted type to **Projects decide** never opens a dialog.

## Change several types at once

To change many types in one step:

1. Select the checkbox of each row. The checkbox in the table header selects every row on the current page. To select every row that matches the search and filter, select **Select all** with the number of rows.
2. In the bar that appears, select **Restrict**, **Let projects decide**, or **Allow**.

n8n saves the change in one write. It changes all the selected types or none. The selection stays when you change page, search, or filter.

## See the details of a type

Select a row to open the access dialog of that type. It shows:

- The access of the type, and how many workflows use it.
- A list of related nodes and credential types that you may want to review, each with its own access. For the **HTTP Request** node, the dialog tells you to restrict credential types on the **Credentials** tab, because the node can call almost any API with a credential.
- From n8n 3.6.0, node dialogs include an **Actions** tab. Actions have the same access as the node. You can't change them on their own.

## When two admins change a policy

Every save carries the policy version that the page loaded. If another admin changes the policy first, n8n doesn't save your change. It shows the warning **The policy changed**, and reloads the page with the current policy. Make your change again.

If **Could not save the policy** says that the page can't change this policy, the policy uses several policy documents, or a document that other scopes share. Use the API to change it.

## What the UI can't do

Use the [public API](set-a-policy-with-the-api.md) for these tasks:

- In n8n 3.6 and earlier, delegate a type to projects.
- Change the default action of a policy.
- Write a rule with a `package` selector, or with an `extends` selector for credential types.
- Change the order of rules.
- Change a policy that uses several policy documents.

## Related resources

* [Node and credential policies](./)
* [Node type policies](node-type-policies.md)
* [Credential type policies](credential-type-policies.md)
* [Set a project policy in the UI](set-a-project-policy-in-the-ui.md)
* [Set a policy with the API](set-a-policy-with-the-api.md)
