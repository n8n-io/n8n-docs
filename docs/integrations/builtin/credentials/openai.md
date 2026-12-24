---
title: OpenAI credentials
contentType:
  - integration
  - reference
priority: critical
nodeTitle: OpenAI credentials
originalFilePath: integrations/builtin/credentials/openai.md
originalUrl: https://docs.n8n.io/integrations/builtin/credentials/openai
url: https://docs.n8n.io/integrations/builtin/credentials/openai
description: >-
  Documentation for OpenAI credentials. Use these credentials to authenticate
  with OpenAI in n8n.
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

# OpenAI credentials

{% hint style="info" %}
On n8n Cloud, you can skip setting up OpenAI credentials by selecting **Use Gateway credits** in the credential field of nodes that support it. Refer to [Gateway credits](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/use-n8n-cloud/gateway-credits) for details.
{% endhint %}

You can use these credentials to authenticate the following nodes:

* [OpenAI](../app-nodes/n8n-nodes-langchain.openai/README.md)
* [Chat OpenAI](../cluster-nodes/sub-nodes/n8n-nodes-langchain.lmchatopenai/README.md)
* [Embeddings OpenAI](../cluster-nodes/sub-nodes/n8n-nodes-langchain.embeddingsopenai.md)
* [LM OpenAI](../cluster-nodes/sub-nodes/n8n-nodes-langchain.lmchatopenai/README.md)
* [Custom Model Endpoint](../app-nodes/n8n-nodes-langchain.custommodelendpoint.md)
* [Custom Endpoint Chat Model](../cluster-nodes/sub-nodes/n8n-nodes-langchain.lmchatcustomendpoint.md)

## Prerequisites <a href="#prerequisites" id="prerequisites"></a>

Create an [OpenAI](https://platform.openai.com/signup/) account.

## Supported authentication methods <a href="#supported-authentication-methods" id="supported-authentication-methods"></a>

* API key
* **OpenAI Account** (**OpenAI Chat Model** node only)

## Related resources <a href="#related-resources" id="related-resources"></a>

Refer to [OpenAI's API documentation](https://platform.openai.com/docs/introduction) for more information about the service.

## Using API key <a href="#using-api-key" id="using-api-key"></a>

To configure this credential, you'll need:

* An **API Key**
* An **Organization ID**: Required if you belong to multiple organizations; otherwise, leave this blank.

To generate your API Key:

1. Log in to your OpenAI account or [create](https://platform.openai.com/signup/) an account.
2. Open your [API keys](https://platform.openai.com/api-keys) page.
3. Select **Create new secret key** to create an API key, optionally naming the key.
4. Copy your key and add it as the **API Key** in n8n.

Refer to the [Developer quickstart documentation](https://platform.openai.com/docs/quickstart) for more information.

To find your Organization ID:

1. Go to your [Organization Settings](https://platform.openai.com/account/organization) page.
2. Copy your Organization ID and add it as the **Organization ID** in n8n.

Refer to [Setting up your organization](https://platform.openai.com/docs/guides/production-best-practices/setting-up-your-organization) for more information. Note that API requests made using an Organization ID will count toward the organization's subscription quota.

## Using OpenAI Account

OpenAI Account authentication connects n8n to a ChatGPT/OpenAI account without an API key. It's available in the **OpenAI Chat Model** node.

1. In the OpenAI Chat Model node, set **Authentication** to **OpenAI Account**.
2. Select **Connect**.
3. Select **Open OpenAI device login**, then enter the code shown in n8n.
4. In n8n, select **Continue after authorization** to finish the connection.

When you use OpenAI Account authentication, n8n loads models from the ChatGPT/Codex account backend. The node uses the account's available default model.
