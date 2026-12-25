---
description: Create a service account, choose its instance role, add it to projects, and disable or delete it.
status: preview
layout:
  description:
    visible: false
---

# Create and manage service accounts

Instance owners and instance admins create service accounts on the **Service accounts** tab, then manage their role, project access, and status.

{% hint style="info" %}
**Preview status**

Service accounts are in Preview and may change in future releases. Avoid relying on them in production. Refer to [Understand feature availability](../../understand-feature-availability.md#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

## Create a service account

To create a service account:

1. Go to **Instance settings** > **Users**.
2. Select the **Service accounts** tab.
3. Select **Create service account**.
4. Enter a **Name**, up to 128 characters. The name appears in the user interface and in audit events.
5. Optional: enter a **Description**, up to 512 characters. For example, which system runs the integration.
6. Choose an **Instance role**. Refer to [Choose an instance role](#choose-an-instance-role).
7. Select **Create service account**.

n8n opens the new account on the **Client secrets** tab. The account can't sign in until you [generate a client secret](manage-client-secrets.md).

## Choose an instance role

A service account has one instance role. The role sets what the account can do across the instance, before project access applies.

- **Member**: the default. The account can only reach projects that you add it to, and its own personal project.
- **Custom roles**: roles that you create on Enterprise. They appear under **Custom roles** in the role list.

A service account can't have the **Owner** or **Admin** role. n8n also refuses a custom role that includes permissions to manage users, roles, API keys, service accounts, or sign-in settings such as SAML and LDAP. The error message lists the permissions that aren't allowed. Refer to [Custom instance roles](../set-permissions-and-roles-rbac/create-custom-instance-roles.md#custom-roles-for-service-accounts) to build a role that works.

To change the role, open the account, select the **Identity** tab, change **Instance role**, and save.

## Edit a service account

To change the name, description, or instance role:

1. Go to **Instance settings** > **Users** > **Service accounts**.
2. Select the account to open it.
3. On the **Identity** tab, change the fields and save.

The **Identity** tab also shows the **Account ID**, who created the account, and when.

## Add a service account to a project

A service account reaches workflows, credentials, and data in a project only when it's a member of that project. Add it the same way you add a user.

1. Open the project and select **Project settings**.
2. Under **Project members**, search for the service account by name. Service accounts are labeled **Service account**.
3. Select it, then check the [project role](../set-permissions-and-roles-rbac/understand-project-roles.md) and change it if needed.
4. Select **Save**.

Only instance owners and instance admins can add service accounts to a project. The project role limits what the account can do in that project. Give it the lowest role that the integration needs.

The **Service accounts** list shows each account's projects in the **Projects** column.

## Disable and enable a service account

Disabling a service account stops it at once. New logins fail, and requests with access tokens that n8n already issued fail too. The account's client secrets stay in place.

1. Go to **Instance settings** > **Users** > **Service accounts**.
2. Open the actions menu for the account and select **Disable**.
3. Confirm with **Disable account**.

To start the account again, select **Enable** in the same menu. Access tokens that n8n issued before you disabled the account work again after you enable it, until they expire. Tokens last one hour at most.

You can generate a client secret for a disabled account, so you can prepare an integration before you enable it.

## Delete a service account

Deleting a service account is permanent.

1. Go to **Instance settings** > **Users** > **Service accounts**.
2. Open the actions menu for the account and select **Delete**.
3. Confirm with **Delete account**.

n8n deletes the account, its client secrets, and its project memberships. n8n also deletes the account's personal project, including the workflows and credentials in it. Team projects keep their resources.

## Related resources

- [Service accounts](./)
- [Manage client secrets](manage-client-secrets.md)
- [Secure and audit service accounts](secure-and-audit-service-accounts.md)
