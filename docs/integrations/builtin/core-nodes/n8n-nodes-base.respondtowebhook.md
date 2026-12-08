---
title: Respond to Webhook
contentType:
  - integration
  - reference
priority: critical
nodeTitle: Respond to Webhook
originalFilePath: integrations/builtin/core-nodes/n8n-nodes-base.respondtowebhook.md
originalUrl: >-
  https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.respondtowebhook
url: >-
  https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.respondtowebhook
description: >-
  Documentation for the Respond to Webhook node in n8n, a workflow automation
  platform. Includes guidance on usage, and links to examples.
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

# Respond to Webhook

Use the Respond to Webhook node to control the response to incoming webhooks. This node works with the [Webhook](n8n-nodes-base.webhook/README.md) node.

{% hint style="info" %}
**Runs once for the first data item**

The Respond to Webhook node runs once, using the first incoming data item. Refer to [Return more than one data item](n8n-nodes-base.respondtowebhook.md#return-more-than-one-data-item-deprecated) for more information.
{% endhint %}

## Node versions

This page describes **node version 1.5**, the default for new **Respond to Webhook** nodes from n8n 1.123.0. Each node keeps the node version it was added with. You can find a node's version at the bottom of its **Settings** tab.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [1.5](#node-version-1.5) | Default | n8n 1.103.0 | Added | Streams the response when the trigger uses streaming. |
| [1.4](#node-version-1.4) | Supported | n8n 1.96.0 | Added, Connections changed | The **Response** output is optional, and off by default. |
| [1.3](#node-version-1.3) | Supported | n8n 1.94.0 | Output changed, Connections changed | Adds a second output with the response sent to the webhook. |
| [1.2](#node-version-1.2) | Supported | n8n 1.90.0 | Behavior changed | **Respond With** can't be an expression. |
| [1.1](#node-version-1.1) | Supported | n8n 1.36.0 | Behavior changed | Stops with an error if the workflow has no **Webhook** node before it. |
| [1](#node-version-1) | Supported | n8n 0.148.0 | Initial | First node version. |

Status values:

* **Default**: new nodes get this version. Use it unless you have a reason not to.
* **Supported**: existing workflows run. You can't change the node version of an existing node in the editor. To use a newer node version, add a new node and set it up again.
* **Deprecated**: existing workflows run, but you can't add or edit a node on this version while your instance blocks deprecated nodes. Refer to [Deprecated and versioned nodes](../deprecated-nodes.md).
* **Removed**: the node version no longer exists in current n8n releases.

### Choose a node version

* **New workflows**: use node version 1.5.
* **Existing workflows on node version 1 to 1.4**: to use node version 1.5, add a new **Respond to Webhook** node and set it up again. Check these in the new node:
    * If the old node is on node version 1 or 1.1 and **Respond With** uses an expression, pick a fixed value. From node version 1.2, **Respond With** doesn't accept an expression.
    * If the old node is on node version 1.3 and you use its **Response** output, turn on **Enable Response Output Branch** to get that output back.
* **Self-hosted instance on an older n8n release**: you can only use node versions available in your release. Compare your n8n version with the **Available from** column.

## How to use Respond to Webhook <a href="#how-to-use-respond-to-webhook" id="how-to-use-respond-to-webhook"></a>

To use the Respond to Webhook node:

1. Add a [Webhook](n8n-nodes-base.webhook/README.md) node as the trigger node for the workflow.
2. In the Webhook node, set **Respond** to **Using 'Respond to Webhook' node**.
3. Add the Respond to Webhook node anywhere in your workflow. If you want it to return data from other nodes, place it after those nodes.

From node version 1.1, the node stops with the error "No Webhook node found in the workflow" if no **Webhook**, **Form Trigger**, **Chat Trigger**, or **Wait** node comes before it.

## Node parameters <a href="#node-parameters" id="node-parameters"></a>

These parameters apply to node version 1.5. Configure the node behavior using these parameters.

### Respond With <a href="#respond-with" id="respond-with"></a>

Choose what data to send in the webhook response.

* **All Incoming Items**: Respond with all the JSON items from the input.
* **Binary File**: Respond with a binary file defined in **Response Data Source**.
* **First Incoming Item**: Respond with the first incoming item's JSON.
* **JSON**: Respond with a JSON object defined in **Response Body**.
* **JWT Token**: Respond with a JSON Web Token (JWT).
* **No Data**: No response payload.
* **Redirect**: Redirect to a URL set in **Redirect URL**.
* **Text**: Respond with text set in **Response Body**. This sends HTML by default (`Content-Type: text/html`).

From node version 1.2, you can't set **Respond With** with an expression.

## Node options <a href="#node-options" id="node-options"></a>

Select **Add Option** to view and set the options.

* **Response Code**: Set the [response code](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status) to use.
* **Response Headers**: Define the response headers to send.
* **Put Response in Field**: Available when you respond with **All Incoming Items** or **First Incoming Item**. Set the field name for the field containing the response data.
* **Enable Streaming**: When enabled, sends the data back to the user using streaming. Requires a trigger configured with the **Response mode** **Streaming**. On by default. From node version 1.5.

## How n8n secures HTML responses <a href="#how-n8n-secures-html-responses" id="how-n8n-secures-html-responses"></a>

{% hint style="info" %}
**Feature availability**

Automatic wrapping of HTML responses to webhooks in `<iframe>` tags was introduced in n8n 1.103.0.
{% endhint %}

Starting with n8n 1.103.0, n8n automatically wraps HTML responses to webhooks in `<iframe>` tags. This is a security mechanism to protect the instance users.

This has the following implications:

* HTML renders in a sandboxed iframe instead of directly in the parent document.
* JavaScript code that attempts to access the top-level window or local storage will fail.
* Authentication headers aren't available in the sandboxed iframe (for example, basic auth). You need to use an alternative approach, like embedding a short-lived access token within the HTML.
* Relative URLs (for example, `<form action="/">`) won't work. Use absolute URLs instead.

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>

[Browse Respond to Webhook integration templates](https://n8n.io/integrations/respond-to-webhook) or [search all templates](https://n8n.io/workflows/).

## Workflow behavior <a href="#workflow-behavior" id="workflow-behavior"></a>

When using the Respond to Webhook node, workflows behave as follows:

* The workflow finishes without executing the Respond to Webhook node: it returns a standard message with a 200 status.
* The workflow errors before the first Respond to Webhook node executes: the workflow returns an error message with a 500 status.
* A second Respond to Webhook node executes after the first one: the workflow ignores it.
* A Respond to Webhook node executes but there was no webhook: the workflow ignores the Respond to Webhook node.

## Output the response sent to the webhook <a href="#output-the-response-sent-to-the-webhook" id="output-the-response-sent-to-the-webhook"></a>

By default, the Respond to Webhook node has a single output branch that contains the node's input data.

You can optionally enable a second output branch containing the response sent to the webhook. To enable this secondary output, open the **Respond to Webhook** node on the canvas and select the **Settings** tab. Activate the **Enable Response Output Branch** option. This option is available from node version 1.4. Node version 1.3 always has both outputs.

The node will now have two outputs:

* **Input Data**: The original output, passing on the node's input.
* **Response**: The response object sent to the webhook.

## Return more than one data item (deprecated) <a href="#return-more-than-one-data-item-deprecated" id="return-more-than-one-data-item-deprecated"></a>

{% hint style="warning" %}
**Feature availability**

Returning more than one data item via the workarounds in this section is deprecated from n8n 1.22.0. In later versions, n8n added support for returning all data items using the **All Incoming Items** option.
{% endhint %}

The Respond to Webhook node runs once, using the first incoming data item. This includes when using [expressions](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/work-with-data/expressions-versus-data-nodes). You can't force looping using the Loop node: the workflow will run, but the webhook response will still only contain the results of the first execution.

If you need to return more than one data item, choose one of these options:

* Instead of using the Respond to Webhook node, use the **When Last Node Finishes** option in **Respond** in the Webhook node. Use this when you want to return the final data that the workflow outputs.
* Use the [Aggregate](n8n-nodes-base.aggregate.md) node to turn multiple items into a single item before passing the data to the Respond to Webhook node. Set **Aggregate** to **All Item Data (Into a Single List)**.

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. To move to a newer node version, add a new node, set it up again, and connect it in place of the old node. Then delete the old node. Each **Upgrade from** note says what to check in the new node.

### Node version 1.5

Available from n8n 1.103.0. Default for new nodes from n8n 1.123.0.

* **Added**: **Enable Streaming** option, on by default. When the trigger uses **Streaming** as its response mode, the node streams its response to the caller. Earlier node versions don't stream.

### Node version 1.4

Available from n8n 1.96.0.

* **Added**: **Enable Response Output Branch** in the **Settings** tab, off by default.
* **Connections changed**: the node has one output unless you turn on **Enable Response Output Branch**. Node version 1.3 always has two.

**Upgrade from node version 1.3**: if a node is connected to the **Response** output, turn on **Enable Response Output Branch** to keep that output.

### Node version 1.3

Available from n8n 1.94.0.

* **Output changed**: a second output, **Response**, has the response the node sent to the webhook.
* **Connections changed**: the node always has two outputs, **Input Data** and **Response**.

### Node version 1.2

Available from n8n 1.90.0.

* **Behavior changed**: **Respond With** only accepts a fixed value. Earlier node versions accept an expression.

**Upgrade from node version 1.1**: if **Respond With** uses an expression, pick a fixed value.

### Node version 1.1

Available from n8n 1.36.0.

* **Behavior changed**: the node stops with the error "No Webhook node found in the workflow" if no **Webhook**, **Form Trigger**, **Chat Trigger**, or **Wait** node comes before it. Node version 1 runs without a response.

The **Form Trigger** node counts from n8n 1.39.0, the **Chat Trigger** node from n8n 1.56.0, and the **Wait** node from n8n 1.62.1. In earlier releases, the node stops with this error even when one of those nodes comes before it.

### Node version 1

Available from n8n 0.148.0.

* **Initial**: the first node version.
