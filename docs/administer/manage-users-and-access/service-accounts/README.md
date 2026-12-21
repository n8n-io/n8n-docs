---
description: Give integrations and scripts their own n8n identity with service accounts, so access doesn't depend on a personal user account.
status: preview
tags:
  - tag: preview
    primary: true
layout:
  description:
    visible: false
---

# Service accounts

A service account is an n8n identity for an integration or script, not for a person. It has its own role, project access, and credentials, so the integration keeps working when the person who set it up leaves.

{% hint style="info" %}
**Feature availability**

Service accounts are available on:

- **n8n Cloud:** All plans
- **Self-hosted:** All editions

Instance owners and instance admins manage service accounts. The Admin role is available on n8n Cloud Pro and Enterprise, and self-hosted Business and Enterprise. On other plans, only the instance owner can manage service accounts.

Calling the n8n API with a service account follows the [n8n API availability](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api).
{% endhint %}

{% hint style="info" %}
**Preview status**

Service accounts are in Preview and may change in future releases. Avoid relying on them in production. Refer to [Understand feature availability](../../understand-feature-availability.md#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

## When to use a service account

Use a service account when software, not a person, calls n8n. Examples are a deployment pipeline that publishes workflows, a script that reads execution data, or an AI client that connects to the n8n MCP server.

A personal API key belongs to the user who created it, so it stops working when that user is removed, and audit can't tell a person from a system. A service account belongs to the instance. Audit events name the service account and the secret it used, and the person who created or changed it.

Personal API keys keep working. Service accounts don't replace them.

## How a service account works

1. An instance owner or admin creates the service account and gives it an instance role.
2. The owner or admin generates a client secret. n8n shows the secret once.
3. The integration sends its client ID and client secret to the n8n token endpoint, using the OAuth 2.0 client credentials grant.
4. n8n returns an access token that is valid for one hour and for one target, such as the n8n API.
5. The integration sends the access token as a bearer token with each request. n8n checks the token and applies the service account's roles and project access.

Refer to [Authenticate with a service account](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/authenticate-with-a-service-account) for the requests.

## Where service accounts work

A service account can call:

- The [n8n API](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api) (public REST API).
- The [n8n MCP server](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/connect-to-n8n-mcp-server).

A service account can't sign in to the n8n editor, and it never holds an API key. Its only way in is an OAuth access token.

## Limitations

- A service account has the **Member** instance role or a custom instance role. It can't be an owner or an admin.
- Custom instance roles are available on Enterprise. A custom role can't include permissions to manage users, roles, API keys, service accounts, or sign-in settings.
- Each service account can have up to five active client secrets.
- Client secrets are the only credential type. Access tokens last one hour, and n8n doesn't issue refresh tokens. The integration requests a new token when the old one expires.
- The **Service accounts** tab lists service accounts that people create. Service accounts that n8n creates for agents don't appear there.
- n8n shows when each account and secret was last used. For a full history of logins and changes, use [log streaming](../../observe-and-log/stream-logs-to-external-systems.md).

## In this section

- [Create and manage service accounts](create-and-manage-service-accounts.md): create an account, choose its role, add it to projects, disable it, or delete it.
- [Manage client secrets](manage-client-secrets.md): generate, rotate, and revoke the secrets that an integration uses to sign in.
- [Secure and audit service accounts](secure-and-audit-service-accounts.md): limit access and track what service accounts do.

## Related resources

- [Manage users and access](../README.md)
- [Understand instance roles](../set-permissions-and-roles-rbac/understand-instance-roles.md)
- [Authenticate with a service account](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/authenticate-with-a-service-account)
