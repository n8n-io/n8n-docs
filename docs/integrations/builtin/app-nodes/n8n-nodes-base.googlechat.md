---
title: Google Chat node documentation
description: >-
  Learn how to use the Google Chat node in n8n. Follow technical documentation
  to integrate Google Chat node into your workflows.
contentType:
  - integration
  - reference
priority: medium
nodeTitle: Google Chat node documentation
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-base.googlechat.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.googlechat'
url: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.googlechat'
layout:
  description:
    visible: false
---

# Google Chat node <a href="#google-chat-node" id="google-chat-node"></a>

Use the Google Chat node to automate work in Google Chat, and integrate Google Chat with other applications. n8n has built-in support for a wide range of Google Chat features, including getting membership and spaces, as well as creating and deleting messages. 

On this page, you'll find a list of operations the Google Chat node supports and links to more resources.

{% hint style="info" %}
**Credentials**

Refer to [Google credentials](../credentials/google/README.md) for guidance on setting up authentication.
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/6vuTxJwns2nA8U7V56ij/" %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/sYWM3IB0LEL4RkPx8ndF/" %}

## Node versions

This page describes **node version 1.1**, the default for new **Google Chat** nodes.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [1.1](#node-version-1.1) | Default | n8n 3.7.0 | Breaking, Output changed, Behavior changed, Added, Removed, Renamed | Custom forms add **Custom Field Name** and remove the **Multiple Choice** dropdown option. |
| 1 | Supported | n8n 0.164.0 | Not documented yet | Not documented yet |

For what each status means and how to move to a newer node version, refer to [Node versions](../node-versions.md).

### Choose a node version

* **New workflows**: use node version 1.1.
* **Existing workflows on node version 1**: node version 1.1 has a **Breaking** change. Add a new **Google Chat** node and set it up again. In the custom form of the **Send and Wait for Response** operation, the **Multiple Choice** option of **Dropdown** elements no longer exists, so use a **Checkboxes** element instead. A **Custom Field Name** changes where the answer appears in the output.

## Operations <a href="#operations" id="operations"></a>

* Member
    * Get a membership
    * Get all memberships in a space
* Message
    * Create a message
    * Delete a message
    * Get a message
	* Send and Wait for Response
    * Update a message
* Space
    * Get a space
    * Get all spaces the caller is a member of

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/c0Jp2CWNEFSR2IfIVdlL/" %}

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>


[Browse Google Chat node documentation integration templates](https://n8n.io/integrations/google-chat) or [search all templates](https://n8n.io/workflows/)

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. Each **Upgrade from** note says what to check in the new node when you [move to a newer node version](../node-versions.md#move-to-a-newer-node-version).

Earlier node versions aren't documented yet.

### Node version 1.1

Available from n8n 3.7.0. Default for new nodes.

These changes apply to the **Send and Wait for Response** operation with **Response Type** set to **Custom Form**.

* **Breaking**: a **Dropdown** element with **Multiple Choice** turned on doesn't carry over. Rebuild it as a **Checkboxes** element.
* **Output changed**: when a form element has a **Custom Field Name**, the node returns its answer in `data` under that name instead of under the **Label**.
* **Behavior changed**: each form element shows only its required settings and the settings you set. To add another setting, select **Add Attributes**.
* **Added**: **Custom Field Name** for every form element type except **Custom HTML**. It sets the name of the field, used in input attributes and referenced by the workflow.
* **Removed**: the **Multiple Choice** option of **Dropdown** elements. To let users select several options, use a **Checkboxes** element.
* **Renamed**: **Field Name** becomes **Label**. For a **Hidden Field** element, **Field Name** becomes **Custom Field Name**.

**Upgrade from node version 1**: set up each custom form element again in the new node. Replace a **Dropdown** element that has **Multiple Choice** turned on with a **Checkboxes** element. If you set a **Custom Field Name**, update the expressions in later nodes that read that answer.
