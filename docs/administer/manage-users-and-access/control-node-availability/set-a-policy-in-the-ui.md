---
description: Use the n8n UI to allow or restrict nodes and credential types for the whole instance.
status: preview
tags:
  - tag: preview
    primary: true
layout:
  description:
    visible: false
---

# Set a policy in the UI

Instance owners and admins can set the instance policy for nodes and credential types in the n8n UI. In the UI, you change the access of one node or credential type at a time, or of many at once.

{% hint style="info" %}
**Preview status**

The policy pages are in Preview and may change in future releases.
{% endhint %}

To set a project policy, or to use a rule that the UI doesn't support, use the [public API](set-a-policy-with-the-api.md). Refer to [What the UI can't do](#what-the-ui-cant-do).

## Open the policy pages

1. Go to **Settings** > **Security**.
2. In the **Access control** section, select **Configure** on **Node and credential policies**.
3. Select **Global instance policy**.

The **Node and credential policies** page shows how many nodes and how many credential types the instance policy restricts, out of all of each.

## Find a node or credential type

The **Global instance policy** page has a **Nodes** tab and a **Credentials** tab. Each tab lists the types in a table with these columns:

| Column | Shows |
|--------|-------|
| **Name** | The display name of the node or credential type. Community nodes show **Community node** below the name. |
| **Access** | **Allowed**, **Restricted**, or **Projects decide**. |
| **Uses**, **Workflows**, **Active workflows** | How many nodes use the type, in how many workflows, and how many of those workflows are active. |

To find a type:

- Use the search box. It matches the display name and the type name.
- Use **Filter by access** to show **All**, **Allowed**, **Projects decide**, or **Restricted** types. n8n shows **Projects decide** only if a type has that access.
- On the **Nodes** tab, filter by source: **All**, **Built-in**, or **Community**.

## Allow or restrict a type

To change the access of one type, use the dropdown in the **Access** column and select **Allowed** or **Restricted**. n8n saves the change at once. There is no **Save** button.

The UI writes a rule for that exact type name in the instance policy. If a package or `extends` rule already decides the type, the UI adds a rule for the type above it. The other types in the package don't change.

The UI doesn't offer **Projects decide**. This access means the instance delegates the type. A user with the **Admin** role in a team project can then allow it in that project's policy. Personal projects always follow the instance policy. If the instance policy delegates a type, the table shows **Projects decide**. Use the API to change it.

Some rows are read-only. For example, a rule that the UI can't edit can decide the type. Use the API to change those rows.

### Review a change before you restrict

When you restrict a type that workflows use, n8n opens a review dialog before it saves the change. The dialog shows:

- How many uses of the type exist, in how many workflows.
- How many of those workflows are active.
- What happens next: affected workflows can't be published. Active workflows stay published, but their runs fail.

Select **Restrict** to save the change, or **Cancel** to keep the old access. If no workflow uses the type, n8n saves the change without a dialog. Allowing a type never opens a dialog.

## Change several types at once

To change many types in one step:

1. Select the checkbox of each row, or select the checkbox in the table header. To select every row that matches the search and filter, select **Select all** with the number of rows.
2. In the bar that appears, select **Restrict** or **Allow**.

n8n saves the change in one write. It changes all the selected types or none. The selection stays when you change page, search, or filter. Rows that you can't edit can't be selected.

## See the details of a type

Select a row to open the access dialog of that type. It shows:

- The access of the type, and how many workflows use it.
- A list of related nodes and credential types that you may want to review, each with its own access. For example, the **HTTP Request** node can call almost any API with a credential, so it appears next to the credential types.
- For a node, an **Actions** tab. Actions have the same access as the node. You can't change them on their own.

## When two admins change a policy

Every save carries the policy version that the page loaded. If another admin changes the policy first, n8n doesn't save your change. It shows the warning **The policy changed**, and reloads the page with the current policy. Make your change again.

If n8n shows **Could not save the policy**, the UI can't change that policy. This happens when the policy uses several policy documents, or a document that other scopes share. Use the API to change it.

## What the UI can't do

Use the [public API](set-a-policy-with-the-api.md) for these tasks:

- Set a project policy.
- Delegate a type to projects.
- Write a rule with a `package` selector, or with an `extends` selector for credential types.
- Change the order of rules.
- Change a policy that uses several policy documents.

## Related resources

* [Control node and credential availability](README.md)
* [Node type policies](node-type-policies.md)
* [Credential type policies](credential-type-policies.md)
* [Set a policy with the API](set-a-policy-with-the-api.md)
