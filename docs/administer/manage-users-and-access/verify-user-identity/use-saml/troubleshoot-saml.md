---
title: Troubleshooting SAML SSO
description: A list of things to check if you encounter issues with SAML.
contentType: howto
nodeTitle: Troubleshoot SAML
originalFilePath: user-management/saml/troubleshooting.md
originalUrl: 'https://docs.n8n.io/user-management/saml/troubleshooting'
url: >-
  https://docs.n8n.io/administer/manage-users-and-access/verify-user-identity/use-saml/troubleshoot-saml
layout:
  description:
    visible: false
---

# Troubleshooting SAML SSO <a href="#troubleshooting-saml-sso" id="troubleshooting-saml-sso"></a>

Troubleshooting SAML SSO helps you find and fix problems when single sign-on (SSO) with SAML doesn't work in n8n.

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/9DXSTQsxYGisAV8xk6p4/" %}

If you get an error when testing your SAML setup, check the following:

* Does the app you created in your IdP support SAML?
* Did you enter the n8n redirect URL and entity ID in the correct fields in your IdP?
* Is the metadata XML correct? Check that the metadata you copied into n8n is formatted correctly.

For more support, use the [forum](https://community.n8n.io/), or contact your support representative if you have a paid support plan.

## Sign-in errors

When n8n rejects a SAML response, the error page shows an error code. The n8n log also shows the Entity ID URL and the ACS URL (the **Redirect URL**) that n8n expects. Compare these with the values in your IdP.

| Error code | Meaning | Fix |
| ---------- | ------- | --- |
| `ERR_AUDIENCE_MISMATCH` | The audience in the response isn't the n8n **Entity ID URL**. | Copy the **Entity ID URL** from **Instance settings** > **Authentication** > **Single sign-on (SSO)** into the IdP, for example **Audience URI** (Okta) or **Identifier** (Microsoft Entra). |
| `ERR_RECIPIENT_MISMATCH` | The destination or the recipient in the response isn't the n8n **Redirect URL**. | Copy the **Redirect URL** from **Instance settings** > **Authentication** > **Single sign-on (SSO)** into the IdP, for example **Single sign-on URL** (Okta) or **Reply URL** (Microsoft Entra). If Okta shows separate **Recipient URL** and **Destination URL** fields, put the **Redirect URL** in both. |
| `NO_SELECTED_CERTIFICATE` | The IdP metadata in n8n has no signing certificate. | Make sure the IdP metadata contains a signing certificate. Then load the updated metadata into **Instance settings** > **Authentication** > **Single sign-on (SSO)** and select **Save settings**. |
| `ERR_SUBJECT_UNCONFIRMED` | The response expired, or it has no valid subject confirmation. | Check the server clocks and the SAML settings of the n8n app in the IdP. |
| `ERR_INRESPONSETO_MISMATCH` | The request ID is only on the unsigned outer response. | Turn on response signing in the IdP. |
| `ERR_REPLAYED_ASSERTION` | The browser sent the same response twice. | Sign in again. |

If n8n shows the wrong domain in **Instance settings** > **Authentication** > **Single sign-on (SSO)**, set `N8N_EDITOR_BASE_URL` to the public URL of your n8n instance.

The instance owner can still sign in with email and password while you fix the problem.

## Users land in the same account after SAML login

n8n links each SAML identity to an n8n account by the `userPrincipalName` (`upn`) claim. If your IdP sends the same value for more than one person, they all sign in to the same account. Give each user a distinct value. See [Set up SAML](set-up-saml.md) for the attribute mapping.

n8n emits an `n8n.audit.user.login.emailConflict` audit event when a SAML login resolves to an existing user whose email differs from the asserted email. Stream it to catch this case. See [Log streaming](../../../observe-and-log/stream-logs-to-external-systems.md#events).

## Related resources

* [Use SAML](./)
* [Set up SAML](set-up-saml.md)
* [Okta Workforce Identity SAML setup](set-up-okta-workforce-identity-saml.md)
* [Azure AD SAML setup](set-up-azure-ad-saml.md)
* [Manage users with SAML](manage-users-with-saml.md)
