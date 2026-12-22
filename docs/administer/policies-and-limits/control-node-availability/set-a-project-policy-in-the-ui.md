---
description: Use the n8n UI to give a team project its own node and credential policy, restrict types or allow the ones the instance leaves to projects, and delete the policy.
status: preview
layout:
  description:
    visible: false
---

# Set a project policy in the UI

A project policy lets an instance owner or admin change node and credential type access for one team project, on top of the instance policy. A project policy can restrict any type that the instance allows, and allow a type that the instance sets to **Projects decide**. It can't allow a type that the instance restricts.

{% hint style="info" %}
**Preview status**

Node type policies and credential type policies are in Preview and may change in future releases. Avoid relying on them in production. Refer to [Understand feature availability](../../understand-feature-availability.md#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

{% hint style="info" %}
**Feature availability**

The project policy pages are available from n8n 3.7.0. n8n 3.4.1 to 3.5 have an earlier version of these pages, with fewer features. In n8n 3.6, use the [public API](set-a-policy-with-the-api.md) to set a project policy.
{% endhint %}

Only instance owners and admins can use these pages. A user with the **Admin** role in a project can set their own project's policy with the [public API](set-a-policy-with-the-api.md). Personal projects always follow the instance policy and can't have their own. Refer to [How instance and project policies combine](./#how-instance-and-project-policies-combine) for the full rules, and to [Set an instance policy in the UI](set-a-policy-in-the-ui.md) for the instance policy.

## Add a project policy

1. Go to **Instance settings** > **Policies**, and select **Configure** on **Node and credential policies**.
2. In the **Projects** section, select **Add project policy**.
3. In **Project**, choose a team project. The list shows only team projects that don't have a policy yet.
4. Select **Add policy**.

n8n opens the policy page of the project. The new policy follows the instance policy until you change something for the project. If every team project already has a policy, **Add project policy** is turned off.

The **Projects** section shows up to four team projects that have their own policy, most recently updated first. To see every team project, select **View all**.

## Allow or restrict a type in a project

To open the policy of a project, go to **Instance settings** > **Policies** > **Node and credential policies**, and select the project in the **Projects** section or on the **Project policies** page.

The policy page has a **Nodes** tab and a **Credentials** tab. Each tab lists the types in a table with these columns:

| Column | Shows |
|--------|-------|
| **Name** | The display name of the node or credential type. |
| **Access** | The access of the type in this project. |
| **Set by** | Which policy decides the access: **Instance**, **This project**, or **Locked by instance**. |
| **Uses**, **Workflows**, **Active workflows** | How many nodes in this project use the type, in how many workflows, and how many of those workflows are active. |

To change the access of a type, use the dropdown in the **Access** column. n8n saves the change at once. There's no **Save** button. To change many types at once, select their checkboxes and select **Restrict** or **Allow** in the bar that appears.

What you can choose depends on the instance policy:

- **Allowed** on the instance: choose **Allowed** or **Restricted**.
- **Projects decide** on the instance: choose **Allowed** to turn the type on for this project, or keep **Restricted by default**.
- **Restricted** on the instance: the row shows **Locked by instance**, and you can't change it or select it for a bulk change. Hover over the access to see why.

If a rule in the project policy allows a type that the instance restricts, the page shows a warning that the rule can't apply. This can happen when the project policy was set with the API, or when the instance policy changed later.

Select a row to open the access dialog of that type in this project.

### Review a change before you restrict a type in a project

When you restrict a type that workflows in this project use, n8n opens a review dialog before it saves the change. It works like the [review dialog on the instance policy page](set-a-policy-in-the-ui.md#review-a-change-before-you-restrict), but it counts only the uses in this project. Select **Restrict** to save the change, or **Cancel** to keep the old access.

## Delete a project policy

When you delete a project policy, n8n removes the project's node rules and credential rules. The project follows the instance policy again. You can't undo this.

To delete the policy from the project's policy page:

1. Go to **Instance settings** > **Policies** > **Node and credential policies**, and select the project.
2. Select **Policy actions**, then **Delete policy**.
3. In the confirmation dialog, select **Delete policy**.

To delete one or more policies from the **Project policies** page:

- For one project, select **Delete policy** in the row menu.
- For several projects, select their checkboxes and select **Delete**. Only projects with their own policy have a checkbox.

If another admin changed the policy after you opened the page, n8n doesn't delete it. It shows **The policy changed** and loads the current policy. Check the policy, then delete it again.

## See the policy of every project

The **Project policies** page lists the instance policy first, then every team project. To open it, go to **Instance settings** > **Policies** > **Node and credential policies**, and select **View all** in the **Projects** section. The table has these columns:

| Column | Shows |
|--------|-------|
| **Project** | The name of the team project and its number of members. |
| **Set by** | **Project policy** if the project has its own policy, or **Instance policy** if it follows the instance policy. |
| **Nodes**, **Credentials** | How many node types and credential types are allowed and restricted in the project. |
| **Updated** | When the project policy last changed. |

Use the search box to find a project, and the filter to show only projects with or without their own policy. To open a policy, select its row, or select **Edit policy** in the row menu.

### Check access to a node or credential in every project

To see where one node or credential type is available, search for it in **Check access to a node or credential**. n8n adds a column with the access of that type in each project. Below each value, it shows where the access comes from:

- **Locked by instance**: the instance policy restricts the type.
- **Set by this project**: a rule in the project policy decides.
- **From the instance**: the project follows the instance policy for this type.

The **Global instance policy** page shows the same information from the other side: its **Projects** column counts how many team projects restrict each type. Refer to [Find a node or credential type](set-a-policy-in-the-ui.md#find-a-node-or-credential-type).

## What builders in a project see

When a project policy restricts a node or credential type, builders in that project see it as restricted. They can't add it, publish a workflow that uses it, or run that workflow. Refer to [Node type policies](node-type-policies.md#what-users-see-when-a-node-is-blocked-in-the-editor) and [Credential type policies](credential-type-policies.md#what-users-see-when-a-credential-type-is-blocked) for what builders see in the editor.

Builders can contact an admin to ask for access. For a type that the project policy restricts, or that the instance leaves to projects, they see **Contact project admin**, and n8n lists the members with the **Admin** role in the project. If the project has no such member, n8n lists the instance owners and admins instead. Refer to [Ask an admin for access to a blocked type](./#ask-an-admin-for-access-to-a-blocked-type) for every case.

## Related resources

* [Node and credential policies](./)
* [Node type policies](node-type-policies.md)
* [Credential type policies](credential-type-policies.md)
* [Set an instance policy in the UI](set-a-policy-in-the-ui.md)
* [Set a policy with the API](set-a-policy-with-the-api.md)
* [Organize work in projects](../../manage-users-and-access/organize-work-in-projects/README.md)
