---
title: WhatsApp Business Cloud node documentation
description: >-
  Learn how to use the WhatsApp Business Cloud node in n8n. Follow technical
  documentation to integrate WhatsApp Business Cloud node into your workflows.
contentType:
  - integration
  - reference
priority: high
nodeTitle: n8n-nodes-base.whatsapp
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-base.whatsapp/index.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.whatsapp'
url: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.whatsapp'
layout:
  description:
    visible: false
---

# WhatsApp Business Cloud node <a href="#whatsapp-business-cloud-node" id="whatsapp-business-cloud-node"></a>

Use the WhatsApp Business Cloud node to automate work in WhatsApp Business, and integrate WhatsApp Business with other applications. n8n has built-in support for a wide range of WhatsApp Business features, including sending messages, and uploading, downloading, and deleting media. 

On this page, you'll find a list of operations the WhatsApp Business Cloud node supports and links to more resources.

{% hint style="info" %}
**Credentials**

Refer to [WhatsApp Business Cloud credentials](../../credentials/whatsapp.md) for guidance on setting up authentication.
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/sYWM3IB0LEL4RkPx8ndF/" %}

## Node versions

This page describes **node version 1.2**, the default for new **WhatsApp Business Cloud** nodes.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [1.2](#node-version-1.2) | Default | n8n 3.7.0 | Breaking, Output changed, Added, Removed, Renamed | Custom forms get a **Custom Field Name** that sets the output key. |
| 1.1 | Supported | n8n 1.114.0 | Not documented yet | Not documented yet |
| 1 | Supported | n8n 0.196.0 | Not documented yet | Not documented yet |

For what each status means and how to move to a newer node version, refer to [Node versions](../../node-versions.md).

### Choose a node version

* **New workflows**: use node version 1.2.
* **Existing workflows on node version 1.1**: to use node version 1.2, add a new **WhatsApp Business Cloud** node and set it up again. If the old node uses **Send and Wait for Response** with **Response Type** set to **Custom Form**, replace each **Dropdown** element that has **Multiple Choice** turned on with a **Checkboxes** element. If you set a **Custom Field Name**, check the expressions in later nodes that read the form answers.
* **Existing workflows on node version 1**: to use node version 1.2, add a new **WhatsApp Business Cloud** node and set it up again. Check the same **Custom Form** elements. Changes in earlier node versions aren't documented on this page.

## Operations <a href="#operations" id="operations"></a>

* Message
	* Send
	* Send and Wait for Response
	* Send Template
* Media
	* Upload
	* Download
	* Delete

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/c0Jp2CWNEFSR2IfIVdlL/" %}

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>


[Browse WhatsApp Business Cloud integration templates](https://n8n.io/integrations/whatsapp-business-cloud) or [search all templates](https://n8n.io/workflows/)

## Related resources <a href="#related-resources" id="related-resources"></a>

Refer to [WhatsApp Business Platform's Cloud API documentation](https://developers.facebook.com/docs/whatsapp/cloud-api) for details about the operations.

## Common issues <a href="#common-issues" id="common-issues"></a>

For common errors or issues and suggested resolution steps, refer to [Common Issues](common-issues.md).

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/96ifDzfcUuwOyYrubZUt/" %}

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. Each **Upgrade from** note says what to check in the new node when you [move to a newer node version](../../node-versions.md#move-to-a-newer-node-version).

This history starts at node version 1.2. It doesn't cover node versions 1 and 1.1.

### Node version 1.2

Available from n8n 3.7.0. Default for new nodes.

These changes apply to the Message **Send and Wait for Response** operation with **Response Type** set to **Custom Form**.

* **Breaking**: a **Dropdown** element with **Multiple Choice** turned on doesn't carry over. Rebuild it as a **Checkboxes** element.
* **Output changed**: the node returns each form answer in the `data` field under the element's **Custom Field Name**. An element without a **Custom Field Name** uses its **Label**. Node version 1.1 uses the element's **Field Name**.
* **Added**: **Custom Field Name** in **Form Elements**, for every element type except **Custom HTML** and **Hidden Field**. It's the name of the field, used in input attributes and referenced by the workflow.
* **Renamed**: in **Form Elements**, **Field Name** becomes **Label**, the text above the input field. In a **Hidden Field** element, **Field Name** becomes **Custom Field Name**.
* **Removed**: **Multiple Choice** in **Dropdown** elements. To let users select several options, use a **Checkboxes** element.
* **Renamed**: in **Form Elements**, each element shows only its required settings. Add other settings, such as **Custom Field Name**, **Placeholder**, or **Required Field**, from the **Add Attributes** list. A setting with a value other than its default stays visible. Node version 1.1 shows every setting of an element.

**Upgrade from node version 1.1**: replace each **Dropdown** element that has **Multiple Choice** turned on with a **Checkboxes** element. If you set a **Custom Field Name**, update the expressions in later nodes that read the answer by its label.
