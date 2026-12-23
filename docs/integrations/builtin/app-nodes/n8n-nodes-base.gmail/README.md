---
title: Gmail node documentation
contentType:
  - integration
  - reference
priority: high
nodeTitle: n8n-nodes-base.gmail
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-base.gmail/index.md
originalUrl: https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.gmail
url: https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.gmail
description: >-
  Learn how to use the Gmail node in n8n. Follow technical documentation to
  integrate Gmail node into your workflows.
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
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---

# Gmail

Use the Gmail node to automate work in Gmail, and integrate Gmail with other applications. n8n has built-in support for a wide range of Gmail features, including creating, updating, deleting, and getting drafts, messages, labels, and threads.

On this page, you'll find a list of operations the Gmail node supports and links to more resources.

{% hint style="info" %}
**Credentials**

Refer to [Google credentials](../../credentials/google/README.md) for guidance on setting up authentication.
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/6vuTxJwns2nA8U7V56ij/" %}

## Node versions

This page describes **node version 2.3**, the default for new **Gmail** nodes.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [2.3](#node-version-2.3) | Default | n8n 3.7.0 | Breaking, Output changed, Behavior changed, Added, Removed, Renamed | Custom forms add **Custom Field Name** and remove the **Multiple Choice** dropdown option. |
| 2.2 | Supported | n8n 1.123.0 | Not documented yet | Not documented yet |
| 2.1 | Supported | n8n 1.10.0 | Not documented yet | Not documented yet |
| 2 | Supported | n8n 0.194.0 | Not documented yet | Not documented yet |
| 1 | Supported | n8n 0.78.0 | Not documented yet | Not documented yet |

For what each status means and how to move to a newer node version, refer to [Node versions](../../node-versions.md).

### Choose a node version

* **New workflows**: use node version 2.3.
* **Existing workflows on node version 2.2**: node version 2.3 has a **Breaking** change. Add a new **Gmail** node and set it up again. In the custom form of the **Send and Wait for Response** operation, the **Multiple Choice** option of **Dropdown** elements no longer exists, so use a **Checkboxes** element instead. A **Custom Field Name** changes where the answer appears in the output.
* **Existing workflows on node versions 2.1, 2 and 1**: to use node version 2.3, add a new **Gmail** node and set it up again. This page doesn't list the changes up to node version 2.2, so check every parameter of the new node.

## Operations <a href="#operations" id="operations"></a>

* **Draft**
  * [**Create**](draft-operations.md#create-a-draft) a draft
  * [**Delete**](draft-operations.md#delete-a-draft) a draft
  * [**Get**](draft-operations.md#get-a-draft) a draft
  * [**Get Many**](draft-operations.md#get-many-drafts) drafts
* **Label**
  * [**Create**](label-operations.md#create-a-label) a label
  * [**Delete**](label-operations.md#delete-a-label) a label
  * [**Get**](label-operations.md#get-a-label) a label
  * [**Get Many**](label-operations.md#get-many-labels) labels
* **Message**
  * [**Add Label**](message-operations.md#add-label-to-a-message) to a message
  * [**Delete**](message-operations.md#delete-a-message) a message
  * [**Get**](message-operations.md#get-a-message) a message
  * [**Get Many**](message-operations.md#get-many-messages) messages
  * [**Mark as Read**](message-operations.md#mark-as-read)
  * [**Mark as Unread**](message-operations.md#mark-as-unread)
  * [**Remove Label**](message-operations.md#remove-label-from-a-message) from a message
  * [**Reply**](message-operations.md#reply-to-a-message) to a message
  * [**Send**](message-operations.md#send-a-message) a message
* **Thread**
  * [**Add Label**](thread-operations.md#add-label-to-a-thread) to a thread
  * [**Delete**](thread-operations.md#delete-a-thread) a thread
  * [**Get**](thread-operations.md#get-a-thread) a thread
  * [**Get Many**](thread-operations.md#get-many-threads) threads
  * [**Remove Label**](thread-operations.md#remove-label-from-a-thread) from thread
  * [**Reply**](thread-operations.md#reply-to-a-message) to a message
  * [**Trash**](thread-operations.md#trash-a-thread) a thread
  * [**Untrash**](thread-operations.md#untrash-a-thread) a thread

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>

[Browse Gmail integration templates](https://n8n.io/integrations/gmail) or [search all templates](https://n8n.io/workflows/)

## Related resources <a href="#related-resources" id="related-resources"></a>

Refer to Google's [Gmail API documentation](https://developers.google.com/gmail/api) for detailed information about the API that this node integrates with.

n8n provides a trigger node for Gmail. See the [Gmail Trigger node docs](../../trigger-nodes/n8n-nodes-base.gmailtrigger/README.md).

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/96ifDzfcUuwOyYrubZUt/" %}

## Common issues <a href="#common-issues" id="common-issues"></a>

For common errors or issues and suggested resolution steps, refer to [Common Issues](common-issues.md).

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. Each **Upgrade from** note says what to check in the new node when you [move to a newer node version](../../node-versions.md#move-to-a-newer-node-version).

Earlier node versions aren't documented yet.

### Node version 2.3

Available from n8n 3.7.0. Default for new nodes.

These changes apply to the **Send and Wait for Response** operation with **Response Type** set to **Custom Form**.

* **Breaking**: a **Dropdown** element with **Multiple Choice** turned on doesn't carry over. Rebuild it as a **Checkboxes** element.
* **Output changed**: when a form element has a **Custom Field Name**, the node returns its answer in `data` under that name instead of under the **Label**.
* **Behavior changed**: each form element shows only its required settings and the settings you set. To add another setting, select **Add Attributes**.
* **Added**: **Custom Field Name** for every form element type except **Custom HTML**. It sets the name of the field, used in input attributes and referenced by the workflow.
* **Removed**: the **Multiple Choice** option of **Dropdown** elements. To let users select several options, use a **Checkboxes** element.
* **Renamed**: **Field Name** becomes **Label**. For a **Hidden Field** element, **Field Name** becomes **Custom Field Name**.

**Upgrade from node version 2.2**: set up each custom form element again in the new node. Replace a **Dropdown** element that has **Multiple Choice** turned on with a **Checkboxes** element. If you set a **Custom Field Name**, update the expressions in later nodes that read that answer.
