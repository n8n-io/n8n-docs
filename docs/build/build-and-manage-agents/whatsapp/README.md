---
title: Connect an agent to WhatsApp
status: preview
description: >-
  Connect an n8n agent to WhatsApp so people can message it from their phone. Covers how the channel works, conversations and sessions, the 24-hour customer service window, template messages, media, approvals, and limitations.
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
tags:
  - tag: preview
    primary: true
---

# Connect an agent to WhatsApp

The WhatsApp channel lets people message an n8n agent on WhatsApp, using a phone number you connect through the WhatsApp Business Platform from Meta.

{% hint style="info" %}
**Feature availability**

The WhatsApp channel is available on:

* **n8n Cloud:** All plans from n8n 2.50.0
* **Self-hosted:** All plans from n8n 2.50.0
{% endhint %}

{% hint style="info" %}
**Preview status**

The WhatsApp channel for agents is in Preview and may change in future releases. Avoid relying on it in production.
{% endhint %}

You connect WhatsApp with a Meta app, a phone number, and a credential in n8n. See [Set up the WhatsApp channel](set-up-the-whatsapp-channel.md) for the steps.

## How the WhatsApp channel works

A WhatsApp agent has four components: three on the Meta side and one credential in n8n.

| Component | What it does |
| --- | --- |
| **Meta app with the WhatsApp product** | Receives messages for your number and sends them to n8n through a webhook. |
| **WhatsApp Business Account** | Owns the phone number and the message templates. In n8n, its ID is the **Messaging Account ID**. |
| **Phone number** | The number people message. It can't already be in use with the WhatsApp or WhatsApp Business app. |
| **WhatsApp Bot API credential** | Stores the access token, phone number ID, Messaging Account ID, and app secret in n8n. |

When someone messages the number:

1. Meta sends the message to the callback URL of your agent in n8n.
2. n8n checks the message signature with the app secret.
3. n8n runs the published version of the agent.
4. The agent replies in the same chat. While it works, WhatsApp shows "typing…" and marks the person's message as read.

{% hint style="info" %}
**Publish the agent first**

The WhatsApp channel runs the published version of the agent. Until you publish the agent, it doesn't reply on WhatsApp.
{% endhint %}

## Who can message the agent

The WhatsApp channel works in one-to-one chats only. WhatsApp groups aren't supported.

Anyone who has the phone number can message the agent. The channel doesn't have an allow list, so write the agent's instructions with that in mind. Only give it tools that are safe for anyone to use.

## Conversations and sessions

n8n keeps a separate conversation for each person, based on their phone number. A number written as `+44 20 7946 0000` or `442079460000` counts as the same person.

The agent remembers earlier messages in a session. A new session starts automatically after 30 minutes without messages. The `/new` command doesn't work in WhatsApp.

## The 24-hour customer service window

WhatsApp only lets a business send free-form messages within 24 hours of the person's last message. This is the customer service window. Each new message from the person opens it again.

* **Inside the window:** the agent can reply and send any message.
* **Outside the window:** the agent can only send an approved [template message](#template-messages). If it tries to send free-form text, n8n stops the message and tells the agent to use a template instead. If no template fits, the agent tells you it can't reach the person until they message again.

Sending a template doesn't open the window again. The window only opens when the person replies.

## Template messages

Template messages are messages Meta approved in advance. The agent uses them to reach people outside the 24-hour window, for example from a scheduled task.

The agent can use templates that meet all these conditions:

* Meta approved the template.
* The template is in the **Utility** category. To send **Marketing** or **Authentication** templates, use the [WhatsApp Business Cloud node](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/app-nodes/n8n-nodes-base.whatsapp) in a workflow instead.
* The header, if any, is text without placeholders.
* The buttons, if any, don't need values: quick reply, phone number, or a static URL.

The body can have placeholders, positional (`{{1}}`) or named (`{{order_id}}`). The agent fills them in when it sends the template. Values can't contain new lines, tabs, or more than four spaces in a row.

You create and manage templates in WhatsApp Manager. n8n only reads them. The agent lists the templates it can send, picks one that fits, and fills in the placeholders.

## Messages the agent sends on its own

The agent can also start a conversation, for example from a scheduled task like "Send +44 20 7946 0000 the order update". Who it can message depends on what started the run:

| Run started by | Who the agent can message |
| --- | --- |
| A WhatsApp message | Only the person in that conversation |
| A scheduled task, or a chat in n8n | Any phone number |

This stops someone on WhatsApp from asking the agent to message other people.

Messages the agent starts still follow the [24-hour customer service window](#the-24-hour-customer-service-window). If the person hasn't messaged the number in the last 24 hours, the agent needs a template.

## Buttons and lists

The agent can ask people to choose from options. WhatsApp shows them in one of two ways:

* **Up to three options:** reply buttons under the message.
* **More than three options:** a list that opens from a **Choose an option** button.

A list shows up to 10 rows. With more than 10 options, the list shows nine options and a **More…** row. Selecting **More…** sends the next options in a new message. A list can have up to 50 options, and n8n drops any after that.

WhatsApp also limits text length: 24 characters for a row title, 72 for a row description, and 20 for a button label.

## Files, media, and other message types

When **Download media** is on in the channel settings, the agent receives images, documents, and audio that people send. Each file can be up to 10 MB. If a file is larger, the agent gets the message without it and a note that n8n skipped the file.

n8n keeps the media for 30 days by default, then deletes it. You can change this in the channel settings. See [Manage the WhatsApp channel](manage-the-whatsapp-channel.md#change-the-conversation-settings).

For other message types, the agent gets a text description instead of the content:

| Message type | What the agent receives |
| --- | --- |
| Text | The text |
| Image or document | The caption, or the file name for a document without a caption, plus the file if **Download media** is on |
| Audio or voice message | A note naming the message type, for example `[Voice message]`, plus the audio file if **Download media** is on |
| Video or sticker | A note naming the message type, for example `[Video]` |
| Location | The place name or coordinates, and the address |
| Contact | The contact's name and phone number |

n8n ignores reactions and other message types.

### Voice messages

n8n doesn't transcribe voice messages. It passes the recording to the agent as an audio file in `audio/ogg` format with the Opus codec. To understand voice messages, the agent needs a model that accepts audio input. If the model can't process audio, the agent says so in its reply.

## Approvals

The agent can ask for approval before it sends messages on its own. In the channel settings, turn on **Ask before certain actions** and choose the **Actions that need approval**:

* **Send a direct message**
* **Add a reaction**
* **Send a template message**

When you turn on the setting, n8n selects **Send a direct message** and **Send a template message**. If **Send a direct message** needs approval, template messages need approval too.

## Limitations

* WhatsApp groups aren't supported. The agent only works in one-to-one chats.
* The agent can't edit or delete messages it already sent.
* Replies arrive as one message when the agent finishes. Messages over 4,096 characters arrive as several messages.
* Cards can't show images.
* Files people send can be up to 10 MB each.
* n8n doesn't transcribe voice messages. The agent needs a model that accepts audio to understand them.
* The agent can only send approved templates in the **Utility** category.
* Each credential can connect only one agent to WhatsApp, and each agent has one WhatsApp connection.
* WhatsApp can't be the destination for human-in-the-loop approvals from workflows.
* Episodic memory doesn't apply to WhatsApp conversations yet. The agent remembers earlier messages in the same session, but not context from other conversations.

## In this section

* [Set up the WhatsApp channel](set-up-the-whatsapp-channel.md): create the Meta app and credential, configure the webhook, and connect the agent.
* [Manage the WhatsApp channel](manage-the-whatsapp-channel.md): change settings, understand Meta status messages, set up the channel again, remove it, and fix common problems.

## Related resources

* [Build and manage agents](../)
* [Guardrails and approvals](../guardrails-and-approvals.md)
* [Connect an agent to Microsoft Teams](../microsoft-teams/README.md)
* [Connect an agent to your app with the API channel](../api/README.md)
