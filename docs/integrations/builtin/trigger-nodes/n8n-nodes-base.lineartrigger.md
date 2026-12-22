---
title: Linear Trigger node documentation
description: >-
  Learn how to use the Linear Trigger node in n8n. Follow technical
  documentation to integrate Linear Trigger node into your workflows.
contentType:
  - integration
  - reference
nodeTitle: Linear Trigger node documentation
originalFilePath: integrations/builtin/trigger-nodes/n8n-nodes-base.lineartrigger.md
originalUrl: >-
  https://docs.n8n.io/integrations/builtin/trigger-nodes/n8n-nodes-base.lineartrigger
url: >-
  https://docs.n8n.io/integrations/builtin/trigger-nodes/n8n-nodes-base.lineartrigger
layout:
  description:
    visible: false
---

# Linear Trigger node <a href="#linear-trigger-node" id="linear-trigger-node"></a>

[Linear](https://linear.app/) is a SaaS issue tracking tool.

{% hint style="info" %}
**Credentials**

Refer to the [Linear credentials documentation](../credentials/linear.md) for authentication information for this node.
{% endhint %}

{% hint style="info" %}
**Examples and templates**

For usage examples and templates to help you get started, refer to n8n's [Linear Trigger integrations](https://n8n.io/integrations/linear-trigger/) page.
{% endhint %}

## Events <a href="#events" id="events"></a>

- Attachment: Available from n8n 3.9.0.
- Comment Reaction
- Cycle
- Document: Available from n8n 3.9.0.
- Initiative: Available from n8n 3.9.0.
- Issue
- Issue Comment
- Issue Label
- Project

## Webhook signature verification <a href="#webhook-signature-verification" id="webhook-signature-verification"></a>

{% hint style="info" %}
**Feature availability**

Automatic signature verification in the Linear Trigger node is available from n8n 3.9.0. No n8n 2.x release includes it.
{% endhint %}

The Linear Trigger node checks that incoming requests come from Linear. When you publish the workflow, n8n gets the webhook's signing secret from Linear and stores it, so you don't need to set it up. The node rejects requests that fail the check with a `401` response.

If you published the workflow before you upgraded to n8n 3.9.0, unpublish it and publish it again to turn on automatic verification. Until then, the node uses the **Signing Secret** from your Linear credential. If that field is empty, the node doesn't check requests.
