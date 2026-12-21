---
title: OpenAI node documentation
description: >-
  Learn how to use the OpenAI node in n8n. Follow technical documentation to
  integrate OpenAI node into your workflows.
contentType:
  - integration
  - reference
priority: critical
search:
  boost: 3
nodeTitle: n8n-nodes-langchain.openai
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-langchain.openai/index.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-langchain.openai'
url: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-langchain.openai'
layout:
  description:
    visible: false
---

# OpenAI node <a href="#openai-node" id="openai-node"></a>

{% hint style="info" %}
On n8n Cloud, you can use the OpenAI node with [Gateway credits](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/use-n8n-cloud/gateway-credits) instead of your own OpenAI API key. Select **Use Gateway credits** in the node's credential field to run the node without an OpenAI account.
{% endhint %}

Use the OpenAI node to automate work in OpenAI and integrate OpenAI with other applications. n8n has built-in support for a wide range of OpenAI features, including creating images and assistants, as well as chatting with models. 

On this page, you'll find a list of operations the OpenAI node supports and links to more resources.

{% hint style="warning" %}
**Feature availability**

OpenAI node version 2 is available from n8n 1.117.0. It supports the OpenAI Responses API, and removes support for [the Assistants API, which OpenAI has announced plans to retire](https://platform.openai.com/docs/assistants/migration).

The OpenAI node is available from n8n 1.29.0, replacing the OpenAI assistant node.
{% endhint %}

{% hint style="info" %}
**Credentials**

Refer to [OpenAI credentials](../../credentials/openai.md) for guidance on setting up authentication.
{% endhint %}

## Operations <a href="#operations" id="operations"></a>

- **Text**
	- [**Generate a Chat Completion**](text-operations.md#generate-a-chat-completion)
	- [**Generate a Model Response**](text-operations.md#generate-a-model-response)
	- [**Classify Text for Violations**](text-operations.md#classify-text-for-violations)
- **Image**
	- [**Analyze Image**](image-operations.md#analyze-image)
	- [**Generate an Image**](image-operations.md#generate-an-image)
	- [**Edit an Image**](image-operations.md#edit-an-image)
- **Audio**
	- [**Generate Audio**](audio-operations.md#generate-audio)
	- [**Transcribe a Recording**](audio-operations.md#transcribe-a-recording)
	- [**Translate a Recording**](audio-operations.md#translate-a-recording)
- **File**
	- [**Delete a File**](file-operations.md#delete-a-file)
	- [**List Files**](file-operations.md#list-files)
	- [**Upload a File**](file-operations.md#upload-a-file)
- **Video**
	- [**Generate a Video**](video-operations.md#generate-video)
- **Conversation**
	- [**Create a Conversation**](conversation-operations.md#create-a-conversation)
	- [**Get a Conversation**](conversation-operations.md#get-a-conversation)
	- [**Update a Conversation**](conversation-operations.md#update-a-conversation)
	- [**Remove a Conversation**](conversation-operations.md#remove-a-conversation)


## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>


[Browse n8n-nodes-langchain.openai integration templates](https://n8n.io/integrations/openai) or [search all templates](https://n8n.io/workflows/)

## Related resources <a href="#related-resources" id="related-resources"></a>

Refer to [OpenAI's documentation](https://developers.openai.com/api/docs) for more information about the service.

Refer to [OpenAI's assistants documentation](https://platform.openai.com/docs/assistants/how-it-works/objects) for more information about how assistants work.

For help dealing with rate limits, refer to [Handling rate limits](../../handle-rate-limits.md).

This node reaches an OpenAI-compatible gateway or proxy through a **Base URL** override on its credential. When the gateway needs an authentication method this credential can't send, such as a key in a named header with no `Authorization` header or OAuth2 client credentials, use the [**Custom Model Endpoint**](../n8n-nodes-langchain.custommodelendpoint.md) node instead.

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/96ifDzfcUuwOyYrubZUt/" %}

## Using tools with OpenAI assistants <a href="#using-tools-with-openai-assistants" id="using-tools-with-openai-assistants"></a>

Some operations allow you to connect tools. [Tools](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/integrate-ai/understand-ai-components/how-tools-work) act like addons that your AI can use to access extra context or resources.

Select the **Tools** connector to browse the available tools and add them.

Once you add a tool connection, the OpenAI node becomes a [root node](#user-content-fn-1)[^1], allowing it to form a [cluster node](#user-content-fn-2)[^2] with the tools sub-nodes[^3]. See [Node types](../../node-types.md#cluster-nodes) for more information on cluster nodes and root nodes.

### Operations that support tool connectors <a href="#operations-that-support-tool-connectors" id="operations-that-support-tool-connectors"></a>

- **Text**
	- [**Generate a Chat Completion**](text-operations.md#generate-a-chat-completion)
	- [**Generate a Model Response**](text-operations.md#generate-a-model-response)

## Common issues <a href="#common-issues" id="common-issues"></a>

For common questions or issues and suggested solutions, refer to [Common issues](common-issues.md).

[^1]: Each n8n cluster node contains a single root node that defines the main functionality of the cluster. One or more sub-nodes attach to the root node to extend its functionality.
[^2]: In n8n, cluster nodes are groups of nodes that work together to provide functionality in a workflow. They consist of a root node and one or more sub-nodes that extend the node's functionality.
[^3]: n8n cluster nodes consist of one or more sub-nodes connected to a root node. Sub-nodes extend the functionality of the root node, providing access to specific services or resources or offering specific types of dedicated processing, like calculator functionality, for example.
