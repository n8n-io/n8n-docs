---
description: User management best practices.
contentType: explanation
nodeTitle: Follow best practices
originalFilePath: user-management/best-practices.md
originalUrl: 'https://docs.n8n.io/user-management/best-practices'
url: 'https://docs.n8n.io/administer/manage-users-and-access/follow-best-practices'
layout:
  description:
    visible: false
---

# Best practices for user management <a href="#best-practices-for-user-management" id="best-practices-for-user-management"></a>

This page contains advice on best practices relating to user management in n8n.

## All platforms <a href="#all-platforms" id="all-platforms"></a>

* n8n recommends that owners create a member-level account for themselves. Owners can see all workflows, but there is no way to see who created a particular workflow, so there is a risk of overriding other people's work if you build and edit workflows as an owner.
* Users must be careful not to edit the same workflow simultaneously. It's possible to do it, but the users will overwrite each other's changes.
* To move workflows between accounts, export the workflow as JSON, then import it to the new account. Note that this action loses the workflow history.
* Webhook paths must be unique across the entire instance. This means each webhook path must be unique for all workflows and all users. By default, n8n generates a long random value for the webhook path, but users can edit this to their own custom path. If two users set the same path value:
    * The path works for the first workflow that's run or published.
    * Other workflows will error if they try to run with the same path.

## Use service accounts for integrations

Don't run integrations and scripts under a person's account or API key. Create a [service account](service-accounts/README.md) for each integration, give it the lowest role it needs, and rotate its secrets. Refer to [Secure and audit service accounts](service-accounts/secure-and-audit-service-accounts.md).

## Name workflows consistently

n8n doesn't enforce workflow names. When several teams or customers share an instance, agree on a naming pattern and document it in your team guidelines. A consistent pattern helps you find workflows and see who owns them across projects.

For example, name each workflow with its team or customer, its function, and its version:

```
<team-or-customer> - <function> - <version>
Customer A - Invoice processing - v2
Shared - Email notification template - v1
```

## Self-hosted <a href="#self-hosted" id="self-hosted"></a>

If you run n8n behind a reverse proxy, set the following environment variables so that n8n generates emails with the correct URL:

* `N8N_HOST`
* `N8N_PORT`
* `N8N_PROTOCOL`
* `N8N_EDITOR_BASE_URL`  

More information on these variables is available in [Environment variables](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/basic-configuration/use-environment-variables).

## Related resources

* [Manage users and access](./)
* [Set up user management](manage-users/set-up-user-management.md)
* [Add and remove users](manage-users/add-and-remove-users.md)
* [Understand instance roles](set-permissions-and-roles-rbac/understand-instance-roles.md)
* [Set permissions and roles (RBAC)](set-permissions-and-roles-rbac/README.md)
* [Verify user identity](verify-user-identity/README.md)

