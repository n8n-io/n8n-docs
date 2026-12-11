---
description: >-
  Manage instance-wide security policies including MFA enforcement and personal
  space controls.
contentType: howto
nodeTitle: Manage security policies
originalFilePath: security-settings.md
originalUrl: 'https://docs.n8n.io/security-settings'
url: >-
  https://docs.n8n.io/deploy/host-n8n/configure-n8n/security/manage-security-policies
layout:
  description:
    visible: false
---

# Security settings <a href="#security-settings" id="security-settings"></a>

{% hint style="info" %}
**Feature availability**

Security settings are available on:

- **n8n Cloud:** Enterprise
- **Self-hosted:** Business, Enterprise

Some settings require specific license features. Settings that aren't available on your plan display an **Upgrade** badge.
{% endhint %}

Security settings let you manage instance-wide security policies. You can enforce two-factor authentication for all users and control what users can do in their personal spaces.

To access security settings, navigate to **Instance settings** > **Policies**.

## Enforce two-factor authentication <a href="#enforce-two-factor-authentication" id="enforce-two-factor-authentication"></a>

{% hint style="info" %}
**Feature availability**

Enforcing two-factor authentication is available on:

- **n8n Cloud:** Enterprise
- **Self-hosted:** Enterprise
{% endhint %}

You can require all users on your instance to set up two-factor authentication (2FA) when they sign in with email and password.

{% hint style="info" %}
**Applies to email and password logins only**

2FA enforcement applies to users authenticating with email and password. Users signing in through SSO (SAML or OIDC) aren't affected by this setting.
{% endhint %}

To enforce 2FA:

1. Navigate to **Instance settings** > **Policies**.
2. In the **Enforce two-factor authentication** section, toggle the switch on.

When you enable this setting:

- All users must set up 2FA before they can continue using the instance.
- Users who haven't configured 2FA yet are prompted to do so on their next sign-in.

To stop enforcing 2FA, toggle the switch off. Users who already set up 2FA keep it enabled but new users are no longer required to configure it.

Refer to [Two-factor authentication](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/manage-users-and-access/verify-user-identity/require-two-factor-auth) for more information on how individual users can set up 2FA.

## Personal space policies <a href="#personal-space-policies" id="personal-space-policies"></a>

Personal space policies let instance admins control whether users can share and publish workflows and credentials from their personal spaces.

### Sharing workflows and credentials <a href="#sharing-workflows-and-credentials" id="sharing-workflows-and-credentials"></a>

Controls whether users can share workflows and credentials from their personal space with other users or projects.

To manage sharing:

1. Navigate to **Instance settings** > **Policies**.
2. In the **Personal Space** section, find **Sharing workflows and credentials**.
3. Toggle the switch to enable or disable sharing.

When you disable sharing:

- Existing shares remain in place. The setting only affects new sharing actions.
- The number of currently shared workflows and credentials is displayed below the toggle.

### Publishing workflows <a href="#publishing-workflows" id="publishing-workflows"></a>

Controls whether users can publish workflows from their personal space to make them available for execution. The same setting controls publishing [agents](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-and-manage-agents#publish-an-agent) from a personal space.

To manage publishing:

1. Navigate to **Instance settings** > **Policies**.
2. In the **Personal Space** section, find **Publishing workflows**.
3. Toggle the switch to enable or disable publishing.

When you disable publishing:

- Currently published workflows remain published. The setting only affects new publish actions.
- The number of currently published personal workflows is displayed below the toggle.

## Workflow reviews <a href="#workflow-reviews" id="workflow-reviews"></a>

{% hint style="info" %}
**Preview status**

Workflow reviews are in Preview and may change before general availability. Avoid relying on them in production workflows.
{% endhint %}

{% hint style="info" %}
**Feature availability**

Workflow reviews are available on:

- **n8n Cloud:** Enterprise
- **Self-hosted:** Enterprise

Workflow reviews are available from n8n 2.37.0.
{% endhint %}

With workflow reviews, teams can submit a workflow version for approval before publishing. Instance admins enable the feature for the whole instance, and can require reviews for every team project or for single projects.

To enable workflow reviews:

1. Navigate to **Instance settings** > **Policies**.
2. In the **Reviews** section, turn on **Enable publish reviews**.

To require an approved review before every publish in team projects, set **Require approval** to **Always required**. To require reviews for single projects, select **View all** and set each project to **Required**. Project admins can't relax a requirement that the instance sets.

When the setting is off, users can't create or manage reviews. Turning the feature off also lifts the publish block for workflows that still have an open review. For how to submit, approve, and publish after you enable the feature, refer to [Workflow reviews](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/manage-workflows/workflow-reviews).

## Enforce execution data redaction <a href="#enforce-execution-data-redaction" id="enforce-execution-data-redaction"></a>

You can enforce [execution data redaction](redact-execution-data.md) for all workflows on the instance. Enforcement sets an instance-wide minimum redaction policy that individual workflow settings can't weaken.

{% hint style="info" %}
**Feature availability**

Data redaction enforcement is available on:

- **n8n Cloud:** Enterprise
- **Self-hosted:** Enterprise

Available from n8n 2.26.0.
{% endhint %}

To enforce data redaction:

1. Navigate to **Instance settings** > **Policies**.
2. In the **Data redaction** section, toggle **Enforce data redaction** on.
3. Under **Redact executions**, select the enforcement scope:
	- **Production executions (Recommended)**: n8n redacts data from production executions in all workflows.
	- **Manual and production executions**: n8n redacts data from both manual and production executions in all workflows.
4. Confirm your choice in the dialog.

When you enable enforcement:

- n8n redacts execution data for all workflows within the selected scope, including workflows that don't have redaction enabled in their own settings.
- Users can't set workflow-level redaction settings weaker than the enforced scope. Workflows can still opt into stricter redaction, for example redacting manual executions when only production enforcement is active.
- New workflows start with the enforced scope as their redaction policy.

Redaction enforcement requires an Enterprise license with the data redaction feature. For details on what redaction covers, revealing data, and permissions, refer to [Execution data redaction](redact-execution-data.md).

## Control which nodes and credentials users can use

{% hint style="info" %}
**Preview status**

Node and credential policies are in Preview and may change in future releases. Avoid relying on them in production.
{% endhint %}

On Enterprise plans, you can block nodes and credential types for the whole instance or for one project. Go to **Settings** > **Policies**, then select **Node and credential policies** under **Access control**. Refer to [Node and credential policies](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/manage-users-and-access/control-node-availability).

## Configure security policy with environment variables <a href="#configure-security-policy-with-environment-variables" id="configure-security-policy-with-environment-variables"></a>

You can also manage security policy settings from environment variables instead of through the UI. This option is available from n8n 2.18.0. Set `N8N_SECURITY_POLICY_MANAGED_BY_ENV` to `true` and provide the variables below. See [Manage instance settings using environment variables](../manage-settings-using-environment-variables.md) for how the activation pattern works.

When `N8N_SECURITY_POLICY_MANAGED_BY_ENV` is `true`, the **Enforce two-factor authentication**, **Personal Space**, and **Data redaction** controls on this page become read-only.

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/xVIddGVtWAPFZlRYTrwL/" %}

## Related resources

* [Security](../security.md)
