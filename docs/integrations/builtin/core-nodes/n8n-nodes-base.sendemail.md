---
title: Send Email
contentType:
  - integration
  - reference
priority: high
nodeTitle: Send Email
originalFilePath: integrations/builtin/core-nodes/n8n-nodes-base.sendemail.md
originalUrl: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.sendemail
url: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.sendemail
description: >-
  Documentation for the Send Email node in n8n, a workflow automation platform.
  Includes guidance on usage, and links to examples.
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

# Send Email

The Send Email node sends emails using an SMTP email server.

{% hint style="info" %}
**Credential**

Refer to the [Send Email credentials documentation](../credentials/send-email/README.md) for authentication information for this node.
{% endhint %}

## Node versions

This page describes **node version 2.2**, the default for new **Send Email** nodes.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [2.2](#node-version-2.2) | Default | n8n 3.7.0 | Breaking, Output changed, Behavior changed, Added, Removed, Renamed | Custom forms add **Custom Field Name** and remove the **Multiple Choice** dropdown option. |
| 2.1 | Supported | n8n 1.10.0 | Not documented yet | Not documented yet |
| 2 | Supported | n8n 0.213.0 | Not documented yet | Not documented yet |
| 1 | Supported | Not confirmed | Not documented yet | Not documented yet |

For what each status means and how to move to a newer node version, refer to [Node versions](../node-versions.md).

### Choose a node version

* **New workflows**: use node version 2.2.
* **Existing workflows on node version 2.1**: node version 2.2 has a **Breaking** change. Add a new **Send Email** node and set it up again. In the custom form of the **Send and Wait for Response** operation, the **Multiple Choice** option of **Dropdown** elements no longer exists, so use a **Checkboxes** element instead. A **Custom Field Name** changes where the answer appears in the output.
* **Existing workflows on node versions 2 and 1**: to use node version 2.2, add a new **Send Email** node and set it up again. This page doesn't list the changes up to node version 2.1, so check every parameter of the new node.

## Node parameters <a href="#node-parameters" id="node-parameters"></a>

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/6vuTxJwns2nA8U7V56ij/" %}

Configure this node using the following parameters.

### Credential to connect with <a href="#credential-to-connect-with" id="credential-to-connect-with"></a>

Select or create an [SMTP account credential](../credentials/send-email/README.md) for the node to use.

### Operation <a href="#operation" id="operation"></a>

The Send Email node supports the following operations:

* **Send**: Send an email.
* **Send and Wait for Response**: Send an email and wait for a response from the receiver. This operation pauses the workflow execution until the user submits a response.

Choosing **Send and Wait for Response** will activate parameters and options as discussed in [waiting for a response](n8n-nodes-base.sendemail.md#waiting-for-a-response).

### From Email <a href="#from-email" id="from-email"></a>

Enter the email address you want to send the email from. You can also include a name using this format: `Name Name <email@sample.com>`, for example: `Nathan Doe <nate@n8n.io>`.

### To Email <a href="#to-email" id="to-email"></a>

Enter the email address you want to send the email to. You can also include a name using this format: `Name Name <email@sample.com>`, for example: `Nathan Doe <nate@n8n.io>`. Use a comma to separate multiple email addresses: `first@sample.com, "Name" <second@sample.com>`.

{% hint style="info" %}
**Email Format**

This email format also applies to the CC and BCC fields.
{% endhint %}

### Subject <a href="#subject" id="subject"></a>

Enter the subject line for the email.

### Email Format <a href="#email-format" id="email-format"></a>

Select the format to send the email in. This parameter is available when using the **Send** operation. Choose from:

* **Text**: Send the email in plain-text format.
* **HTML**: Send the email in HTML format.
* **Both**: Send the email in both formats. If you choose this option, the email recipient's client will set which format to display.

## Node options <a href="#node-options" id="node-options"></a>

Use these **Options** to further refine the node's behavior.

### Append n8n Attribution <a href="#append-n8n-attribution" id="append-n8n-attribution"></a>

Set whether to include the phrase `This email was sent automatically with n8n` at the end of the email (turned on) or not (turned off).

### Attachments <a href="#attachments" id="attachments"></a>

Enter the name of the binary properties that contain data to add as an attachment. Some tips on using this option:

* Use the [Read/Write Files from Disk](n8n-nodes-base.readwritefile.md) node or the [HTTP Request](n8n-nodes-base.httprequest/README.md) node to upload the file to your workflow.
* Add multiple attachments by entering a comma-separated list of binary properties.
* Reference embedded images or other content within the body of an email message, for example `<img src="cid:image_1">`.

### CC Email <a href="#cc-email" id="cc-email"></a>

Enter an email address for the `cc:` field.

### BCC Email <a href="#bcc-email" id="bcc-email"></a>

Enter an email address for the `bcc:` field.

### Ignore SSL Issues <a href="#ignore-ssl-issues" id="ignore-ssl-issues"></a>

Set whether n8n should ignore failures with TLS/SSL certificate validation (turned on) or enforce them (turned off).

### Reply To <a href="#reply-to" id="reply-to"></a>

Enter an email address for the Reply To field.

## Waiting for a response <a href="#waiting-for-a-response" id="waiting-for-a-response"></a>

By choosing the **Send and Wait for a Response** operation, you can send an email message and pause the workflow execution until a person confirms the action or provides more information.

### Response Type <a href="#response-type" id="response-type"></a>

You can choose between the following types of waiting and approval actions:

* **Approval**: Users can approve or disapprove from within the message.
* **Free Text**: Users can submit a response with a form.
* **Custom Form**: Users can submit a response with a custom form.

Different options are available depending on which type you choose.

### Approval parameters and options <a href="#approval-parameters-and-options" id="approval-parameters-and-options"></a>

When using the Approval response type, the following options are available:

* **Type of Approval**: Whether to present only an approval button or both an approval and disapproval buttons.
* **Button Label**: The label for the approval or disapproval button. The default choice is `Approve` and `Decline` for approval and disapproval actions respectively.
* **Button Style**: The style (primary or secondary) for the button.

This mode also offers the following options:

* **Limit Wait Time**: Whether the workflow will automatically resume execution after a specified time limit. This can be an interval or a specific wall time.
* **Append n8n Attribution**: Set whether to include the phrase `This email was sent automatically with n8n` at the end of the email (turned on) or not (turned off).

### Free Text parameters and options <a href="#free-text-parameters-and-options" id="free-text-parameters-and-options"></a>

When using the Free Text response type, the following options are available:

* **Message Button Label**: The label to use for message button. The default choice is `Respond`.
* **Response Form Title**: The title of the form where users provide their response.
* **Response Form Description**: A description for the form where users provide their response.
* **Response Form Button Label**: The label for the button on the form to submit their response. The default choice is `Submit`.
* **Limit Wait Time**: Whether the workflow will automatically resume execution after a specified time limit. This can be an interval or a specific wall time.
* **Append n8n Attribution**: Set whether to include the phrase `This email was sent automatically with n8n` at the end of the email (turned on) or not (turned off).

### Custom Form parameters and options <a href="#custom-form-parameters-and-options" id="custom-form-parameters-and-options"></a>

When using the Custom Form response type, you build a form using the fields and options you want.

You can customize each form element with the settings outlined in the [n8n Form trigger's form elements](n8n-nodes-base.formtrigger.md#form-elements). To add more fields, select the **Add Form Element** button.

The following options are also available:

* **Message Button Label**: The label to use for message button. The default choice is `Respond`.
* **Response Form Title**: The title of the form where users provide their response.
* **Response Form Description**: A description for the form where users provide their response.
* **Response Form Button Label**: The label for the button on the form to submit their response. The default choice is `Submit`.
* **Limit Wait Time**: Whether the workflow will automatically resume execution after a specified time limit. This can be an interval or a specific wall time.
* **Append n8n Attribution**: Set whether to include the phrase `This email was sent automatically with n8n` at the end of the email (turned on) or not (turned off).

## Limitations <a href="#limitations" id="limitations"></a>

The Send Email (SMTP) node does not support setting headers like `In-Reply-To` and `References`, which are required for email threading. As a result, each email is treated as a new conversation instead of appearing in the same thread.

* **Workaround**: Use the Gmail node’s **Reply to a message** operation, or a custom node that supports custom headers.

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>

[Browse Send Email integration templates](https://n8n.io/integrations/send-email) or [search all templates](https://n8n.io/workflows/)

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. Each **Upgrade from** note says what to check in the new node when you [move to a newer node version](../node-versions.md#move-to-a-newer-node-version).

Earlier node versions aren't documented yet.

### Node version 2.2

Available from n8n 3.7.0. Default for new nodes.

These changes apply to the **Send and Wait for Response** operation with **Response Type** set to **Custom Form**.

* **Breaking**: a **Dropdown** element with **Multiple Choice** turned on doesn't carry over. Rebuild it as a **Checkboxes** element.
* **Output changed**: when a form element has a **Custom Field Name**, the node returns its answer in `data` under that name instead of under the **Label**.
* **Behavior changed**: each form element shows only its required settings and the settings you set. To add another setting, select **Add Attributes**.
* **Added**: **Custom Field Name** for every form element type except **Custom HTML**. It sets the name of the field, used in input attributes and referenced by the workflow.
* **Removed**: the **Multiple Choice** option of **Dropdown** elements. To let users select several options, use a **Checkboxes** element.
* **Renamed**: **Field Name** becomes **Label**. For a **Hidden Field** element, **Field Name** becomes **Custom Field Name**.

**Upgrade from node version 2.1**: set up each custom form element again in the new node. Replace a **Dropdown** element that has **Multiple Choice** turned on with a **Checkboxes** element. If you set a **Custom Field Name**, update the expressions in later nodes that read that answer.
