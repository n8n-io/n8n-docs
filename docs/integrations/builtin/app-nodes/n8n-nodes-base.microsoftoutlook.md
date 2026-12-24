---
title: Microsoft Outlook node documentation
description: >-
  Learn how to use the Microsoft Outlook node in n8n. Follow technical
  documentation to integrate Microsoft Outlook node into your workflows.
contentType:
  - integration
  - reference
priority: high
nodeTitle: Microsoft Outlook node documentation
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-base.microsoftoutlook.md
originalUrl: >-
  https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.microsoftoutlook
url: >-
  https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.microsoftoutlook
layout:
  description:
    visible: false
---

# Microsoft Outlook node <a href="#microsoft-outlook-node" id="microsoft-outlook-node"></a>

Use the Microsoft Outlook node to automate work in Microsoft Outlook, and integrate Microsoft Outlook with other applications. n8n has built-in support for a wide range of Microsoft Outlook features, including creating, updating, deleting, and getting folders, messages, and drafts. 

On this page, you'll find a list of operations the Microsoft Outlook node supports and links to more resources.

{% hint style="info" %}
**Credentials**

This node's **Authentication** dropdown offers three options:

- **Outlook OAuth2**: the Microsoft Outlook-specific OAuth2 credential (default).
- **Microsoft OAuth2 (Graph)**: a generic Microsoft Graph credential that you can reuse across other Microsoft nodes. When you select this option, make sure you grant the credential the scopes this node needs (for example, `Mail.ReadWrite`, `Mail.Send`, `Calendars.ReadWrite`, and `Contacts.ReadWrite`).
- **Microsoft Entra Service Principal (App-Only)**: app-only access through a Microsoft Entra app registration, with no signed-in user, available from version 2 of the node. Refer to [Microsoft Entra Service Principal credentials](../credentials/microsoftentraserviceprincipal.md) for setup and required application permissions.

Refer to [Microsoft credentials](../credentials/microsoft.md) for guidance on setting up authentication.
{% endhint %}

{% hint style="info" %}
**Government Cloud Support**

If you're using a government cloud tenant (US Government, US Government DOD, or China), make sure to select the appropriate **Microsoft Graph API Base URL** in your Microsoft credentials configuration.
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/6vuTxJwns2nA8U7V56ij/" %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/sYWM3IB0LEL4RkPx8ndF/" %}

## Node versions

This page describes **node version 2.2**, the default for new **Microsoft Outlook** nodes.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [2.2](#node-version-2.2) | Default | n8n 3.8.0 | Behavior changed, Default changed | All-day events use the **End** date. **Start** and **End** have no default. |
| [2.1](#node-version-2.1) | Supported | n8n 3.7.0 | Breaking, Output changed, Added, Removed, Renamed | Custom forms add **Custom Field Name** and remove the **Multiple Choice** dropdown option. |
| 2 | Supported | n8n 1.8.0 | Not documented yet | Not documented yet |
| 1 | Supported | n8n 0.100.0 | Not documented yet | Not documented yet |

For what each status means and how to move to a newer node version, refer to [Node versions](../node-versions.md).

### Choose a node version

* **New workflows**: use node version 2.2.
* **Existing workflows on node version 2.1**: to use node version 2.2, add a new **Microsoft Outlook** node and set it up again. There are no **Security** or **Breaking** entries. If you create or update all-day events, check the **Behavior changed** entry: the node now uses the **End** date.
* **Existing workflows on node version 2**: node version 2.1 has a **Breaking** change. Add a new **Microsoft Outlook** node and set it up again. In the custom form of the **Send and Wait for Response** operation, the **Multiple Choice** option of **Dropdown** elements no longer exists, so use a **Checkboxes** element instead. A **Custom Field Name** changes where the answer appears in the output.
* **Existing workflows on node version 1**: to use node version 2.2, add a new **Microsoft Outlook** node and set it up again. This page doesn't list the changes up to node version 2, so check every parameter of the new node.

## Operations <a href="#operations" id="operations"></a>

* Calendar
	* Create
	* Delete
	* Get
	* Get Many
	* Update
* Contact
	* Create
	* Delete
	* Get
	* Get Many
	* Update
* Draft
	* Create
	* Delete
	* Get
	* Send
	* Update
* Event
	* Create
	* Delete
	* Get
	* Get Many
	* Update
* Folder
	* Create
	* Delete
	* Get
	* Get Many
	* Update
* Folder Message
    * Get Many
* Message
	* Delete
	* Get
	* Get Many
	* Move
	* Reply
	* Send
	* Send and Wait for Response
	* Update
* Message Attachment
	* Add
	* Download
	* Get
	* Get Many

## Options

Most operations have an **Immutable IDs** option in the **Options** collection.

Microsoft Graph changes the ID of an Outlook item when it moves to another folder or calendar. Enable **Immutable IDs** when a workflow stores an ID and must find the item after a move. The node sends `Prefer: IdType="ImmutableId"` with each Microsoft Graph request.

The option is off by default. Refer to [Outlook immutable IDs](https://learn.microsoft.com/en-us/graph/outlook-immutable-id) for more information.

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/c0Jp2CWNEFSR2IfIVdlL/" %}

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>


[Browse Microsoft Outlook node documentation integration templates](https://n8n.io/integrations/microsoft-outlook) or [search all templates](https://n8n.io/workflows/)

## Related resources <a href="#related-resources" id="related-resources"></a>

Refer to [Outlook's API documentation](https://learn.microsoft.com/en-us/outlook/rest/get-started) for more information about the service.

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/96ifDzfcUuwOyYrubZUt/" %}

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. Each **Upgrade from** note says what to check in the new node when you [move to a newer node version](../node-versions.md#move-to-a-newer-node-version).

Earlier node versions aren't documented yet.

### Node version 2.2

Available from n8n 3.8.0. Default for new nodes.

These changes apply to the **Create** and **Update** operations of the **Event** resource.

* **Behavior changed**: with **Is All Day** turned on, the node uses the **End** date. The event lasts until the day before **End**: for an event from 20 to 23 December, set **End** to 24 December. In earlier node versions, the node ignores **End** and the event lasts one day. If **End** is on or before **Start**, the event still lasts one day.
* **Behavior changed**: with **Is All Day** turned on, a **Start** or **End** without a date, such as `10:30`, causes an error. Earlier node versions read it as that time today.
* **Default changed**: in the **Create** operation, **Start** and **End** have no default. In earlier node versions, they default to the time n8n started and 30 minutes later.

**Upgrade from node version 2.1**: for all-day events, set **End** to the first day after the event. Set **Timezone** in **Additional Fields** to the time zone of your dates, so a date with an offset doesn't move to the day before. Set **Start** and **End** in every **Create** operation.

### Node version 2.1

Available from n8n 3.7.0.

These changes apply to the **Send and Wait for Response** operation with **Response Type** set to **Custom Form**.

* **Breaking**: a **Dropdown** element with **Multiple Choice** turned on doesn't carry over. Rebuild it as a **Checkboxes** element.
* **Output changed**: when a form element has a **Custom Field Name**, the node returns its answer in `data` under that name instead of under the **Label**.
* **Added**: **Custom Field Name** for every form element type except **Custom HTML**. It sets the name of the field, used in input attributes and referenced by the workflow.
* **Removed**: the **Multiple Choice** option of **Dropdown** elements. To let users select several options, use a **Checkboxes** element.
* **Renamed**: **Field Name** becomes **Label**. For a **Hidden Field** element, **Field Name** becomes **Custom Field Name**.
* **Renamed**: optional form element settings move behind **Add Attributes**. Each form element shows only its required settings and the settings you set.

**Upgrade from node version 2**: set up each custom form element again in the new node. Replace a **Dropdown** element that has **Multiple Choice** turned on with a **Checkboxes** element. If you set a **Custom Field Name**, update the expressions in later nodes that read that answer.
