---
title: Custom Model Endpoint node documentation
description: >-
  Learn how to use the Custom Model Endpoint node in n8n. Follow technical
  documentation to integrate the Custom Model Endpoint node into your workflows.
layout:
  description:
    visible: false
---

# Custom Model Endpoint node

Use the **Custom Model Endpoint** node to send a prompt to any endpoint that speaks the OpenAI API, such as an AI gateway, an API management proxy, or a self-hosted model. Examples include LiteLLM, Portkey, Kong AI Gateway, Azure API Management, vLLM, and NVIDIA NIM.

The node has one job, messaging a model, so there's no operation to choose.

{% hint style="info" %}
**Feature availability**

The **Custom Model Endpoint** node is available from n8n 3.5.0. No n8n 2.x release includes it.
{% endhint %}

On this page, you'll find the node parameters for the Custom Model Endpoint node and links to more resources.

{% hint style="info" %}
**Credentials**

Refer to the [Custom Model Endpoint credentials documentation](../credentials/custommodelendpoint.md) for authentication information for this node.
{% endhint %}

Use this node when you want a single call in a workflow. To give an AI Agent a model on the same endpoint, use the [Custom Endpoint Chat Model](../cluster-nodes/sub-nodes/n8n-nodes-langchain.lmchatcustomendpoint.md) sub-node instead.

## Node parameters

### Authentication

Choose whether the node uses a **Custom Model Endpoint** credential or an existing **OpenAI** credential. An OpenAI credential works so you can move an existing workflow without rebuilding its credential first, but it can only send a Bearer token and one custom header.

### Model

The model to send the prompt to, as your gateway names it.

**By ID** is the default: type the model name. Use **From List** to pick from the models your gateway reports, which only works when the gateway serves a compatible `GET /models`. Not every gateway serves that route, which is why typing the ID stays the default.

Model names differ between gateways. The same underlying model might be `gpt-4o` on one gateway and `openai/gpt-4o` on another, so changing gateway can mean changing this field too.

### API Format

{% hint style="info" %}
**Feature availability**

The **API Format** field and **Responses** mode of the **Custom Model Endpoint** node are available from n8n 3.6.0. No n8n 2.x release includes them.
{% endhint %}

Which API of your gateway to call:

- **Chat Completions**: the default. The node sends the request to `/chat/completions` and takes a list of **Messages**.
- **Responses**: the node sends the request to `/responses` and takes one **Instructions** field and one **Input** field. Not every gateway serves `/responses`, so check that yours does.

The choice changes which fields and node options apply, and n8n hides the ones that don't apply to your choice. A node saved before n8n 3.6.0 uses **Chat Completions**.

On **Responses**:

- The OpenAI built-in tools aren't available.
- A tool definition in **Extra Body** uses the flat Responses shape. See [Extra Body](#extra-body) for an example.

### Messages

The conversation to send, in order. Each message has a **Role** of **System**, **User**, or **Assistant**, and its **Content**.

The node drops messages with empty content, and won't call the gateway with nothing to send.

Only on **Chat Completions**. On **Responses**, use **Instructions** and **Input** instead.

### Instructions

How the model should behave, sent as `instructions` in the request. Optional. When you leave it empty, n8n doesn't send it.

Only on **Responses**, available from n8n 3.6.0.

### Input

The prompt to send, sent as `input` in the request. Required. The node won't call the gateway when **Input** is empty.

**Instructions** and **Input** take text. An expression that resolves to an object fails the item with an error.

Only on **Responses**, available from n8n 3.6.0. On **Chat Completions**, use **Messages** instead.

### Headers

Headers for this request only. Values accept expressions, so they can differ per item:

```text
Name:  x-request-source
Value: {{ $json.department }}
```

Headers your gateway needs on every call belong on the credential instead, as **Gateway Headers**. n8n encrypts those and sends them on the model list as well. They don't travel on the OAuth2 token request.

### Extra Body

JSON merged into the request body, for fields your gateway or provider accepts that this node has no field for. Tool definitions go here. Write them in the shape of the **API Format** you chose.

On **Chat Completions**, the function details sit in a nested `function` object:

```json
{
	"tools": [
		{
			"type": "function",
			"function": { "name": "get_weather", "parameters": {} }
		}
	]
}
```

On **Responses**, the shape is flat. The function details sit next to `type`:

```json
{
	"tools": [
		{
			"type": "function",
			"name": "get_weather",
			"parameters": {}
		}
	]
}
```

### Send n8n Context Headers

On by default. Sends three headers so your gateway can attribute usage and cost:

- `x-n8n-workflow-id`
- `x-n8n-workflow-name`
- `x-n8n-execution-id`

A header is only sent when it has a value. n8n URL-encodes a workflow name that contains non-English characters, so it won't break the request.

The project ID isn't sent, because a node can't read the project it belongs to. To send a project name, add it as a gateway header on the credential or as a per-request header in **Headers**.

## Node options

Use these options to further refine the node's behavior. Some options apply to one **API Format** only, and n8n hides the ones that don't apply to your choice. The **Responses** options are available from n8n 3.6.0.

### Frequency Penalty

Use this option to control the chance of the model repeating itself. Higher values reduce the chance of the model repeating itself.

Only on **Chat Completions**.

### Max Completion Tokens

The cap on the tokens generated, sent as `max_completion_tokens`.

Only on **Chat Completions**. On **Responses**, use **Max Output Tokens** instead.

### Max Output Tokens

The cap on the tokens generated, sent as `max_output_tokens`.

Only on **Responses**, available from n8n 3.6.0.

### Maximum Number of Tokens

The cap on the tokens generated, sent as `max_tokens`.

**Max Completion Tokens** and **Maximum Number of Tokens** both exist because a gateway in front of several providers may accept only one of the two, whatever the model name suggests. Set whichever your gateway expects, or use **Extra Body** for a field neither covers.

Only on **Chat Completions**. On **Responses**, use **Max Output Tokens** instead.

### Metadata

Key-value pairs stored on the response, for your own filtering later. Enter a JSON object. Every value must be text, so put numbers and `true` or `false` in quotes:

```json
{
	"run": "nightly",
	"batch": "42"
}
```

Only on **Responses**, available from n8n 3.6.0.

### Presence Penalty

Use this option to control the chance of the model talking about new topics. Higher values increase the chance of the model talking about new topics.

Only on **Chat Completions**.

### Previous Response ID

The ID of the response to continue from, so the model keeps the thread. n8n sends it as `previous_response_id`. This works only when the gateway kept that response. See [Store Response](#store-response).

Only on **Responses**, available from n8n 3.6.0.

### Reasoning Summary

Ask a reasoning model to summarize its reasoning. Choose **Auto**, **Concise**, or **Detailed**. Not every model or gateway serves one.

Only on **Responses**, available from n8n 3.6.0.

### Sampling Temperature

Use this option to control the randomness of the sampling process. A higher temperature creates more diverse sampling, but increases the risk of hallucinations.

### Seed

Ask the provider to sample deterministically. Not every provider honors it.

Only on **Chat Completions**.

### Stop Sequences

Comma-separated strings that end the answer when the model produces one.

Only on **Chat Completions**.

### Store Response

Whether the gateway may keep the response, so a later call can refer to it. When you add this option, it starts off.

When you add this option and turn it on, n8n sends `store: true`. When you add this option and leave it off, n8n sends `store: false`. When you don't add this option, n8n doesn't send `store`, and your gateway's own default applies.

A later call can continue a response with **Previous Response ID** only if the gateway kept that response. For a response you plan to continue, turn this option on, or leave it out if your gateway keeps responses by default.

Only on **Responses**, available from n8n 3.6.0.

### Timeout

How long one request may take, in milliseconds.

### Top P

Use this option to set the probability the completion should use. Use a lower value to ignore less probable options. Change this or the temperature, not both.

### Truncation

What to do when the conversation outgrows the context window. **Auto** drops items from the middle. **Disabled** fails the request.

Only on **Responses**, available from n8n 3.6.0.

## Output

The node outputs one item per input item:

| Field | Description |
| --- | --- |
| `text` | The answer, or an empty string when the model returned none. On **Responses**, n8n joins the text parts of the answer into one string |
| `finishReason` | Only on **Chat Completions**. Why the model stopped, as the gateway reported it |
| `status` | Only on **Responses**, in place of `finishReason`. The status of the response, as the gateway reported it, or `null` when the gateway sent none |
| `refusal` | The model's refusal, on both API formats. Only present when the model refused |
| `toolCalls` | The tool calls the model made. Only present when it made one. On **Responses**, these are the `function_call` and `custom_tool_call` items of the answer |
| `response` | The gateway's full response, unchanged |

The `status` and `refusal` fields are available from n8n 3.6.0.

The node reports token usage into the execution metadata, the same as the other AI nodes.

From n8n 3.6.0, the node fails the item when the gateway answers with an error in place of an answer, or with a `failed` status on **Responses**. The error carries the gateway's own reason when it gives one. Before n8n 3.6.0, the node passed such an answer on as a normal item instead.

When you set **On Error** to **Continue**, a failed item becomes an item with one `error` field that holds the error message. The node still outputs one item per input item.

The node doesn't stream. It reads the whole answer before it passes the item on, so `stream` in **Extra Body** gives you an error rather than a partial answer. To stream an answer, give an **AI Agent** the [**Custom Endpoint Chat Model**](../cluster-nodes/sub-nodes/n8n-nodes-langchain.lmchatcustomendpoint.md) sub-node.

## Templates and examples

[Search all templates](https://n8n.io/workflows/) for workflows you can adapt.

## Related resources

Refer to the OpenAI API reference for the request and response format these endpoints follow: [Chat Completions](https://platform.openai.com/docs/api-reference/chat) for the default format, and [Responses](https://platform.openai.com/docs/api-reference/responses) when you set **API Format** to **Responses**.

To move an existing workflow from the OpenAI node with a Base URL override, see [Moving from the OpenAI node with a custom Base URL](../credentials/custommodelendpoint.md#moving-from-the-openai-node-with-a-custom-base-url).

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/96ifDzfcUuwOyYrubZUt/" %}

{% hint style="info" %}
**The HTTP Request node can't reuse this credential**

The **Custom Model Endpoint** node and the **Custom Endpoint Chat Model** sub-node sign their own requests, so a **Custom Model Endpoint** credential sends no authentication when another node uses it. With **OAuth2 Client Credentials**, nothing else performs the token exchange either. To call another route on your gateway, build a separate credential for the **HTTP Request** node.
{% endhint %}

## Common issues

Here are some common errors and issues with the Custom Model Endpoint node and steps to resolve or troubleshoot them.

### `This gateway does not publish a model list`

The gateway doesn't serve a compatible `GET /models`. Not every gateway does, so this isn't always a fault. If your gateway does serve a model list, check that **Base URL** matches the API path, including a version segment such as `/v1` when the gateway requires one. Otherwise switch **Model** to **By ID** and type the name your gateway uses.

### `This node has no message to send`

Every **Messages** row has empty **Content**. The node drops empty rows and won't call the gateway with nothing to send.

### `This node has no input to send`

**API Format** is **Responses** and **Input** is empty, or holds only spaces. If **Input** uses an expression, check that it resolves to text for every item. **Responses** mode is available from n8n 3.6.0.

### `The "Input" field needs text`

An expression in **Input** resolves to an object. The same error names **Instructions** when that field resolves to an object. Change the expression so it resolves to text, for example by picking one field of the object. **Responses** mode is available from n8n 3.6.0.

### `The "Metadata" field needs text for every value`

A value in the **Metadata** option isn't text. The error details name the first key whose value isn't text. `<key>` changes with your input:

```text
"<key>" is not text. The endpoint stores metadata as strings.
```

Put the value in quotes, for example `"batch": "42"` instead of `"batch": 42`. **Responses** mode is available from n8n 3.6.0.

### `The gateway did not answer with a response`

**API Format** is **Responses**, and the gateway answered with something other than a Responses answer, such as an HTML page, an empty body, or a list. Check that the credential's **Base URL** serves `/responses`. If your gateway doesn't serve it, set **API Format** to **Chat Completions**. **Responses** mode is available from n8n 3.6.0.

### `The gateway did not finish the answer`

The gateway answered with an error in place of an answer, or with a `failed` status on **Responses**. When the gateway states a reason, the error shows that reason instead of this message. Check the reason with your gateway. This check is available from n8n 3.6.0, on both API formats.

### `The credential has no usable Base URL`

**Base URL** on the credential is empty, or isn't an absolute `http` or `https` URL.

### The gateway doesn't recognize the model name

Gateways name models differently. Check the name against your gateway's own catalog rather than the provider's.

### Tool calling returns an error from the provider

Put the tool definitions in **Extra Body** in the shape your provider expects. When the provider behind your gateway doesn't support tool calling, you get the provider's own error rather than a silent failure.

### The request fails with a 404

Check the credential's **Base URL** includes the version segment your gateway expects. The node appends the route of the **API Format** to whatever you set: `/chat/completions` on **Chat Completions**, or `/responses` on **Responses**.

If the **Base URL** is right and only **Responses** fails with a 404, your gateway might not serve `/responses`. Set **API Format** to **Chat Completions**. **Responses** mode is available from n8n 3.6.0.
