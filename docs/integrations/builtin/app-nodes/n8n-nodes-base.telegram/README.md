---
title: Telegram node documentation
contentType:
  - integration
  - reference
priority: critical
nodeTitle: n8n-nodes-base.telegram
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-base.telegram/index.md
originalUrl: https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.telegram
url: https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.telegram
description: >-
  Documentation for the Telegram node in n8n, a workflow automation platform.
  Includes details of operations and configuration, and links to examples and
  credentials information.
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

# Telegram

Use the Telegram node to automate work in [Telegram](https://telegram.org/) and integrate Telegram with other applications. n8n has built-in support for a wide range of Telegram features, including getting files as well as deleting and editing messages.

On this page, you'll find a list of operations the Telegram node supports and links to more resources.

{% hint style="info" %}
**Credentials**

Refer to [Telegram credentials](../../credentials/telegram.md) for guidance on setting up authentication.
{% endhint %}

## Node versions

This page describes **node version 1.3**, the default for new **Telegram** nodes.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [1.3](#node-version-1.3) | Default | n8n 3.7.0 | Breaking, Output changed, Added, Removed, Renamed | Custom forms get a **Custom Field Name** that sets the output key. |
| 1.2 | Supported | n8n 1.40.0 | Not documented yet | Not documented yet |
| 1.1 | Supported | n8n 1.10.0 | Not documented yet | Not documented yet |
| 1 | Supported | n8n 0.22.0 | Not documented yet | Not documented yet |

For what each status means and how to move to a newer node version, refer to [Node versions](../../node-versions.md).

### Choose a node version

* **New workflows**: use node version 1.3.
* **Existing workflows on node version 1.2**: to use node version 1.3, add a new **Telegram** node and set it up again. If the old node uses **Send and Wait for Response** with **Response Type** set to **Custom Form**, replace each **Dropdown** element that has **Multiple Choice** turned on with a **Checkboxes** element. If you set a **Custom Field Name**, check the expressions in later nodes that read the form answers.
* **Existing workflows on node version 1 or 1.1**: to use node version 1.3, add a new **Telegram** node and set it up again. Check the same **Custom Form** elements. Changes in earlier node versions aren't documented on this page.

## Operations <a href="#operations" id="operations"></a>

* [**Chat** operations](chat-operations.md)
  * [**Get**](chat-operations.md#get-chat) up-to-date information about a chat.
  * [**Get Administrators**](chat-operations.md#get-administrators): Get a list of all administrators in a chat.
  * [**Get Member**](chat-operations.md#get-chat-member): Get the details of a chat member.
  * [**Leave**](chat-operations.md#leave-chat) a chat.
  * [**Set Description**](chat-operations.md#set-description) of a chat.
  * [**Set Title**](chat-operations.md#set-title) of a chat.
* [**Callback** operations](callback-operations.md)
  * [**Answer Query**](callback-operations.md#answer-query): Send answers to callback queries sent from [inline keyboards](https://core.telegram.org/bots/features#inline-keyboards).
  * [**Answer Inline Query**](callback-operations.md#answer-inline-query): Send answers to callback queries sent from inline queries.
* [**File** operations](file-operations.md)
  * [**Get File**](file-operations.md#get-file) from Telegram.
*   [**Message** operations](message-operations.md)<br>

    * [**Delete Chat Message**](message-operations.md#delete-chat-message).
    * [**Edit Message Text**](message-operations.md#edit-message-text): Edit the text of an existing message.
    * [**Pin Chat Message**](message-operations.md#pin-chat-message) for the chat.
    * [**Send Animation**](message-operations.md#send-animation) to the chat.
      * For use with GIFs or H.264/MPEG-4 AVC videos without sound up to 50 MB in size.
    * [**Send Audio**](message-operations.md#send-audio) file to the chat and display it in the music player.
    * [**Send Chat Action**](message-operations.md#send-chat-action): Tell the user that something is happening on the bot's side. The status is set for 5 seconds or less.
    * [**Send Document**](message-operations.md#send-document) to the chat.
    * [**Send Location**](message-operations.md#send-location): Send a geolocation to the chat.
    * [**Send Media Group**](message-operations.md#send-media-group): Send a group of photos and/or videos.
    * [**Send Message**](message-operations.md#send-message) to the chat.
    * [**Send Photo**](message-operations.md#send-photo) to the chat.
    * [**Send Sticker**](message-operations.md#send-sticker) to the chat.
      * For use with static .WEBP, animated .TGS, or video .WEBM stickers.
    * [**Send Video**](message-operations.md#send-video) to the chat.
    * [**Unpin Chat Message**](message-operations.md#unpin-chat-message) from the chat.

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p><strong>Add bot to channel</strong></p><p>To use most of the <strong>Message</strong> operations, you must add your bot to a channel so that it can send messages to that channel. Refer to <a href="common-issues.md#add-a-bot-to-a-telegram-channel">Common Issues | Add a bot to a Telegram channel</a> for more information.</p></div>

    ## Templates and examples

[Browse n8n-nodes-base.telegram integration templates](https://n8n.io/integrations/telegram) or [search all templates](https://n8n.io/workflows/)

## Related resources <a href="#related-resources" id="related-resources"></a>

Refer to [Telegram's API documentation](https://core.telegram.org/bots/api) for more information about the service.

n8n provides a trigger node for Telegram. Refer to the [Telegram Trigger node documentation](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) for more information.

## Common issues <a href="#common-issues" id="common-issues"></a>

For common errors or issues and suggested resolution steps, refer to [Common Issues](common-issues.md).

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. Each **Upgrade from** note says what to check in the new node when you [move to a newer node version](../../node-versions.md#move-to-a-newer-node-version).

This history starts at node version 1.3. It doesn't cover node versions 1, 1.1, and 1.2.

### Node version 1.3

Available from n8n 3.7.0. Default for new nodes.

These changes apply to the Message **Send and Wait for Response** operation with **Response Type** set to **Custom Form**.

* **Breaking**: a **Dropdown** element with **Multiple Choice** turned on doesn't carry over. Rebuild it as a **Checkboxes** element.
* **Output changed**: the node returns each form answer in the `data` field under the element's **Custom Field Name**. An element without a **Custom Field Name** uses its **Label**. Node version 1.2 uses the element's **Field Name**.
* **Added**: **Custom Field Name** in **Form Elements**, for every element type except **Custom HTML** and **Hidden Field**. It's the name of the field, used in input attributes and referenced by the workflow.
* **Renamed**: in **Form Elements**, **Field Name** becomes **Label**, the text above the input field. In a **Hidden Field** element, **Field Name** becomes **Custom Field Name**.
* **Removed**: **Multiple Choice** in **Dropdown** elements. To let users select several options, use a **Checkboxes** element.
* **Renamed**: in **Form Elements**, each element shows only its required settings. Add other settings, such as **Custom Field Name**, **Placeholder**, or **Required Field**, from the **Add Attributes** list. A setting with a value other than its default stays visible. Node version 1.2 shows every setting of an element.

**Upgrade from node version 1.2**: replace each **Dropdown** element that has **Multiple Choice** turned on with a **Checkboxes** element. If you set a **Custom Field Name**, update the expressions in later nodes that read the answer by its label.
