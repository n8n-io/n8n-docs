---
title: Autopilot node documentation
description: >-
  Learn how to use the Autopilot node in n8n. Follow technical documentation to
  integrate Autopilot node into your workflows.
contentType:
  - integration
  - reference
nodeTitle: Autopilot node documentation
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-base.autopilot.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.autopilot'
url: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.autopilot'
layout:
  description:
    visible: false
---

# Autopilot node <a href="#autopilot-node" id="autopilot-node"></a>

Use the Autopilot node to automate work in Autopilot, and integrate Autopilot with other applications. n8n has built-in support for a wide range of Autopilot features, including creating, deleting, and updating contacts, as well as adding contacts to a list.

On this page, you'll find a list of operations the Autopilot node supports and links to more resources.

{% hint style="warning" %}
**Autopilot branding change**

Autopilot has become Ortto. The Autopilot credentials and nodes are only compatible with Autopilot, not the new Ortto API.
{% endhint %}
{% hint style="info" %}
**Credentials**

Refer to [Autopilot credentials](../credentials/autopilot.md) for guidance on setting up authentication.
{% endhint %}

## Node versions

This page describes **node version 1.1**, the default for new **Autopilot** nodes.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [1.1](#node-version-1.1) | Default | n8n 2.47.6, n8n 2.48.3, and n8n 3.2.2 | Behavior changed | URL-encodes **Contact ID** as plain text without decoding URL-encoded characters. |
| 1 | Supported | n8n 0.111.0 | Not documented yet | Not documented yet |

For what each status means and how to move to a newer node version, refer to [Node versions](../node-versions.md).

### Choose a node version

* **New workflows**: use node version 1.1.
* **Existing workflows on node version 1**: parameters and outputs don't change. To use node version 1.1, add a new **Autopilot** node and set it up again. Check **Contact ID** in **Contact** > **Delete** and **Get**, **Contact Journey** > **Add**, and **Contact List** > **Add**, **Exist**, and **Remove**, and pass plain values instead of URL-encoded values.

## Operations <a href="#operations" id="operations"></a>

* Contact
    * Create/Update a contact
    * Delete a contact
    * Get a contact
    * Get all contacts
* Contact Journey
    * Add contact to list
* Contact List
    * Add contact to list
    * Check if contact is on list
    * Get all contacts on list
    * Remove a contact from a list
* List
    * Create a list
    * Get all lists

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>


[Browse Autopilot node documentation integration templates](https://n8n.io/integrations/autopilot) or [search all templates](https://n8n.io/workflows/)

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. Each **Upgrade from** note says what to check in the new node when you [move to a newer node version](../node-versions.md#move-to-a-newer-node-version).

Earlier node versions aren't documented yet.

### Node version 1.1

Available from n8n 2.47.6, n8n 2.48.3, and n8n 3.2.2. Default for new nodes.

* **Behavior changed**: the node URL-encodes **Contact ID** as plain text in **Contact** > **Delete**, **Contact** > **Get**, **Contact Journey** > **Add**, and **Contact List** > **Add**, **Exist**, and **Remove**. Node version 1 decodes URL-encoded characters before encoding, so it doesn't encode a URL-encoded value twice. Node version 1.1 encodes `%` characters again if you pass a URL-encoded value. Pass the plain contact ID or email address instead.

**Upgrade from node version 1**: check **Contact ID** in **Contact** > **Delete** and **Get**, **Contact Journey** > **Add**, and **Contact List** > **Add**, **Exist**, and **Remove**. If a workflow passes a URL-encoded ID or email address, pass the plain value instead.

