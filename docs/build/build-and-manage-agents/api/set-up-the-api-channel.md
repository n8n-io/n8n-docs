---
title: Set up the API channel
status: preview
description: >-
  Set up the API channel for an n8n agent: choose who can call the agent, create a Header Auth or JWT Auth credential, copy the endpoint URL, and send the first request.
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

# Set up the API channel

To connect an n8n agent to your app with the API channel, you choose how callers authenticate, copy the agent's endpoint URL, and send `POST` requests to it.

{% hint style="info" %}
**Feature availability**

The API channel is available on:

* **n8n Cloud:** All plans from n8n 2.49.0
* **Self-hosted:** All plans from n8n 2.49.0
{% endhint %}

{% hint style="info" %}
**Preview status**

The API channel for agents is in Preview and may change in future releases. Avoid relying on it in production.
{% endhint %}

For how the channel works and the request format, see [Connect an agent to your app with the API channel](./).

## Prerequisites

Before you start, make sure you have:

* An agent you can edit. Publish it before you send requests. The channel only runs the published version.
* A backend or server-side app that can send HTTP requests. Browser apps can't call the endpoint yet.
* For **Header Auth** or **JWT Auth**, permission to create credentials in the agent's project, or an existing credential in that project. For an agent in a team project, n8n doesn't offer credentials from your personal project.

## Steps to connect the API channel

Open the agent, go to **Channels**, and select **Add channel**. Select **Connect** next to **API**, then follow these steps:

1. [Choose the authentication](#choose-the-authentication).
2. [Copy the endpoint URL](#copy-the-endpoint-url).
3. [Send a test request](#send-a-test-request).

### Choose the authentication

In **Authentication**, choose who can send messages to the agent:

* **None:** anyone with the endpoint URL. n8n shows **Anyone with the URL can send messages to the agent.** Use this only for testing, or for agents whose tools are safe for anyone to use.
* **Header Auth:** callers send a header with a secret value.
* **JWT Auth:** callers send a JSON Web Token that you sign.

For **Header Auth** or **JWT Auth**, pick an existing credential, or select **New credential** to create one:

| Authentication | Credential fields |
| --- | --- |
| **Header Auth** | **Name**: the header name, for example `X-API-Key`. **Value**: the secret your app sends in that header. Use a long, random value. |
| **JWT Auth** | **Key Type**: **Passphrase** or **PEM Key**. For **Passphrase**, enter the **Secret**. For **PEM Key**, enter the **Public Key**; n8n uses it to verify tokens, so your app keeps the private key. **Algorithm**: the algorithm your app signs tokens with, for example `HS256` or `RS256`. |

The credential only checks callers. n8n doesn't use it to call other services. For more about these credentials, see [HTTP Request credentials](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/credentials/httprequest) and [JWT credentials](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/credentials/jwt).

### Copy the endpoint URL

In the **Call the API** step, n8n shows the agent's **Endpoint URL**. Select the copy button next to it. The URL has this format:

```
https://<your-n8n-domain>/agent-webhook/<agent-id>/responses
```

Expand **API quick start** to see example request bodies for sending a message, continuing a conversation, and approving an action.

Select **Done** to connect the channel.

### Send a test request

For JWT Auth, sign a token first. To create one for testing with a **Passphrase** credential, you can use any JWT library. For example, in Node.js with the `jsonwebtoken` package:

```javascript
import jwt from 'jsonwebtoken';

// Use the same secret and algorithm as the JWT Auth credential.
// An expiry is optional. If the token has one, n8n checks it.
const token = jwt.sign({ sub: 'my-backend' }, '<passphrase-secret>', {
	algorithm: 'HS256',
	expiresIn: '5m',
});
```

Send a message from your terminal. Pick the example that matches your authentication:

{% tabs %}
{% tab title="None" %}
```bash
curl -X POST "https://<your-n8n-domain>/agent-webhook/<agent-id>/responses" \
	-H "Content-Type: application/json" \
	-d '{ "input": "Hello" }'
```
{% endtab %}

{% tab title="Header Auth" %}
```bash
# Use the Name and Value from your Header Auth credential
curl -X POST "https://<your-n8n-domain>/agent-webhook/<agent-id>/responses" \
	-H "Content-Type: application/json" \
	-H "<header-name>: <header-value>" \
	-d '{ "input": "Hello" }'
```
{% endtab %}

{% tab title="JWT Auth" %}
```bash
# Sign the token with the secret or private key that matches your JWT Auth credential
curl -X POST "https://<your-n8n-domain>/agent-webhook/<agent-id>/responses" \
	-H "Content-Type: application/json" \
	-H "Authorization: Bearer <signed-jwt>" \
	-d '{ "input": "Hello" }'
```
{% endtab %}
{% endtabs %}

The response contains the agent's reply in `output[0].content[0].text` and a conversation ID in `conversation.id`. If you get an error, see [Error codes](manage-the-api-channel.md#error-codes).

## Next steps

* Send the `conversation.id` from each response with the next message to continue the conversation. See [Conversations](./#conversations).
* If the agent has tools that require approval, handle the approval requests in your app. See [Approvals](./#approvals).
* To change the authentication or remove the channel, see [Manage the API channel](manage-the-api-channel.md).

## Related resources

* [Connect an agent to your app with the API channel](./)
* [Manage the API channel](manage-the-api-channel.md)
