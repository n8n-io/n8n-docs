---
title: Manage the WhatsApp channel
status: preview
description: >-
  Manage the WhatsApp channel for an n8n agent: change the conversation and approval settings, understand Meta status messages, switch credentials, set up the channel again, remove it, and troubleshoot common problems.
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

# Manage the WhatsApp channel

After you connect WhatsApp, you change it in the channel settings. Open the agent, go to **Channels**, and select **WhatsApp**.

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

The channel settings show:

* **Meta status:** a message at the top when Meta reports a problem with the number, the display name, or the business. See [Meta status messages](#meta-status-messages).
* **WhatsApp Credential:** the credential the channel uses.
* **Conversations:** the typing indicator and media settings.
* **Appearance in WhatsApp:** the business profile people see, with an **Edit in WhatsApp Manager** link.
* **Ask before certain actions:** the actions that need approval.

## Change the conversation settings

| Setting | Default | What it does |
| --- | --- | --- |
| **Typing indicator** | On | People see "typing…" while the agent works, and their message shows as read. |
| **Download media** | On | The agent receives images, documents, and audio people send. When it's off, the agent only gets the caption or a note about the file. |
| **Keep media for** | 30 days | How long n8n keeps the media people send. You can choose from 1 to 365 days. After that, n8n deletes it. |

Select **Save** to apply your changes.

If you remove the channel, n8n keeps the media until you delete the conversation or the agent.

## Change the profile people see

The name, picture, and description people see come from the WhatsApp business profile in Meta. You can't change them in n8n. Select **Edit in WhatsApp Manager** to change them.

Meta reviews a new display name before people see it. See [Meta status messages](#meta-status-messages).

## Choose which actions need approval

Turn on **Ask before certain actions**, then choose the **Actions that need approval**:

* **Send a direct message**
* **Add a reaction**
* **Send a template message**

When you turn on the setting, n8n selects **Send a direct message** and **Send a template message**. If **Send a direct message** needs approval, template messages need approval too.

## Meta status messages

n8n checks the status of the number with Meta every minute while the channel settings are open. If Meta reports a problem, a message appears at the top of the settings and on the channel in the agent.

### Problems that stop the agent

These problems stop the agent from sending messages, and some stop it from receiving them too:

| Message | What it means | What to do |
| --- | --- | --- |
| **Your number can't send messages** | Meta shows the number as disconnected or banned. | Check the number in WhatsApp Manager. |
| **Your number moved to another WhatsApp account** | The number now belongs to a different WhatsApp Business Account. | Select **Set up again** and use a credential for the new account. |
| **Meta can't find your WhatsApp number** | Someone deleted or moved the number, or the credential lost access to it. | Select **Set up again**. |
| **Your number is pending activation** | Meta hasn't activated the number yet. This can take days. | Wait for Meta to activate it. |
| **The display name is in review** | Meta is reviewing the first display name of the number. The agent can't send messages until Meta approves it. | Wait for the review. This can take days. |
| **The display name wasn't approved** | Meta declined the first display name. The agent can't send messages. | Select **Submit a new name** and submit a name in WhatsApp Manager. |

### Problems that limit the agent

The agent can still reply to people with these problems:

| Message | What it means | What to do |
| --- | --- | --- |
| **Your number reached its daily message limit** | Meta pauses messages the agent starts until the limit resets, within 24 hours. | Wait for the limit to reset. |
| **The display name is in review** | Meta is reviewing a new display name. The agent keeps the current name. | Wait for the review. This can take days. |
| **The display name wasn't approved** | Meta declined a new display name. | Select **Submit a new name** to try again. |
| **Your business isn't verified with Meta** | Messages the agent starts reach up to 250 people a day. | Select **Verify your business** and verify it in Meta Business Suite. |
| **Your business is in review with Meta** | Messages the agent starts reach up to 250 people a day until Meta verifies your business. | Wait for the review. |

## Switch to another credential

In **WhatsApp Credential**, pick another credential and select **Save**. You don't need to set up the channel again, as long as the new credential uses the same Meta app and callback URL.

Each credential can connect only one agent. If another agent already uses the credential, n8n shows its name. Disconnect the channel there first, or use a different credential.

## Set up WhatsApp again

If the number moved to another WhatsApp Business Account, or Meta can't find it, select **Set up again** in the status message. n8n asks **Set up WhatsApp again?** Confirm to remove the current connection and its settings. Then repeat the [setup steps](set-up-the-whatsapp-channel.md#steps-to-connect-whatsapp): connect a credential, configure the webhook, and verify it.

The agent can't send or receive WhatsApp messages until you finish the new setup. You need permission to create credentials to see **Set up again**.

## Remove WhatsApp

To disconnect WhatsApp, select **Remove channel** and confirm with **Yes, remove**. Messages already sent stay in WhatsApp. To reconnect later, you set up the channel again.

n8n doesn't change anything in Meta. The number stays on WhatsApp and Meta keeps sending messages to the callback URL, but the agent doesn't reply. To use the number somewhere else, change its callback URL in the [Meta App Dashboard](https://developers.facebook.com/apps) under **WhatsApp** > **Configuration**.

## Troubleshooting

### Credential problems

When n8n checks the credential with Meta, it can show these messages:

| Message starts with | Cause | Fix |
| --- | --- | --- |
| **The credential is missing a field** | One of the four fields is empty. | Add the **Phone Number ID**, **Messaging Account ID**, **Access Token**, and **App Secret**. |
| **This is a temporary token** | The token is the temporary one from **API Setup**, or it expires within 48 hours. | [Create a permanent access token](set-up-the-whatsapp-channel.md#create-a-permanent-access-token). |
| **This credential's access token is from an Employee system user** | The system user has the **Employee** role. | Generate a token from a system user with the **Admin** role. |
| **This credential's access token is missing a WhatsApp permission** | The token doesn't have both WhatsApp permissions. | Generate a new token with `whatsapp_business_management` and `whatsapp_business_messaging`. |
| **This credential's access token can't manage the Messaging account** | The system user doesn't have full control of the WhatsApp Business Account. | Give an **Admin** system user full control of the account, then generate a new token from that user. |
| **Doesn't match a WhatsApp app in Meta** | The IDs, token, or app secret don't belong together. | Check that you used the **Phone Number ID**, not the phone number itself, that the number belongs to the **Messaging Account ID**, and that the **App Secret** is the 32-character value from **App settings** > **Basic**. |
| **Couldn't reach Meta to check the credential** | n8n couldn't connect to Meta. | Select **Check again** in a moment. |
| **You don't have access to this credential** | Someone deleted the credential, or nobody shared it with you. | Pick another credential, or ask its owner to share it with you. |

### Meta only accepts HTTPS callback URLs

Meta only sends messages to HTTPS URLs. On self-hosted n8n, set `N8N_WEBHOOK_URL` to the public HTTPS URL of your instance.

### The callback URL is in a different Meta app than your credential

You pasted the callback URL and verify token into another Meta app. Paste them into **WhatsApp** > **Configuration** in the Meta app that the credential uses.

### The webhook never shows as verified

Check that:

* You selected **Verify and save** in Meta.
* You copied the whole **Callback URL** and **Verify token**.
* Meta can reach your n8n instance over HTTPS.

### The agent doesn't reply

Check that:

* You've published the agent.
* You subscribed to the **messages** webhook field in Meta.
* The channel settings don't show a [Meta status message](#problems-that-stop-the-agent) that stops the agent.

### The agent can't reach someone

If the person hasn't messaged the number in the last 24 hours, the agent can only send a template message. Check that WhatsApp Manager has an approved **Utility** template that fits. See [Template messages](./#template-messages).

In a conversation someone started on WhatsApp, the agent can only message that person. To message other people, use a scheduled task.

### WhatsApp is rate-limiting messages

Meta limits how many messages a number can send, based on its quality rating and messaging limit. n8n tries to send the message up to four times. If WhatsApp still limits it, n8n pauses sending for 15 minutes. Wait, then try again. If it keeps happening, check the number's quality rating in WhatsApp Manager.

### A file wasn't sent to the agent

Files can be up to 10 MB each. Also check that **Download media** is on.

### The agent can't understand voice messages

n8n doesn't transcribe voice messages. It passes them to the agent as audio files, so the agent's model must accept audio input. If the model can't process audio, the agent says so in its reply. Choose a model that supports audio, or ask people to type their messages. See [Voice messages](./#voice-messages).

## Related resources

* [Connect an agent to WhatsApp](./)
* [Set up the WhatsApp channel](set-up-the-whatsapp-channel.md)
