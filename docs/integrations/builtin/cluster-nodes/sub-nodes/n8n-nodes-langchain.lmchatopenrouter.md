---
title: OpenRouter Chat Model node documentation
description: >-
  Learn how to use the OpenRouter Chat Model node in n8n. Follow technical
  documentation to integrate OpenRouter Chat Model node into your workflows.
contentType:
  - integration
  - reference
priority: high
nodeTitle: OpenRouter Chat Model node documentation
originalFilePath: >-
  integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.lmchatopenrouter.md
originalUrl: >-
  https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.lmchatopenrouter
url: >-
  https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.lmchatopenrouter
layout:
  description:
    visible: false
---

# OpenRouter Chat Model node <a href="#openrouter-chat-model-node" id="openrouter-chat-model-node"></a>

Use the OpenRouter Chat Model node to use OpenRouter's chat models with conversational agents.

On this page, you'll find the node parameters for the OpenRouter Chat Model node and links to more resources.

{% hint style="info" %}
**Credentials**

Refer to the [OpenRouter credentials documentation](../../credentials/openrouter.md) for authentication information for this node.
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/X6JM1Mgg5iwvZLDpGEB0/" %}

## Node parameters <a href="#node-parameters" id="node-parameters"></a>

### Model <a href="#model" id="model"></a>

Select the model to use to generate the completion.

n8n dynamically loads models from OpenRouter and you'll only see the models available to your account.

## Node options <a href="#node-options" id="node-options"></a>

Use these options to further refine the node's behavior.

### Reasoning effort

Use this option to control how much reasoning the model does before it responds. Choose **Minimal**, **Low**, **Medium**, **High**, or **Extra High**. The default is **Medium**. Higher values can give more accurate and detailed responses, but the model takes longer to respond.

n8n sends this value to OpenRouter as the `reasoning.effort` request parameter.

{% hint style="info" %}
**Feature availability**

The **Reasoning Effort** option is available from n8n 2.45.0.
{% endhint %}

### Frequency Penalty <a href="#frequency-penalty" id="frequency-penalty"></a>

Use this option to control the chances of the model repeating itself. Higher values reduce the chance of the model repeating itself.

### Maximum Number of Tokens <a href="#maximum-number-of-tokens" id="maximum-number-of-tokens"></a>

Enter the maximum number of tokens used, which sets the completion length.

### Response Format <a href="#response-format" id="response-format"></a>

Choose **Text** or **JSON**. **JSON** ensures the model returns valid JSON.

### Presence Penalty <a href="#presence-penalty" id="presence-penalty"></a>

Use this option to control the chances of the model talking about new topics. Higher values increase the chance of the model talking about new topics.

### Sampling Temperature <a href="#sampling-temperature" id="sampling-temperature"></a>

Use this option to control the randomness of the sampling process. A higher temperature creates more diverse sampling, but increases the risk of hallucinations.

### Timeout <a href="#timeout" id="timeout"></a>

Enter the maximum request time in milliseconds.

### Max Retries <a href="#max-retries" id="max-retries"></a>

Enter the maximum number of times to retry a request.

### Top P <a href="#top-p" id="top-p"></a>

Use this option to set the probability the completion should use. Use a lower value to ignore less probable options. 

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>


[Browse OpenRouter Chat Model node documentation integration templates](https://n8n.io/integrations/openrouter-chat-model) or [search all templates](https://n8n.io/workflows/)

## Related resources <a href="#related-resources" id="related-resources"></a>

As OpenRouter is API-compatible with OpenAI, you can refer to [LangChain's OpenAI documentation](https://docs.langchain.com/oss/javascript/integrations/chat/openai) for more information about the service.

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/mjXhKRIw98UJ5hk9LWBl/" %}


