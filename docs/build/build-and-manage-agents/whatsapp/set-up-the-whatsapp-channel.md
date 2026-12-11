---
title: Set up the WhatsApp channel
status: preview
description: >-
  Set up the WhatsApp channel for an n8n agent: create a Meta app and a permanent access token, create the WhatsApp Bot API credential, configure the webhook in Meta, and connect the agent.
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

# Set up the WhatsApp channel

To connect an n8n agent to WhatsApp, you create a Meta app with a phone number, add its details to a credential in n8n, and point the app's webhook at the agent.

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

For how the channel works, see [Connect an agent to WhatsApp](./).

## Prerequisites

Before you start, make sure you have:

* An agent you can edit. Publish it before you test the channel. The channel only runs the published version.
* An n8n instance that Meta can reach over HTTPS. On self-hosted n8n, set `N8N_WEBHOOK_URL` to the public HTTPS URL of your instance.
* A [Meta developer account](https://developers.facebook.com/docs/development/register).
* A business portfolio in [Meta Business Suite](https://business.facebook.com/), formerly called Business Manager.
* A phone number that isn't in use with WhatsApp. If you use the number in the WhatsApp or WhatsApp Business app, delete that account first. To try the channel before you get a number, you can use a test number from Meta.

## Steps to connect WhatsApp

Open the agent, go to **Channels**, and select **Add channel**. Select **Connect** next to **WhatsApp**, then follow these steps:

1. [Create the Meta app](#create-the-meta-app).
2. [Create a permanent access token](#create-a-permanent-access-token).
3. [Create the credential](#create-the-credential).
4. [Configure the webhook](#configure-the-webhook).
5. [Verify the webhook in Meta](#verify-the-webhook-in-meta).
6. [Connect the agent](#connect-the-agent).

### Create the Meta app

If you already have a Meta app with the WhatsApp product, skip this step.

1. Select **Open Meta App Dashboard**, or go to the [Meta App Dashboard](https://developers.facebook.com/apps).
2. Create an app, add the **WhatsApp** product, and connect it to your business portfolio.
3. In **WhatsApp** > **API Setup**, add your phone number and verify it.

### Create a permanent access token

The token on the **API Setup** page is temporary and expires after 24 hours, so n8n doesn't accept it. Create a token for a system user instead:

1. In [Meta Business Suite](https://business.facebook.com/), go to **Settings** > **Users** > **System users**.
2. Add a system user with the **Admin** role. n8n doesn't accept tokens from a system user with the **Employee** role.
3. Assign the Meta app and the WhatsApp Business Account to the system user, with full control.
4. Select **Generate new token**, choose the Meta app, and set the expiry to **Never**.
5. Add the `whatsapp_business_management` and `whatsapp_business_messaging` permissions.
6. Copy the token. Meta only shows it once.

The token can't expire within the next 48 hours, or n8n rejects it.

### Create the credential

In **Create credential**, select **New credential** and fill in the **WhatsApp Bot API** credential:

| Field | Where to find it |
| --- | --- |
| **Access Token** | The permanent system user token from [Create a permanent access token](#create-a-permanent-access-token). |
| **Phone Number ID** | **WhatsApp** > **API Setup** in the Meta app. This is an ID, not the phone number itself. |
| **Messaging Account ID** | The **WhatsApp Business Account ID**, on the same **API Setup** page. |
| **App Secret** | **App settings** > **Basic** in the Meta app. It's a 32-character value. n8n uses it to check that incoming messages come from Meta. |

When you select the credential, n8n checks it with Meta. When the check passes, n8n shows **Credential verified with Meta**. If it fails, n8n shows the reason and a **Check again** button. See [Credential problems](manage-the-whatsapp-channel.md#credential-problems).

Each credential can connect only one agent to WhatsApp. If another agent already uses the credential, disconnect it there, or create a credential for a different phone number.

### Configure the webhook

n8n shows two values to paste into Meta: the **Callback URL** and the **Verify token**. Select **Copy** next to each one.

1. In the Meta app, go to **WhatsApp** > **Configuration**.
2. In the **Webhook** section, select **Edit**.
3. Paste the **Callback URL** and the **Verify token**.

Use the same Meta app that the credential belongs to. The callback URL has this format:

```
https://<your-n8n-domain>/rest/projects/<project-id>/agents/v2/<agent-id>/webhooks/whatsapp
```

The verify token stays the same for each agent, so you can reuse it if you set up the channel again.

If n8n shows **Meta only accepts HTTPS callback URLs**, your instance isn't reachable over HTTPS yet. On self-hosted n8n, set `N8N_WEBHOOK_URL` to the public HTTPS URL of your instance.

### Verify the webhook in Meta

1. In Meta, select **Verify and save**.
2. Next to **Webhook fields**, select **Manage**, and subscribe to **messages**.

n8n waits for Meta and shows **Meta can reach this agent** when the check passes. If n8n shows that the callback URL is in a different Meta app than your credential, paste the values into the Meta app that the credential uses.

### Connect the agent

n8n shows the WhatsApp business profile of the number: the name, picture, and description. People see the same profile in WhatsApp. To change it, edit the profile in WhatsApp Manager.

Select **Connect**. The button is available once the credential and the webhook are both verified. n8n shows **Connected. Send the number a message to try it.**

## Next steps

* Message the number from your phone to try the agent. If it doesn't reply, check that you published the agent.
* To let the agent reach people outside the 24-hour customer service window, create **Utility** templates in WhatsApp Manager. See [Template messages](./#template-messages).
* Review the conversation and approval settings. See [Manage the WhatsApp channel](manage-the-whatsapp-channel.md).

## Related resources

* [Connect an agent to WhatsApp](./)
* [Manage the WhatsApp channel](manage-the-whatsapp-channel.md)
