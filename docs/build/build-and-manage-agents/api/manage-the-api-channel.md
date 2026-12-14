---
title: Manage the API channel
status: preview
description: >-
  Manage the API channel for an n8n agent: change the authentication or credential, remove the channel, configure self-hosted instances, and fix errors.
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

# Manage the API channel

After you connect the API channel, you change it in the channel settings. Open the agent, go to **Channels**, and select **API**.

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

The channel settings show:

* **Authentication:** who can send messages to the agent, and the credential that checks them.
* **Endpoint URL:** the URL your app sends requests to.
* **API quick start:** example request bodies for messages, conversations, and approvals.

## Change the authentication or credential

1. In **Authentication**, choose **None**, **Header Auth**, or **JWT Auth**.
2. For **Header Auth** or **JWT Auth**, pick a credential or select **New credential**. If you change the authentication, n8n clears a credential of the other type.
3. Select **Save**.

The change applies to the next request. If you turn on authentication or switch the credential, update your app at the same time. Otherwise requests fail with a `401` or `403` error.

To rotate a secret, edit the credential itself: change the header **Value**, or the JWT **Secret** or **Public Key**. Every agent that uses the credential picks up the change. You can use one credential for the API channel of several agents.

## Duplicate or import an agent with an API channel

When you duplicate an agent or import it from JSON, the API channel in the copy needs setup before it works. Open the copy's channels, finish the [API channel setup](set-up-the-api-channel.md#steps-to-connect-the-api-channel), and update your app to use the copy's endpoint URL. Each agent has its own endpoint URL.

If you import JSON into an agent that already has a connected API channel, n8n keeps that connection.

## Remove the API channel

To disconnect the API channel, select **Disconnect**. n8n asks **Remove API?** Confirm with **Yes, remove**.

After you remove the channel, requests to the endpoint URL get a `404` error with the code `agent_not_found`. To reconnect later, set up the channel again. The endpoint URL stays the same, because it depends on the agent.

## Self-hosted configuration

The API channel needs your n8n instance to be reachable from your app. On self-hosted n8n, these environment variables change how the channel works:

| Variable | Default | Description |
| --- | --- | --- |
| `N8N_AGENT_WEBHOOK_URL` | - | The base URL for the endpoint URL. When unset, n8n uses the editor base URL, then the webhook URL. Only main instances serve the endpoint, so set this when your webhook URL points at webhook processes. |
| `N8N_ENDPOINT_AGENT_WEBHOOK` | `agent-webhook` | The path segment of the endpoint URL. |
| `N8N_AGENTS_WEBHOOK_CHANNEL_RATE_LIMIT` | `300` | The most requests one IP address can send to the API channel in five minutes. Each main instance counts separately. Set to `0` to turn off the limit, for example when one backend sends the requests of all your users. |

For other agent settings, see [Enable agents](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/set-up-n8n-assistant#enable-agents).

## Error codes

Errors use OpenAI's error format, with the code in `error.code`:

```json
{
	"error": {
		"message": "This approval is no longer pending. It may have expired or already been decided.",
		"type": "not_found_error",
		"code": "approval_not_found",
		"param": null
	}
}
```

| Status | Code | Cause | Fix |
| --- | --- | --- | --- |
| `400` | `invalid_request` | `input` is missing or empty, `conversation` has the wrong type, or a decision is missing `approved`. Also returned for `"scope": "session"` on an action that doesn't support it. | Check the body against [Send a message](./#send-a-message) or [Send a decision](./#send-a-decision). `error.param` names the field. |
| `400` | `unsupported_parameter` | The request sets `"stream": true`. | Remove `stream`, or set it to `false`. |
| `400` | `invalid_json` | The body isn't valid JSON. | Send valid JSON with `Content-Type: application/json`. |
| `401` | `missing_credentials` | The request doesn't have the header from the Header Auth credential. | Add the header. Check the header name matches the credential's **Name**. |
| `401` | `missing_token` | The request doesn't have an `Authorization: Bearer <token>` header. | Add the header with a signed JWT. |
| `403` | `invalid_credentials` | The header value doesn't match the credential's **Value**. | Send the exact value from the credential. |
| `403` | `invalid_token` | The JWT doesn't verify: wrong secret or key, wrong algorithm, or the token expired. | Sign the token with the credential's secret or private key and **Algorithm**. Check the `exp` and `nbf` claims. |
| `404` | `agent_not_found` | No published agent has an API channel at this URL. | Publish the agent, check the API channel is connected, and check agents are on in **Instance settings > Agents**. |
| `404` | `conversation_not_found` | n8n doesn't know the conversation ID. | Send a `conversation.id` from an earlier response, or leave out `conversation` to start a new conversation. |
| `404` | `approval_not_found` | The approval isn't pending anymore. Someone already decided it, it expired, or a new message canceled it. | Send the next message, or use the approval URL from the latest response. |
| `404` | `unknown_route` | The URL or method is wrong. | Send a `POST` request to the endpoint URL, which ends in `/responses`. |
| `409` | `conversation_busy` | The agent is still answering an earlier message in the same conversation. | Wait for the earlier response, then send the next message. |
| `409` | `approval_pending` | An action in the conversation is still waiting for a decision. | Send a decision to the approval URL first. |
| `429` | - | The IP address sent too many requests. The body is `{ "message": "Too many requests" }`, not the OpenAI error format. | Wait and try again. On self-hosted n8n, raise or turn off the limit with `N8N_AGENTS_WEBHOOK_CHANNEL_RATE_LIMIT`. |
| `500` | `credential_unavailable` | The channel's credential was deleted, is incomplete, or a JWT Auth credential uses the `none` algorithm. | Pick a working credential in the channel settings. For JWT Auth, choose a signing algorithm, not `none`. |
| `500` | `agent_error` | The agent failed while answering, for example because the model provider returned an error. | Check the session in the agent's **Sessions** tab and the n8n logs. |
| `500` | `input_not_supported` | A tool asked for input other than approve or deny, which the API channel can't give. n8n cancels the action. | Use a tool that only needs approval, or reach the agent through another channel. |

## Troubleshooting

### The agent doesn't answer

Check that:

* You've published the agent. Requests to an unpublished agent get `404` with `agent_not_found`.
* The request goes to the full endpoint URL, ending in `/responses`.
* Your HTTP client's timeout is long enough for the agent to finish. If the client closes the connection, n8n stops the run.

### Requests from a browser fail

Browser apps can't call the endpoint yet. Send requests from your backend instead. This also keeps credentials out of the browser.

### The OpenAI SDK returns 404

Set the SDK's base URL to the endpoint URL without `/responses`. The SDK adds `/responses` itself.

### The agent forgets earlier messages

Send the `conversation.id` from the previous response with each new message. Without it, each message starts a new conversation.

## Related resources

* [Connect an agent to your app with the API channel](./)
* [Set up the API channel](set-up-the-api-channel.md)
