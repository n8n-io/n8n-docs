---
title: Connect an agent to your app with the API channel
status: preview
description: >-
  Connect an n8n agent to your own app or backend with the API channel. Covers how the channel works, the request and response format, conversations, approvals, and limitations.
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

# Connect an agent to your app with the API channel

The API channel lets your own app or backend send a message to an n8n agent over HTTP and get the agent's reply in the same response.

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

You connect the API channel by choosing an authentication method and copying the agent's endpoint URL. See [Set up the API channel](set-up-the-api-channel.md) for the steps.

## How the API channel works

The API channel uses a subset of [OpenAI's Responses API format](https://platform.openai.com/docs/api-reference/responses). Your app sends a `POST` request with a text message, and n8n answers when the agent finishes.

When your app sends a message:

1. n8n checks the request against the channel's authentication.
2. n8n runs the published version of the agent.
3. The agent works through its reasoning loop: it can call tools, search its knowledge base, or hand off to sub-agents.
4. n8n returns the agent's final answer and a conversation ID in the HTTP response.

Because the format follows the Responses API, you can call the channel from an OpenAI SDK. Use the endpoint URL without `/responses` as the SDK's base URL. See [Call the agent from an OpenAI SDK](#call-the-agent-from-an-openai-sdk).

{% hint style="info" %}
**Publish the agent first**

The API channel runs the published version of the agent. Until you publish the agent, requests get a `404` error with the code `agent_not_found`.
{% endhint %}

## Who can call the agent

The channel's **Authentication** setting decides who can send messages:

| Authentication | Credential | What each request needs |
| --- | --- | --- |
| **None** | None | Nothing. Anyone with the endpoint URL can message the agent. |
| **Header Auth** | Header Auth | A header with the name and value from the credential. |
| **JWT Auth** | JWT Auth | An `Authorization: Bearer <token>` header with a JSON Web Token signed with the credential's secret or key. |

With **None**, anyone who has the endpoint URL can message the agent and use its tools. Use **None** only for testing, or for agents whose tools are safe for anyone to use.

For **JWT Auth**, n8n verifies the token's signature with the credential's algorithm. For a **PEM Key** credential, n8n uses only the public key. If the token has an expiry (`exp`) or not-before (`nbf`) claim, n8n checks it too.

## Endpoint URL

Each agent has one endpoint URL:

```
https://<your-n8n-domain>/agent-webhook/<agent-id>/responses
```

Copy the exact URL from the channel settings. On self-hosted n8n, the domain and the `agent-webhook` path can differ. See [Self-hosted configuration](manage-the-api-channel.md#self-hosted-configuration).

## Send a message

Send a JSON body with the message in `input`:

{% code title="Request body" %}
```json
{
	"input": "What's the status of order 1042?"
}
```
{% endcode %}

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `input` | String | Yes | The message to the agent. It can't be empty. |
| `conversation` | String, or object with `id` | No | The ID of an existing conversation, either `"<conversation-id>"` or `{ "id": "<conversation-id>" }`. Leave it out to start a new conversation. |
| `stream` | Boolean | No | Must be `false` or left out. Streaming isn't supported. |

n8n ignores other fields, such as `model` or `instructions`. The agent always uses its own model and instructions.

For example, with `curl` and Header Auth:

```bash
curl -X POST "https://<your-n8n-domain>/agent-webhook/<agent-id>/responses" \
	-H "Content-Type: application/json" \
	-H "<header-name>: <header-value>" \
	-d '{ "input": "What'\''s the status of order 1042?" }'
```

## The response

A successful response has the status `200` and this shape:

{% code title="Response body" %}
```json
{
	"id": "resp_2b7e1c94-5f0a-4d3e-9a61-8c2f4b7d1e03",
	"object": "response",
	"created_at": 1765720800,
	"status": "completed",
	"model": "n8n-agent",
	"conversation": {
		"id": "6f9c2d1a-3b4e-4f5a-8c7d-0e1f2a3b4c5d"
	},
	"output": [
		{
			"type": "message",
			"id": "msg_a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c5d",
			"status": "completed",
			"role": "assistant",
			"content": [
				{
					"type": "output_text",
					"text": "Order 1042 shipped yesterday and arrives on Thursday.",
					"annotations": []
				}
			]
		}
	]
}
```
{% endcode %}

* `output[0].content[0].text` holds the agent's answer: the text it wrote after its last tool call. Text the agent wrote before calling tools isn't included.
* `conversation.id` identifies the conversation. Send it with the next message to continue.
* `model` is always `n8n-agent`. The response doesn't reveal which model the agent uses.
* If an action needs approval, `output` also contains one `approval_request` item for each action. See [Approvals](#approvals).

## Conversations

Each request without a `conversation` starts a new conversation. n8n creates the conversation ID and returns it in `conversation.id`. To continue, send that ID with the next message:

```json
{
	"input": "And when does order 1043 arrive?",
	"conversation": "6f9c2d1a-3b4e-4f5a-8c7d-0e1f2a3b4c5d"
}
```

The agent remembers earlier messages in the conversation. You can't choose your own conversation IDs: an ID that n8n didn't create gets a `404` error with the code `conversation_not_found`.

A conversation handles one message at a time. If you send a message while the agent is still answering in the same conversation, you get a `409` error with the code `conversation_busy`. Different conversations run in parallel.

API conversations appear in the agent's **Sessions** tab, with **API** as the origin.

## Approvals

If the agent calls a tool that requires approval, the run pauses and the response asks your app for a decision. To set which tools need approval, see [Approve tool calls](../#approve-tool-calls). The API channel has no approval setting of its own.

### Approval requests in the response

The response contains a message item, then an `approval_request` item for each action that waits. The message text can be empty, because the agent pauses as soon as it calls the tool:

{% code title="Response body (output only)" %}
```json
{
	"output": [
		{
			"type": "message",
			"role": "assistant",
			"content": [
				{
					"type": "output_text",
					"text": "",
					"annotations": []
				}
			]
		},
		{
			"type": "approval_request",
			"id": "call_8f3a2b1c",
			"name": "send_email",
			"display_name": "Send email",
			"arguments": "{\"to\":\"ana@example.com\",\"subject\":\"Your order shipped\"}",
			"supports_session_approval": true,
			"url": "https://<your-n8n-domain>/agent-webhook/<agent-id>/approvals/<conversation-id>/<run-id>/<tool-call-id>"
		}
	]
}
```
{% endcode %}

| Field | Description |
| --- | --- |
| `id` | The ID of the tool call. |
| `name` | The tool's name. |
| `display_name` | The tool's display name, or its name if it has none. |
| `arguments` | The arguments the agent wants to use, as a JSON string. |
| `supports_session_approval` | Whether you can approve this tool for the rest of the conversation. |
| `url` | The URL to send your decision to. |

### Send a decision

Send a `POST` request to the approval request's `url`, with the same authentication as the message:

{% code title="Approve once" %}
```json
{
	"approved": true
}
```
{% endcode %}

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `approved` | Boolean | Yes | `true` to run the action, `false` to deny it. |
| `scope` | String | No | `once` (default) or `session`. With `session`, the agent can use the tool for the rest of the conversation without asking again. Only allowed when `supports_session_approval` is `true`. |
| `reason` | String | No | Why you denied the action. The agent reads it and can explain the denial in its reply. |

{% code title="Approve the tool for the rest of the conversation" %}
```json
{
	"approved": true,
	"scope": "session"
}
```
{% endcode %}

{% code title="Deny the action and tell the agent why" %}
```json
{
	"approved": false,
	"reason": "Don't email customers outside business hours."
}
```
{% endcode %}

The response to a decision has the same shape as a message response. It contains the agent's next reply, or the next approval request. If the first response had several approval requests, send a decision for each one until `output` has no `approval_request` items.

### Send a new message instead of a decision

If you send a new message to the conversation instead of a decision, the waiting action doesn't run. The agent answers the new message. The old approval URL then returns a `404` error with the code `approval_not_found`.

## Call the agent from an OpenAI SDK

OpenAI SDKs can call the API channel. Set the base URL to the endpoint URL without `/responses`. n8n ignores the `model` value, but some SDKs require one.

{% tabs %}
{% tab title="Python" %}
```python
from openai import OpenAI

client = OpenAI(
	base_url="https://<your-n8n-domain>/agent-webhook/<agent-id>",
	# JWT Auth: the SDK sends the API key as a Bearer token, so pass the signed JWT here.
	# Header Auth: pass any value here and add the header with default_headers.
	api_key="<signed-jwt>",
)

first = client.responses.create(model="n8n-agent", input="What's the status of order 1042?")
print(first.output_text)

# Continue the same conversation
follow_up = client.responses.create(
	model="n8n-agent",
	input="And order 1043?",
	conversation=first.conversation.id,
)
print(follow_up.output_text)
```
{% endtab %}

{% tab title="Node.js" %}
```javascript
import OpenAI from 'openai';

const client = new OpenAI({
	baseURL: 'https://<your-n8n-domain>/agent-webhook/<agent-id>',
	// Header Auth: send the credential's header with every request.
	apiKey: 'unused',
	defaultHeaders: { '<header-name>': '<header-value>' },
});

const first = await client.responses.create({ model: 'n8n-agent', input: "What's the status of order 1042?" });
console.log(first.output_text);

// Continue the same conversation
const followUp = await client.responses.create({
	model: 'n8n-agent',
	input: 'And order 1043?',
	conversation: first.conversation.id,
});
console.log(followUp.output_text);
```
{% endtab %}
{% endtabs %}

Approval requests aren't part of OpenAI's format, and OpenAI SDKs have no method for the approval URL. To handle approvals, read the `approval_request` items from `output` and send each decision with a plain HTTP request.

## Errors

Errors use OpenAI's error format:

```json
{
	"error": {
		"message": "Unknown conversation",
		"type": "not_found_error",
		"code": "conversation_not_found",
		"param": "conversation"
	}
}
```

For the full list of error codes and fixes, see [Error codes](manage-the-api-channel.md#error-codes).

## Limitations

* Streaming isn't supported. n8n returns the reply when the agent finishes.
* Requests only accept text in `input`. You can't send files or images.
* Browser apps can't call the endpoint yet. Call it from a backend or server-side app.
* If your app closes the connection before the agent finishes, n8n stops the run.
* Each agent has one API connection and one endpoint URL.
* Episodic memory doesn't apply to API conversations. The agent remembers earlier messages in the same conversation, but not context from other conversations.
* The agent can't start background tasks that report back later, because n8n has no way to reach your app after the response.
* Approvals only support approve or deny. A tool that asks for other input stops the run with a `500` error and the code `input_not_supported`.

## In this section

* [Set up the API channel](set-up-the-api-channel.md): choose the authentication, create a credential, and send the first request.
* [Manage the API channel](manage-the-api-channel.md): change the authentication, remove the channel, configure self-hosted instances, and fix errors.

## Related resources

* [Build and manage agents](../)
* [Guardrails and approvals](../guardrails-and-approvals.md)
* [Connect an agent to Microsoft Teams](../microsoft-teams/README.md)
* [Connect an agent to WhatsApp](../whatsapp/README.md)
