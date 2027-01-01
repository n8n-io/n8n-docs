---
contentType: howto
nodeTitle: Add and remove users
originalFilePath: user-management/manage-users.md
originalUrl: 'https://docs.n8n.io/user-management/manage-users'
url: 'https://docs.n8n.io/administer/manage-users-and-access/manage-users/add-and-remove-users'
layout:
  description:
    visible: false
---

# Add and remove users <a href="#manage-users" id="manage-users"></a>

Invite users to your n8n instance, resend pending invitations, and delete users you no longer need.

{% hint style="info" %}
**Feature availability**

User management, including adding and removing users, is available on:

- **n8n Cloud:** Starter, Pro, Enterprise
- **Self-hosted:** Community, Registered Community, Business, Enterprise
{% endhint %}

You must be an instance owner or instance admin to add and remove users. On Enterprise, custom instance roles with the **Members** > **Manage** permission can too.

The **Instance settings** > **Users** page shows all users, including ones with pending invitations.

If you use SAML or OIDC single sign-on on an Enterprise plan with SCIM enabled, your identity provider can create, update, and deactivate n8n users for you. See [Provision users with SCIM](../verify-user-identity/provision-users-with-scim.md).

## Invite a user <a href="#invite-a-user" id="invite-a-user"></a>

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/8qoOEjsLz4RnydVBogNy/" %}

## Resend an invitation to a pending user <a href="#resend-an-invitation-to-a-pending-user" id="resend-an-invitation-to-a-pending-user"></a>

Select the **Options menu** <img src="../../.gitbook/assets/three-dot-options-menu.png" alt="Options menu icon" data-size="line"> by the user, then select **Resend invite**.

## Delete a user <a href="#delete-a-user" id="delete-a-user"></a>

When you delete a user, n8n permanently deletes the [custom variables](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/code-in-n8n/define-custom-variables) in their personal space, even if you transfer their workflows. Before you transfer workflows, check which `$vars` keys they use and recreate any missing variables in the destination project.

1. Select the **Options menu** <img src="../../.gitbook/assets/three-dot-options-menu.png" alt="Options menu icon" data-size="line"> for the user you want to delete, then select **Delete user**.
2. Confirm you want to delete them.
3. If they're an active user, n8n asks what should happen to their data. Choose one of the following:
   * **Transfer their workflows, credentials, and data tables to another user or project**: n8n prompts you to choose the user or project to move the data to.
   * **Delete their workflows, credentials, and data tables**: n8n permanently deletes the data.

{% hint style="warning" %}
**Deleting a user with the API**

When you delete a user with the API (`DELETE /users/{userId}`), n8n permanently deletes their data unless you pass the `transferId` query parameter. Set `transferId` to the ID of the project to transfer data to. Refer to the [API reference](https://docs.n8n.io/connect/n8n-api/access-and-organization/users) for full, up-to-date information.
{% endhint %}

## Related resources

* [Manage users](./)
* [Set up user management](set-up-user-management.md)
* [Understand instance roles](../set-permissions-and-roles-rbac/understand-instance-roles.md)
