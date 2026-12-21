---
description: Secure, manage, and operate your n8n instance.
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---

# Administer

Administer n8n by controlling access, securing credentials, managing changes, and monitoring activity.

This section helps you run n8n securely and reliably as usage grows.

{% hint style="info" %}
Enterprise teams often spend more time in this section. For a guided path through Enterprise setup, see the [Enterprise Hub](https://app.gitbook.com/s/CxSeOtVxqqhfxMSac0AV/enterprise-hub). SSO, directory integration, change control, and centralized logging become more important at scale. Many features covered here, including user management basics, credential security, and operational monitoring, are also useful outside Enterprise.
{% endhint %}

Before you plan an upgrade or check whether a feature applies to your instance, see [Understand feature availability](understand-feature-availability.md).
The page explains Preview, GA, deprecated, and removed status, Enterprise readiness, n8n versioning, and plan and platform limits.

### A typical administration workflow

{% stepper %}
{% step %}
### Control access

Decide who can sign in, what they can do, and how you organize work. Start with [Manage users and access](manage-users-and-access/README.md).
{% endstep %}

{% step %}
### Protect secrets

Store and share credentials safely. Use [Manage credentials](manage-credentials/README.md) to reduce secret sprawl.
{% endstep %}

{% step %}
### Move changes safely

Use Git-backed workflows to promote changes between environments. See [Use source control and environments](use-source-control-and-environments/README.md).
{% endstep %}

{% step %}
### Monitor activity

Track usage and send signals to your logging tools. Use [Observe and log](observe-and-log/README.md) to improve visibility.
{% endstep %}
{% endstepper %}

## In this section

* [Understand feature availability](understand-feature-availability.md): what Preview, GA, deprecated, and removed mean, how n8n versioning works, and how plan and platform limits apply.
* [Manage users and access](manage-users-and-access/README.md): control who can sign in, what they can do, and how you organize work in projects.
* [Set policies and limits](policies-and-limits/README.md): control access to node and credential types and limit workflow executions.
* [Environments](environments/README.md): move workflows and what they use from development to production.
* [Environments (Classic)](use-source-control-and-environments/README.md): use Git-backed source control to move work between n8n instances.
* [Manage credentials](manage-credentials/README.md): store and share the authentication details your workflows need without spreading secrets.
* [Observe and log](observe-and-log/README.md): track usage across your instance and send events to your own logging tools.
