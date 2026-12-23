---
description: How to enable 2FA for your n8n account
contentType: howto
nodeTitle: Require two-factor auth
originalFilePath: user-management/two-factor-auth.md
originalUrl: 'https://docs.n8n.io/user-management/two-factor-auth'
url: >-
  https://docs.n8n.io/administer/manage-users-and-access/verify-user-identity/require-two-factor-auth
layout:
  description:
    visible: false
---

# Two-factor authentication (2FA) <a href="#two-factor-authentication-2fa" id="two-factor-authentication-2fa"></a>

Two-factor authentication (2FA) adds a second authentication method on top of username and password. This increases account security. n8n supports 2FA using an authenticator app.

## Enable 2FA <a href="#enable-2fa" id="enable-2fa"></a>

You need an authenticator app on your phone.

To enable 2FA in n8n:

1. Select your name or avatar at the bottom of the left menu, then select **Personal settings**.
2. Select **Enable 2FA**. n8n opens a modal with a QR code.
3. Scan the QR code in your authenticator app.
4. Enter the code from your app in **Code from authenticator app**.
5. Select **Continue**. n8n displays recovery codes.
6. Save the recovery codes. You need these to regain access to your account if you lose your authenticator.

## Turn off or change your 2FA

To turn off 2FA, you must prove you still have your second factor. n8n doesn't accept your password alone.

1. Select your name or avatar at the bottom of the left menu, then select **Personal settings**.
2. Select **Disable 2FA**.
3. Enter a code from your authenticator app, or select **Enter a recovery code** and enter one of your recovery codes.

Turning off 2FA deletes your 2FA secret and recovery codes, and signs you out of your other sessions.

n8n has no separate option to move 2FA to a new authenticator app. To change it, turn off 2FA as described above, then [enable 2FA](#enable-2fa) again and scan the new QR code. n8n generates new recovery codes each time you enable 2FA.

If your instance [enforces 2FA](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/security/manage-security-policies#enforce-two-factor-authentication), you can still turn off 2FA, but you must set it up again before you can keep using n8n.

When a user turns off 2FA in n8n, n8n emits the `n8n.audit.user.mfa.disabled` audit event. On Enterprise plans, you can send this event to a SIEM with [log streaming](../../observe-and-log/stream-logs-to-external-systems.md). The `n8n mfa:disable` command described below changes the user's record directly and doesn't emit this event.

### Reset 2FA for a user who lost their authenticator

If a user loses both their authenticator app and their recovery codes, they can't turn off 2FA themselves. On self-hosted instances, an administrator with server access can turn it off with the `n8n mfa:disable --email=<user-email>` command. Refer to [CLI commands](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/use-the-command-line) for details. On n8n Cloud, contact n8n support.

## Enforce MFA through your identity provider

n8n's own 2FA and its 2FA enforcement apply to users who sign in with a password, including [LDAP](connect-ldap.md) users. They don't apply to users who sign in with SAML or OIDC single sign-on. To manage MFA centrally, set up [SAML](use-saml/README.md) or [OIDC](use-oidc/README.md) single sign-on with an identity provider such as Microsoft Entra ID or Okta. Enforce MFA in your identity provider, for example with an Entra ID Conditional Access policy. Your identity provider's rules decide how users register, change, or reset their MFA methods. They also decide how users must verify their identity before they make those changes.

When you turn on SAML or OIDC, n8n turns off password sign-in for everyone except the instance owner and users with **Allow Manual Login**. Those accounts still sign in with email and password, so protect them with n8n's own 2FA. On Enterprise plans, you can [enforce 2FA](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/security/manage-security-policies#enforce-two-factor-authentication) to require it.

## Disable 2FA for your instance <a href="#disable-2fa-for-your-instance" id="disable-2fa-for-your-instance"></a>

Self-hosted users can configure their n8n instance to disable 2FA for all users by setting `N8N_MFA_ENABLED` to false. Note that n8n ignores this if existing users have 2FA enabled. Refer to [Configuration methods](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/basic-configuration) for more information on configuring your n8n instance with environment variables.

## Related resources

* [Verify user identity](./)
* [Connect LDAP](connect-ldap.md)
* [Use SAML](use-saml/README.md)
* [Use OIDC](use-oidc/README.md)
* [Provision users with SCIM](provision-users-with-scim.md)
