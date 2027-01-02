---
description: Limit what service accounts can do, rotate their secrets, and track their activity with audit events.
status: preview
layout:
  description:
    visible: false
---

# Secure and audit service accounts

Give each service account the least access its integration needs, rotate its secrets, and stream its audit events to your logging tools.

{% hint style="info" %}
**Preview status**

Service accounts are in Preview and may change in future releases. Avoid relying on them in production. Refer to [Understand feature availability](../../understand-feature-availability.md#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

## Limit what a service account can do

- **One account for each integration.** Don't share a service account between systems. When one integration is compromised, you can disable one account.
- **Start with the Member role.** Use a custom instance role only when the integration needs a permission that Member doesn't have. Refer to [Custom roles for service accounts](../set-permissions-and-roles-rbac/create-custom-instance-roles.md#custom-roles-for-service-accounts).
- **Add the account only to the projects it needs.** Choose the lowest [project role](../set-permissions-and-roles-rbac/understand-project-roles.md) that works.
- **Ask for narrow tokens.** In the token request, name only the target the integration calls, and the scopes it needs. Refer to [Authenticate with a service account](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/authenticate-with-a-service-account).

A token is valid for one target only. A token for the n8n API doesn't work at the n8n MCP server.

## Rotate and expire secrets

- Set an expiration date when you generate a secret.
- Rotate each secret on a schedule. Refer to [Rotate a client secret](manage-client-secrets.md#rotate-a-client-secret).
- Store secrets in a secret manager, not in workflows, source code, or chat.
- Revoke a secret as soon as you suspect that it leaked.

## Stop a service account

To stop an integration, disable its service account. n8n stops new logins and rejects access tokens that it already issued. To stop one secret and keep the account, revoke the secret. Refer to [Disable and enable a service account](create-and-manage-service-accounts.md#disable-and-enable-a-service-account) and [Revoke a client secret](manage-client-secrets.md#revoke-a-client-secret).

## Audit service account activity

n8n sends audit events for service accounts to [log streaming](../../observe-and-log/stream-logs-to-external-systems.md). Log streaming is available on Enterprise. The **Service accounts** tab and the **Client secrets** tab also show when an account or secret was last used.

Events about changes include the person who made the change: their user ID, email address, name, and instance role. Login events have no person, because the integration signs in on its own.

| Event | Fires when |
| --- | --- |
| `n8n.audit.service-account.created` | Someone creates a service account. Includes the role and the client ID. |
| `n8n.audit.service-account.updated` | Someone changes the name, description, or role. Lists the changed fields, and the previous name or role. |
| `n8n.audit.service-account.disabled` | Someone disables a service account. |
| `n8n.audit.service-account.enabled` | Someone enables a service account. |
| `n8n.audit.service-account.deleted` | Someone deletes a service account. |
| `n8n.audit.service-account.credential.created` | Someone generates a client secret. Says whether the secret has an expiration date. |
| `n8n.audit.service-account.credential.revoked` | Someone revokes a client secret. |
| `n8n.audit.service-account.login.succeeded` | A service account gets an access token. Includes the client ID, the secret ID, the target, the scopes, and the IP address. |
| `n8n.audit.service-account.login.failed` | A login fails. Includes the client ID, the reason, and the IP address. |

The `reason` of a failed login is one of:

| Reason | Meaning |
| --- | --- |
| `wrong-secret` | The secret doesn't match any secret of the account. |
| `credential-revoked` | The secret was revoked. |
| `credential-expired` | The secret expired. |
| `account-disabled` | The service account is disabled. |
| `invalid-target` | The request named a target that isn't an n8n resource. |
| `invalid-scope` | The request asked for a scope that the target doesn't offer. |
| `grant-not-allowed` | The client isn't allowed to use the client credentials grant. |

The response to the integration is the same for the first four reasons, so it can't be used to tell them apart. Only the audit event names the reason.

## Rate limits

n8n limits requests to the token endpoint. For a service account, the limit counts per IP address and client ID, so service accounts behind one address don't share a limit. The default is 20 requests per 5 minutes. Self-hosted instances can change it with `N8N_OAUTH_SERVER_TOKEN_RATE_LIMIT`. Because a token lasts one hour, an integration should reuse its token until it expires.

## Related resources

- [Service accounts](./)
- [Create and manage service accounts](create-and-manage-service-accounts.md)
- [Manage client secrets](manage-client-secrets.md)
