---
title: Telegram node Message operations documentation
contentType:
  - integration
  - reference
priority: critical
nodeTitle: Telegram node Message operations documentation
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-base.telegram/message-operations.md
originalUrl: >-
  https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.telegram/message-operations
url: >-
  https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.telegram/message-operations
description: >-
  Documentation for the Message operations in the Telegram node in n8n, a
  workflow automation platform. Includes details to configure all Message
  operations.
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

# Message operations

Use these operations to send, edit, and delete messages in a chat; send files to a chat; and pin/unpin message from a chat. Refer to [Telegram](./README.md) for more information on the Telegram node itself.

{% hint style="info" %}
**Add bot to channel**

To use most of these operations, you must add your bot to a channel so that it can send messages to that channel. Refer to [Common Issues | Add a bot to a Telegram channel](common-issues.md#add-a-bot-to-a-telegram-channel) for more information.
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/6vuTxJwns2nA8U7V56ij/" %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/sYWM3IB0LEL4RkPx8ndF/" %}

## Delete Chat Message <a href="#delete-chat-message" id="delete-chat-message"></a>

Use this operation to delete a message from chat using the Bot API [deleteMessage](https://core.telegram.org/bots/api#deletemessage) method.

Enter these parameters:

* **Credential to connect with**: Create or select an existing [Telegram credential](../../credentials/telegram.md).
* **Resource**: Select **Message**.
* **Operation**: Select **Delete Chat Message**.
* **Chat ID**: Enter the Chat ID or username of the channel you wish to delete in the format `@channelusername`.
  * To feed a Chat ID directly into this node, use the [Telegram Trigger](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) node. Refer to [Common Issues | Get the Chat ID](common-issues.md#get-the-chat-id) for more information.
* **Message ID**: Enter the unique identifier of the message you want to delete.

Refer to the Telegram Bot API [deleteMessage](https://core.telegram.org/bots/api#deletemessage) documentation for more information.

## Edit Message Text <a href="#edit-message-text" id="edit-message-text"></a>

Use this operation to edit the text of an existing message using the Bot API [editMessageText](https://core.telegram.org/bots/api#editmessagetext) method.

Enter these parameters:

* **Credential to connect with**: Create or select an existing [Telegram credential](../../credentials/telegram.md).
* **Resource**: Select **Message**.
* **Operation**: Select **Edit Message Text**.
* **Chat ID**: Enter the Chat ID or username of the channel you wish to leave in the format `@channelusername`.
  * To feed a Chat ID directly into this node, use the [Telegram Trigger](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) node. Refer to [Common Issues | Get the Chat ID](common-issues.md#get-the-chat-id) for more information.
* **Message ID**: Enter the unique identifier of the message you want to edit.
* **Reply Markup**: Select whether to use the **Inline Keyboard** to display the InlineKeyboardMarkup **None** not to. This sets the `reply_markup` parameter. Refer to the [InlineKeyboardMarkup](https://core.telegram.org/bots/api#inlinekeyboardmarkup) documentation for more information.
* **Text**: Enter the text you want to edit the message to.

Refer to the Telegram Bot API [editMessageText](https://core.telegram.org/bots/api#editmessagetext) documentation for more information.

### Edit Message Text additional fields <a href="#edit-message-text-additional-fields" id="edit-message-text-additional-fields"></a>

Use the **Additional Fields** to further refine the behavior of the node. Select **Add Field** to add any of the following:

* **Disable WebPage Preview**: Select whether you want to enable link previews for links in this message (turned off) or disable link previews for links in this message (turned on). This sets the `link_preview_options` parameter for `is_disabled`. Refer to the [LinkPreviewOptions](https://core.telegram.org/bots/api#linkpreviewoptions) documentation for more information.
* **Parse Mode**: Choose whether the message should be parsed using **HTML** (default), **Markdown (Legacy)**, or **MarkdownV2**. This sets the `parse_mode` parameter.

## Pin Chat Message <a href="#pin-chat-message" id="pin-chat-message"></a>

Use this operation to pin a message for the chat using the Bot API [pinChatMessage](https://core.telegram.org/bots/api#pinchatmessage) method.

Enter these parameters:

* **Credential to connect with**: Create or select an existing [Telegram credential](../../credentials/telegram.md).
* **Resource**: Select **Message**.
* **Operation**: Select **Pin Chat Message**.
* **Chat ID**: Enter the Chat ID or username of the channel you wish to pin the message to in the format `@channelusername`.
  * To feed a Chat ID directly into this node, use the [Telegram Trigger](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) node. Refer to [Common Issues | Get the Chat ID](common-issues.md#get-the-chat-id) for more information.
* **Message ID**: Enter the unique identifier of the message you want to pin.

Refer to the Telegram Bot API [pinChatMessage](https://core.telegram.org/bots/api#pinchatmessage) documentation for more information.

### Pin Chat Message additional fields <a href="#pin-chat-message-additional-fields" id="pin-chat-message-additional-fields"></a>

Use the **Additional Fields** to further refine the behavior of the node. Select **Add Field** to add any of the following:

* **Disable Notifications**: By default, Telegram will notify all chat members that the message has been pinned. If you don't want these notifications to go out, turn this control on. Sets the `disable_notification` parameter to `true`.

## Send Animation <a href="#send-animation" id="send-animation"></a>

Use this operation to send GIFs or H.264/MPEG-4 AVC videos without sound up to 50 MB in size to the chat using the Bot API [sendAnimation](https://core.telegram.org/bots/api#sendanimation) method.

Enter these parameters:

* **Credential to connect with**: Create or select an existing [Telegram credential](../../credentials/telegram.md).
* **Resource**: Select **Message**.
* **Operation**: Select **Send Animation**.
* **Chat ID**: Enter the Chat ID or username of the channel you wish to send the animation to in the format `@channelusername`.
  * To feed a Chat ID directly into this node, use the [Telegram Trigger](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) node. Refer to [Common Issues | Get the Chat ID](common-issues.md#get-the-chat-id) for more information.
* **Binary File**: To send a binary file from the node itself, turn this option on. If you turn this parameter on, you must enter the **Input Binary Field** containing the file you want to send.
* **Animation**: If you aren't using the **Binary File**, enter the animation to send here. Pass a `file_id` to send a file that exists on the Telegram servers (recommended) or an HTTP URL for Telegram to get a file from the internet.
* **Reply Markup**: Use this parameter to set more interface options. Refer to [Reply Markup parameters](message-operations.md#reply-markup-parameters) for more information on these options and how to use them.

Refer to the Telegram Bot API [sendAnimation](https://core.telegram.org/bots/api#sendanimation) documentation for more information.

### Send Animation additional fields <a href="#send-animation-additional-fields" id="send-animation-additional-fields"></a>

Use the **Additional Fields** to further refine the behavior of the node using optional fields in Telegram's sendAnimation method. Select **Add Field** to add any of the following:

* **Caption**: Enter a caption text for the animation, max of 1024 characters.
* **Disable Notification**: Choose whether to send the notification silently (turned on) or with a standard notification (turned off).
* **Duration**: Enter the animation's duration in seconds.
* **Height**: Enter the height of the animation.
* **Parse Mode**: Enter the parser to use for any related text. Options include **HTML** (default), **Markdown (Legacy)**, **MarkdownV2**. Refer to Telegram's [Formatting options](https://core.telegram.org/bots/api#formatting-options) for more information on these options.
* **Reply To Message ID**: If the message is a reply, enter the ID of the message it's replying to.
* **Message Thread ID**: Enter a unique identifier for the target message thread (topic) of the forum; for forum supergroups only.
* **Thumbnail**: Add the thumbnail of the file sent. Ignore this field if thumbnail generation for the file is supported server-side. The thumbnail should meet these specs:
  * JPEG format
  * Less than 200 KB in size
  * Width and height less than 320px.
* **Width**: Enter the width of the video clip.

### Send Audio <a href="#send-audio" id="send-audio"></a>

Use this operation to send an audio file to the chat and display it in the music player using the Bot API [sendAudio](https://core.telegram.org/bots/api#sendaudio) method.

Enter these parameters:

* **Credential to connect with**: Create or select an existing [Telegram credential](../../credentials/telegram.md).
* **Resource**: Select **Message**.
* **Operation**: Select **Send Audio**.
* **Chat ID**: Enter the Chat ID or username of the channel you wish to send the audio to in the format `@channelusername`.
  * To feed a Chat ID directly into this node, use the [Telegram Trigger](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) node. Refer to [Common Issues | Get the Chat ID](common-issues.md#get-the-chat-id) for more information.
* **Binary File**: To send a binary file from the node itself, turn this option on. If you turn this parameter on, you must enter the **Input Binary Field** containing the file you want to send.
* **Audio**: If you aren't using the **Binary File**, enter the audio to send here. Pass a `file_id` to send a file that exists on the Telegram servers (recommended) or an HTTP URL for Telegram to get a file from the internet.
* **Reply Markup**: Use this parameter to set more interface options. Refer to [Reply Markup parameters](message-operations.md#reply-markup-parameters) for more information on these options and how to use them.

Refer to the Telegram Bot API [sendAudio](https://core.telegram.org/bots/api#sendaudio) documentation for more information.

### Send Audio additional fields <a href="#send-audio-additional-fields" id="send-audio-additional-fields"></a>

Use the **Additional Fields** to further refine the behavior of the node using optional fields in Telegram's sendAudio method. Select **Add Field** to add any of the following:

* **Caption**: Enter a caption text for the audio, max of 1024 characters.
* **Disable Notification**: Choose whether to send the notification silently (turned on) or with a standard notification (turned off).
* **Duration**: Enter the audio's duration in seconds.
* **Parse Mode**: Enter the parser to use for any related text. Options include **HTML** (default), **Markdown (Legacy)**, **MarkdownV2**. Refer to Telegram's [Formatting options](https://core.telegram.org/bots/api#formatting-options) for more information on these options.
* **Performer**: Enter the name of the performer.
* **Reply To Message ID**: If the message is a reply, enter the ID of the message it's replying to.
* **Message Thread ID**: Enter a unique identifier for the target message thread (topic) of the forum; for forum supergroups only.
* **Title**: Enter the audio track's name.
* **Thumbnail**: Add the thumbnail of the file sent. Ignore this field if thumbnail generation for the file is supported server-side. The thumbnail should meet these specs:
  * JPEG format
  * Less than 200 KB in size
  * Width and height less than 320px.

## Send Chat Action <a href="#send-chat-action" id="send-chat-action"></a>

Use this operation when you need to tell the user that something is happening on the bot's side. The status is set for 5 seconds or less using the Bot API [sendChatAction](https://core.telegram.org/bots/api#sendchataction) method.

Enter these parameters:

* **Credential to connect with**: Create or select an existing [Telegram credential](../../credentials/telegram.md).
* **Resource**: Select **Message**.
* **Operation**: Select **Send Chat Action**.
* **Chat ID**: Enter the Chat ID or username of the channel you wish to send the chat action to in the format `@channelusername`.
  * To feed a Chat ID directly into this node, use the [Telegram Trigger](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) node. Refer to [Common Issues | Get the Chat ID](common-issues.md#get-the-chat-id) for more information.
* **Action**: Select the action you'd like to broadcast the bot as taking. The options here include: **Find Location**, **Typing**, **Recording** audio or video, and **Uploading** file types.

Refer to Telegram's Bot API [sendChatAction](https://core.telegram.org/bots/api#sendchataction) documentation for more information.

## Send Document <a href="#send-document" id="send-document"></a>

Use this operation to send a document to the chat using the Bot API [sendDocument](https://core.telegram.org/bots/api#senddocument) method.

Enter these parameters:

* **Credential to connect with**: Create or select an existing [Telegram credential](../../credentials/telegram.md).
* **Resource**: Select **Message**.
* **Operation**: Select **Send Document**.
* **Chat ID**: Enter the Chat ID or username of the channel you wish to send the document to in the format `@channelusername`.
  * To feed a Chat ID directly into this node, use the [Telegram Trigger](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) node. Refer to [Common Issues | Get the Chat ID](common-issues.md#get-the-chat-id) for more information.
* **Binary File**: To send a binary file from the node itself, turn this option on. If you turn this parameter on, you must enter the **Input Binary Field** containing the file you want to send.
* **Document**: If you aren't using the **Binary File**, enter the document to send here. Pass a `file_id` to send a file that exists on the Telegram servers (recommended) or an HTTP URL for Telegram to get a file from the internet.
* **Reply Markup**: Use this parameter to set more interface options. Refer to [Reply Markup parameters](message-operations.md#reply-markup-parameters) for more information on these options and how to use them.

Refer to Telegram's Bot API [sendDocument](https://core.telegram.org/bots/api#sendchataction) documentation for more information.

### Send Document additional fields <a href="#send-document-additional-fields" id="send-document-additional-fields"></a>

Use the **Additional Fields** to further refine the behavior of the node using optional fields in Telegram's sendDocument method. Select **Add Field** to add any of the following:

* **Caption**: Enter a caption text for the file, max of 1024 characters.
* **Disable Notification**: Choose whether to send the notification silently (turned on) or with a standard notification (turned off).
* **Parse Mode**: Enter the parser to use for any related text. Options include **HTML** (default), **Markdown (Legacy)**, **MarkdownV2**. Refer to [Formatting options](https://core.telegram.org/bots/api#formatting-options) for more information on these options.
* **Reply To Message ID**: If the message is a reply, enter the ID of the message it's replying to.
* **Message Thread ID**: Enter a unique identifier for the target message thread (topic) of the forum; for forum supergroups only.
* **Thumbnail**: Add the thumbnail of the file sent. Ignore this field if thumbnail generation for the file is supported server-side. The thumbnail should meet these specs:
  * JPEG format
  * Less than 200 KB in size
  * Width and height less than 320px.

## Send Location <a href="#send-location" id="send-location"></a>

Use this operation to send a geolocation to the chat using the Bot API [sendLocation](https://core.telegram.org/bots/api#sendlocation) method.

Enter these parameters:

* **Credential to connect with**: Create or select an existing [Telegram credential](../../credentials/telegram.md).
* **Resource**: Select **Message**.
* **Operation**: Select **Send Location**.
* **Chat ID**: Enter the Chat ID or username of the channel you wish to send the location to in the format `@channelusername`.
  * To feed a Chat ID directly into this node, use the [Telegram Trigger](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) node. Refer to [Common Issues | Get the Chat ID](common-issues.md#get-the-chat-id) for more information.
* **Latitude**: Enter the latitude of the location.
* **Longitude**: Enter the longitude of the location.
* **Reply Markup**: Use this parameter to set more interface options. Refer to [Reply Markup parameters](message-operations.md#reply-markup-parameters) for more information on these options and how to use them.

Refer to Telegram's Bot API [sendLocation](https://core.telegram.org/bots/api#sendlocation) documentation for more information.

### Send Location additional fields <a href="#send-location-additional-fields" id="send-location-additional-fields"></a>

Use the **Additional Fields** to further refine the behavior of the node using optional fields in Telegram's sendLocation method. Select **Add Field** to add any of the following:

* **Disable Notification**: Choose whether to send the notification silently (turned on) or with a standard notification (turned off).
* **Reply To Message ID**: If the message is a reply, enter the ID of the message it's replying to.
* **Message Thread ID**: Enter a unique identifier for the target message thread (topic) of the forum; for forum supergroups only.

## Send Media Group <a href="#send-media-group" id="send-media-group"></a>

Use this operation to send a group of photos and/or videos using the Bot API [sendMediaGroup](https://core.telegram.org/bots/api#sendmediagroup) method.

Enter these parameters:

* **Credential to connect with**: Create or select an existing [Telegram credential](../../credentials/telegram.md).
* **Resource**: Select **Message**.
* **Operation**: Select **Send Media Group**.
* **Chat ID**: Enter the Chat ID or username of the channel you wish to send the media group to in the format `@channelusername`.
  * To feed a Chat ID directly into this node, use the [Telegram Trigger](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) node. Refer to [Common Issues | Get the Chat ID](common-issues.md#get-the-chat-id) for more information.
* **Media**: Use **Add Media** to add different media types to your media group. For each medium, select:
  * **Type**: The type of media this is. Choose from **Photo** and **Video**.
  * **Media File**: Enter the media file to send. Pass a `file_id` to send a file that exists on the Telegram servers (recommended) or an HTTP URL for Telegram to get a file from the internet.
  * **Additional Fields**: For each media file, you can choose to add these fields:
    * **Caption**: Enter a caption text for the file, max of 1024 characters.
    * **Parse Mode**: Enter the parser to use for any related text. Options include **HTML** (default), **Markdown (Legacy)**, **MarkdownV2**. Refer to [Formatting options](https://core.telegram.org/bots/api#formatting-options) for more information on these options.

Refer to Telegram's Bot API [sendMediaGroup](https://core.telegram.org/bots/api#sendmediagroup) documentation for more information.

### Send Media Group additional fields <a href="#send-media-group-additional-fields" id="send-media-group-additional-fields"></a>

Use the **Additional Fields** to further refine the behavior of the node using optional fields in Telegram's sendMediaGroup method. Select **Add Field** to add any of the following:

* **Disable Notification**: Choose whether to send the notification silently (turned on) or with a standard notification (turned off).
* **Reply To Message ID**: If the message is a reply, enter the ID of the message it's replying to.
* **Message Thread ID**: Enter a unique identifier for the target message thread (topic) of the forum; for forum supergroups only.

## Send Message <a href="#send-message" id="send-message"></a>

Use this operation to send a message to the chat using the Bot API [sendMessage](https://core.telegram.org/bots/api#sendmessage) method.

Enter these parameters:

* **Credential to connect with**: Create or select an existing [Telegram credential](../../credentials/telegram.md).
* **Resource**: Select **Message**.
* **Operation**: Select **Send Message**.
* **Chat ID**: Enter the Chat ID or username of the channel you wish to send the message to in the format `@channelusername`.
  * To feed a Chat ID directly into this node, use the [Telegram Trigger](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) node. Refer to [Common Issues | Get the Chat ID](common-issues.md#get-the-chat-id) for more information.
* **Text**: Enter the text to send, max 4096 characters after entities parsing.

Refer to Telegram's Bot API [sendMessage](https://core.telegram.org/bots/api#sendmessage) documentation for more information.

{% hint style="warning" %}
**Send Message limits**

Telegram limits the number of messages you can send to 30 per second. If you expect to hit this limit, refer to [Send more than 30 messages per second](common-issues.md#send-more-than-30-messages-per-second) for a suggested workaround.
{% endhint %}

### Send Message additional fields <a href="#send-message-additional-fields" id="send-message-additional-fields"></a>

Use the **Additional Fields** to further refine the behavior of the node using optional fields in Telegram's sendMessage method. Select **Add Field** to add any of the following:

* **Append n8n Attribution**: Choose whether to include the phrase `This message was sent automatically with n8n` to the end of the message (turned on, default) or not (turned off).
* **Disable Notification**: Choose whether to send the notification silently (turned on) or with a standard notification (turned off).
* **Disable WebPage Preview**: Select whether you want to enable link previews for links in this message (turned off) or disable link previews for links in this message (turned on). This sets the `link_preview_options` parameter for `is_disabled`. Refer to the [LinkPreviewOptions](https://core.telegram.org/bots/api#linkpreviewoptions) documentation for more information.
* **Parse Mode**: Enter the parser to use for any related text. Options include **HTML**, **Markdown (Legacy)**, and **MarkdownV2**. If you leave this field unset, the **Send Message** operation applies **Markdown (Legacy)**, not **HTML**. Escape Markdown characters that aren't part of valid formatting, or the Telegram API can return an HTTP 400 error. Set the parse mode explicitly and format your text to match it. Refer to Telegram's [Formatting options](https://core.telegram.org/bots/api#formatting-options) for more information on these options.
* **Reply To Message ID**: If the message is a reply, enter the ID of the message it's replying to.
* **Message Thread ID**: Enter a unique identifier for the target message thread (topic) of the forum; for forum supergroups only.

## Send and Wait for Response <a href="#send-and-wait-for-response" id="send-and-wait-for-response"></a>

Use this operation to send a message to the chat using the Bot API [`sendMessage`](https://core.telegram.org/bots/api#sendmessage) method and pause the workflow execution until the user confirms the operation.

Enter these parameters:

* **Credential to connect with**: Create or select an existing [Telegram credential](../../credentials/telegram.md).
* **Resource**: Select **Message**.
* **Operation**: Select **Send and Wait for Response**.
* **Chat ID**: Enter the Chat ID or username of the channel you wish to send the message to in the format `@channelusername`.
  * To feed a Chat ID directly into this node, use the [Telegram Trigger](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) node. Refer to [Common Issues | Get the Chat ID](common-issues.md#get-the-chat-id) for more information.
* **Message**: Enter the text to send.
* **Response Type**: The approval or response type to use:
  * **Approval**: Users can approve or disapprove from within the message.
  * **Free Text**: Users can submit a response with a form.
  * **Custom Form**: Users can submit a response with a custom form.

Refer to Telegram's Bot API [`sendMessage`](https://core.telegram.org/bots/api#sendmessage) documentation for more information.

{% hint style="warning" %}
**Send Message limits**

Telegram limits the number of messages you can send to 30 per second. If you expect to hit this limit, refer to [Send more than 30 messages per second](common-issues.md#send-more-than-30-messages-per-second) for a suggested workaround.
{% endhint %}

### Send and Wait for Response additional fields <a href="#send-and-wait-for-response-additional-fields" id="send-and-wait-for-response-additional-fields"></a>

The additional fields depend on which **Response Type** you choose.

#### Approval <a href="#approval" id="approval"></a>

The **Approval** response type adds these options:

* **Type of Approval**: Whether to present only an approval button or both an approval and disapproval buttons.
* **Button Label**: The label for the approval or disapproval button. The default choice is `✅ Approve` and `❌ Decline` for approval and disapproval actions respectively.
* **Limit Wait Time**: Whether the workflow will automatically resume execution after a specified time limit. This can be an interval or a specific wall time.
* **Approve Within Chat**: Whether approvers respond with a single tap on the message's buttons, instead of opening a link in their browser. You'll find it under the **Advanced Interactivity** section header. Refer to [Approve Within Chat](#approve-within-chat) below for more information.

#### Approve within chat

{% hint style="info" %}
**Requirements**

To use **Approve Within Chat**, your n8n instance must be reachable from the internet over HTTPS, on port `443`, `80`, `88`, or `8443` (the ports Telegram supports for webhooks). There's nothing to register on Telegram's side and no extra secrets to configure: n8n registers the webhook for you, using your existing [Telegram credential](../../credentials/telegram.md).
{% endhint %}

When you turn on **Approve Within Chat**, approvers respond with a single tap on the message's buttons, instead of opening a link in their browser:

* The node's output includes the responder's Telegram user ID, username, and name.
* You can restrict who's allowed to respond. A tap from anyone else doesn't resolve the execution, and that person sees a popup telling them they aren't authorized.
* After a decision, n8n edits the message: how depends on the **After Decision** option below.

Telegram allows only one webhook per bot. If you also use a [Telegram Trigger](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) with the same bot, n8n automatically shares that webhook between the trigger and **Approve Within Chat**: you don't need a second bot. If the trigger was activated before this feature was available, re-activate its workflow (or update it to the latest version) so button taps reach n8n. If the bot's webhook is already used by something outside n8n, use a different bot for **Approve Within Chat**, or turn the option off.

{% hint style="info" %}
**Fallback to link buttons**

If your instance isn't reachable over public HTTPS, or you turn **Approve Within Chat** off, the node falls back to sending link buttons instead.
{% endhint %}

{% hint style="info" %}
**Private chats, groups, and channels**

Button taps behave the same way in private chats, groups, and channels. As with any other **Message** operation, your bot needs to be a member of the channel to post and edit messages there. Refer to [Common Issues | Add a bot to a Telegram channel](common-issues.md#add-a-bot-to-a-telegram-channel) for more information.
{% endhint %}

Turning on **Approve Within Chat** reveals these fields beneath it, in the same **Advanced Interactivity** section:

* **Restrict Who Can Approve**: The Telegram user IDs allowed to approve or decline. Separate multiple IDs with a comma. If you leave this empty, anyone who can see the message can respond.
* **Unauthorized Reply**: The message shown, as a Telegram popup, to someone who taps a button but isn't on the approver list.
* **After Decision**: What happens to the message after someone responds:
    * **Show Outcome and Remove Buttons**: Removes the buttons and adds a line showing who approved or declined.
    * **Remove Buttons Only**: Removes the buttons without adding an outcome line.
    * **Keep Message Unchanged**: Leaves the message as it was.

#### Free Text <a href="#free-text" id="free-text"></a>

When using the Free Text response type, the following options are available:

* **Message Button Label**: The label to use for message button. The default choice is `Respond`.
* **Response Form Title**: The title of the form where users provide their response.
* **Response Form Description**: A description for the form where users provide their response.
* **Response Form Button Label**: The label for the button on the form to submit their response. The default choice is `Submit`.
* **Limit Wait Time**: Whether the workflow will automatically resume execution after a specified time limit. This can be an interval or a specific wall time.

#### Custom Form <a href="#custom-form" id="custom-form"></a>

When using the Custom Form response type, you build a form using the fields and options you want.

You can customize each form element with the settings outlined in the [n8n Form trigger's form elements](../../core-nodes/n8n-nodes-base.formtrigger.md#form-elements). To add more fields, select the **Add Form Element** button.

The following options are also available:

* **Message Button Label**: The label to use for message button. The default choice is `Respond`.
* **Response Form Title**: The title of the form where users provide their response.
* **Response Form Description**: A description for the form where users provide their response.
* **Response Form Button Label**: The label for the button on the form to submit their response. The default choice is `Submit`.
* **Limit Wait Time**: Whether the workflow will automatically resume execution after a specified time limit. This can be an interval or a specific wall time.

## Send Photo <a href="#send-photo" id="send-photo"></a>

Use this operation to send a photo to the chat using the Bot API [sendPhoto](https://core.telegram.org/bots/api#sendphoto) method.

Enter these parameters:

* **Credential to connect with**: Create or select an existing [Telegram credential](../../credentials/telegram.md).
* **Resource**: Select **Message**.
* **Operation**: Select **Send Photo**.
* **Chat ID**: Enter the Chat ID or username of the channel you wish to send the photo to in the format `@channelusername`.
  * To feed a Chat ID directly into this node, use the [Telegram Trigger](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) node. Refer to [Common Issues | Get the Chat ID](common-issues.md#get-the-chat-id) for more information.
* **Binary File**: To send a binary file from the node itself, turn this option on. If you turn this parameter on, you must enter the **Input Binary Field** containing the file you want to send.
* **Photo**: If you aren't using the **Binary File**, enter the photo to send here. Pass a `file_id` to send a file that exists on the Telegram servers (recommended) or an HTTP URL for Telegram to get a file from the internet.
* **Reply Markup**: Use this parameter to set more interface options. Refer to [Reply Markup parameters](message-operations.md#reply-markup-parameters) for more information on these options and how to use them.

Refer to Telegram's Bot API [sendPhoto](https://core.telegram.org/bots/api#sendphoto) documentation for more information.

### Send Photo additional fields <a href="#send-photo-additional-fields" id="send-photo-additional-fields"></a>

Use the **Additional Fields** to further refine the behavior of the node using optional fields in Telegram's sendPhoto method. Select **Add Field** to add any of the following:

* **Caption**: Enter a caption text for the file, max of 1024 characters.
* **Disable Notification**: Choose whether to send the notification silently (turned on) or with a standard notification (turned off).
* **Parse Mode**: Enter the parser to use for any related text. Options include **HTML** (default), **Markdown (Legacy)**, **MarkdownV2**. Refer to Telegram's [Formatting options](https://core.telegram.org/bots/api#formatting-options) for more information on these options.
* **Reply To Message ID**: If the message is a reply, enter the ID of the message it's replying to.
* **Message Thread ID**: Enter a unique identifier for the target message thread (topic) of the forum; for forum supergroups only.

## Send Sticker <a href="#send-sticker" id="send-sticker"></a>

Use this method to send static .WEBP, animated .TGS, or video .WEBM stickers using the Bot API [sendSticker](https://core.telegram.org/bots/api#sendsticker) method.

Enter these parameters:

* **Credential to connect with**: Create or select an existing [Telegram credential](../../credentials/telegram.md).
* **Resource**: Select **Message**.
* **Operation**: Select **Send Sticker**.
* **Chat ID**: Enter the Chat ID or username of the channel you wish to send the sticker to in the format `@channelusername`.
  * To feed a Chat ID directly into this node, use the [Telegram Trigger](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) node. Refer to [Common Issues | Get the Chat ID](common-issues.md#get-the-chat-id) for more information.
* **Binary File**: To send a binary file from the node itself, turn this option on. If you turn this parameter on, you must enter the **Input Binary Field** containing the file you want to send.
* **Sticker**: If you aren't using the **Binary File**, enter the photo to send here. Pass a `file_id` to send a file that exists on the Telegram servers (recommended) or an HTTP URL for Telegram to get a file from the internet.
* **Reply Markup**: Use this parameter to set more interface options. Refer to [Reply Markup parameters](message-operations.md#reply-markup-parameters) for more information on these options and how to use them.

Refer to Telegram's Bot API [sendSticker](https://core.telegram.org/bots/api#sendsticker) documentation for more information.

### Send Sticker additional fields <a href="#send-sticker-additional-fields" id="send-sticker-additional-fields"></a>

Use the **Additional Fields** to further refine the behavior of the node using optional fields in Telegram's sendSticker method. Select **Add Field** to add any of the following:

* **Disable Notification**: Choose whether to send the notification silently (turned on) or with a standard notification (turned off).
* **Reply To Message ID**: If the message is a reply, enter the ID of the message it's replying to.
* **Message Thread ID**: Enter a unique identifier for the target message thread (topic) of the forum; for forum supergroups only.

## Send Video <a href="#send-video" id="send-video"></a>

Use this operation to send a video to the chat using the Bot API [sendVideo](https://core.telegram.org/bots/api#sendvideo) method.

Enter these parameters:

* **Credential to connect with**: Create or select an existing [Telegram credential](../../credentials/telegram.md).
* **Resource**: Select **Message**.
* **Operation**: Select **Send Video**.
* **Chat ID**: Enter the Chat ID or username of the channel you wish to send the video to in the format `@channelusername`.
  * To feed a Chat ID directly into this node, use the [Telegram Trigger](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) node. Refer to [Common Issues | Get the Chat ID](common-issues.md#get-the-chat-id) for more information.
* **Binary File**: To send a binary file from the node itself, turn this option on. If you turn this parameter on, you must enter the **Input Binary Field** containing the file you want to send.
* **Video**: If you aren't using the **Binary File**, enter the video to send here. Pass a `file_id` to send a file that exists on the Telegram servers (recommended) or an HTTP URL for Telegram to get a file from the internet.
* **Reply Markup**: Use this parameter to set more interface options. Refer to [Reply Markup parameters](message-operations.md#reply-markup-parameters) for more information on these options and how to use them.

Refer to Telegram's Bot API [sendVideo](https://core.telegram.org/bots/api#sendvideo) documentation for more information.

### Send Video additional fields <a href="#send-video-additional-fields" id="send-video-additional-fields"></a>

Use the **Additional Fields** to further refine the behavior of the node using optional fields in Telegram's sendVideo method. Select **Add Field** to add any of the following:

* **Caption**: Enter a caption text for the video, max of 1024 characters.
* **Disable Notification**: Choose whether to send the notification silently (turned on) or with a standard notification (turned off).
* **Duration**: Enter the video's duration in seconds.
* **Height**: Enter the height of the video.
* **Parse Mode**: Enter the parser to use for any related text. Options include **HTML** (default), **Markdown (Legacy)**, **MarkdownV2**. Refer to Telegram's [Formatting options](https://core.telegram.org/bots/api#formatting-options) for more information on these options.
* **Reply To Message ID**: If the message is a reply, enter the ID of the message it's replying to.
* **Message Thread ID**: Enter a unique identifier for the target message thread (topic) of the forum; for forum supergroups only.
* **Thumbnail**: Add the thumbnail of the file sent. Ignore this field if thumbnail generation for the file is supported server-side. The thumbnail should meet these specs:
  * JPEG format
  * Less than 200 KB in size
  * Width and height less than 320px.
* **Width**: Enter the width of the video.

## Unpin Chat Message <a href="#unpin-chat-message" id="unpin-chat-message"></a>

Use this operation to unpin a message from the chat using the Bot API [unpinChatMessage](https://core.telegram.org/bots/api#unpinchatmessage) method.

Enter these parameters:

* **Credential to connect with**: Create or select an existing [Telegram credential](../../credentials/telegram.md).
* **Resource**: Select **Message**.
* **Operation**: Select **Pin Chat Message**.
* **Chat ID**: Enter the Chat ID or username of the channel you wish to unpin the message from in the format `@channelusername`.
  * To feed a Chat ID directly into this node, use the [Telegram Trigger](../../trigger-nodes/n8n-nodes-base.telegramtrigger/README.md) node. Refer to [Common Issues | Get the Chat ID](common-issues.md#get-the-chat-id) for more information.
* **Message ID**: Enter the unique identifier of the message you want to unpin.

Refer to the Telegram Bot API [unpinChatMessage](https://core.telegram.org/bots/api#unpinchatmessage) documentation for more information.

## Reply Markup parameters <a href="#reply-markup-parameters" id="reply-markup-parameters"></a>

For most of the **Message** **Send** actions (such as Send Animation, Send Audio), use the **Reply Markup** parameter to set more interface options:

* **Force Reply**: The Telegram client will act as if the user has selected the bot's message and tapped **Reply**, automatically displaying a reply interface to the user. Refer to [Force Reply parameters](message-operations.md#force-reply-parameters) for further guidance on this option.
* **Inline Keyboard**: Display an inline keyboard right next to the message. Refer to [Inline Keyboard parameters](message-operations.md#inline-keyboard-parameters) for further guidance on this option.
* **Reply Keyboard**: Display a custom keyboard with reply options. Refer to [Reply Keyboard parameters](message-operations.md#reply-keyboard-parameters) for further guidance on this option.
* **Reply Keyboard Remove**: The Telegram client will remove the current custom keyboard and display the default letter-keyboard. Refer to [Reply Keyboard parameters](message-operations.md#reply-keyboard-remove-parameters) for further guidance on this option.

{% hint style="info" %}
**Telegram Business accounts**

Telegram restricts the following options in channels and for messages sent on behalf of a Telegram Business account:

* Force Reply
* Reply Keyboard
* Reply Keyboard Remove
{% endhint %}

### Force Reply parameters <a href="#force-reply-parameters" id="force-reply-parameters"></a>

**Force Reply** is useful if you want to create user-friendly step-by-step interfaces without having to sacrifice privacy mode.

If you select **Reply Markup > Force Reply**, choose from these **Force Reply** parameters:

* **Force Reply**: Turn on to show the reply interface to the user, as if they had selected the bot's message and tapped **Reply**.
* **Selective**: Turn this on if you want to force reply from these users only:
  * Users that are `@mentioned` in the text of the message.
  * The sender of the original message, if this Send Animation message is a reply to a message.

Refer to [ForceReply](https://core.telegram.org/bots/api#forcereply) for more information.

### Inline Keyboard parameters <a href="#inline-keyboard-parameters" id="inline-keyboard-parameters"></a>

If you select **Reply Markup > Inline Keyboard**, define the inline keyboard buttons you want to display using the **Add Button** option. To add more rows to your keyboard, use **Add Keyboard Row**.

Refer to [InlineKeyboardMarkup](https://core.telegram.org/bots/api#inlinekeyboardmarkup) and [InlineKeyboardButtons](https://core.telegram.org/bots/api#inlinekeyboardbutton) for more information.

### Reply Keyboard parameters <a href="#reply-keyboard-parameters" id="reply-keyboard-parameters"></a>

If you select **Reply Markup > Reply Keyboard**, use the **Reply Keyboard** section to define the buttons and rows in your Reply Keyboard.

Use the **Reply Keyboard Options** to further refine the keyboard's behavior:

* **Resize Keyboard**: Choose whether to request the Telegram client to resize the keyboard vertically for optimal fit (turned on) or whether to use the same height as the app's standard keyboard (turned off).
* **One Time Keyboard**: Choose whether the Telegram client should hide the keyboard as soon as a user uses it (turned on) or to keep displaying it (turned off).
* **Selective**: Turn this on if you want to show the keyboard to these users only:
  * Users that are `@mentioned` in the text of the message.
  * The sender of the original message, if this Send Animation message is a reply to a message.

Refer to [ReplyKeyboardMarkup](https://core.telegram.org/bots/api#replykeyboardmarkup) for more information.

### Reply Keyboard Remove parameters <a href="#reply-keyboard-remove-parameters" id="reply-keyboard-remove-parameters"></a>

If you select **Reply Markup > Reply Keyboard Remove**, choose from these **Reply Keyboard Remove** parameters:

* **Remove Keyboard**: Choose whether to request the Telegram client to remove the custom keyboard (turned on) or to keep it (turned off).
* **Selective**: Turn this on if you want to remove the keyboard for these users only:
  * Users that are `@mentioned` in the text of the message.
  * The sender of the original message, if this Send Animation message is a reply to a message.

Refer to [ReplyKeyboardRemove](https://core.telegram.org/bots/api#replykeyboardremove) for more information.
