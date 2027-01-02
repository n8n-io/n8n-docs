---
description: Generate, rotate, and revoke the client secrets that a service account uses to sign in to n8n.
status: preview
layout:
  description:
    visible: false
---

# Manage client secrets

A client secret is the password of a service account. An integration sends it with the account's client ID to get an access token. You generate, rotate, and revoke secrets on the account's **Client secrets** tab.

{% hint style="info" %}
**Preview status**

Service accounts are in Preview and may change in future releases. Avoid relying on them in production. Refer to [Understand feature availability](../../understand-feature-availability.md#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

## Generate a client secret

To generate a client secret:

1. Go to **Instance settings** > **Users** > **Service accounts**.
2. Select the service account, then select the **Client secrets** tab.
3. Select **Generate client secret**.
4. Enter a **Name**, for example `Production releases`. Use a name that tells you which integration uses the secret.
5. Optional: set **Expiration**. n8n uses your local time zone. Leave it blank for a secret that doesn't expire.
6. Select **Generate secret**.
7. Copy the **Client secret** and store it in a secret manager.

{% hint style="warning" %}
**n8n shows the secret once**

n8n can't show a client secret again after you close the dialog. If you lose it, generate a new secret and revoke the old one.
{% endhint %}

The **Client secrets** tab also shows the **Client ID**. The client ID isn't secret. It isn't the same as the account ID. The integration needs both values.

## Secret limits and status

A service account can have up to five active client secrets. The tab shows how many are active, for example "2 of 5 active". To add a sixth secret, revoke one, or wait for one to expire.

Each secret has one of these statuses:

| Status | Meaning |
| --- | --- |
| **Active** | The secret can get new access tokens. |
| **Expired** | The expiration date has passed. The secret can't get new access tokens. |
| **Revoked** | An admin revoked the secret. This can't be undone. |

Revoked and expired secrets stay in the list. The list also shows who created each secret, when it was last used, and when it expires.

## Rotate a client secret

Rotate secrets on a schedule, and whenever someone who had access to a secret leaves. Because an account can have several active secrets, you can rotate without downtime:

1. Generate a new client secret.
2. Update the integration to use the new secret.
3. Check that the integration gets tokens. The **Last used** column of the new secret updates.
4. Revoke the old secret.

Set **Expiration** on new secrets, so that a forgotten secret stops working on its own.

## Revoke a client secret

To revoke a secret:

1. On the **Client secrets** tab, find the secret.
2. Select **Revoke**.
3. Confirm with **Revoke secret**.

n8n stops the secret at once. The integration can't get new tokens with it, and access tokens that it already got with that secret stop working. Other secrets of the account don't change.

An expired secret works differently. Expiry only blocks new logins. Access tokens that n8n issued before the expiry keep working until they expire, within one hour.

## Related resources

- [Service accounts](./)
- [Create and manage service accounts](create-and-manage-service-accounts.md)
- [Secure and audit service accounts](secure-and-audit-service-accounts.md)
