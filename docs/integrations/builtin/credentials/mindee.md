---
title: Mindee credentials
description: >-
  Documentation for Mindee credentials. Use these credentials to authenticate
  Mindee in n8n, a workflow automation platform.
contentType:
  - integration
  - reference
nodeTitle: Mindee credentials
originalFilePath: integrations/builtin/credentials/mindee.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/credentials/mindee'
url: 'https://docs.n8n.io/integrations/builtin/credentials/mindee'
layout:
  description:
    visible: false
---

# Mindee credentials <a href="#mindee-credentials" id="mindee-credentials"></a>

You can use these credentials to authenticate the following nodes:

- [Mindee](../app-nodes/n8n-nodes-base.mindee.md)

## Prerequisites <a href="#prerequisites" id="prerequisites"></a>

Create a [Mindee](https://mindee.com) account.

## Supported authentication methods <a href="#supported-authentication-methods" id="supported-authentication-methods"></a>

- Mindee API (V2): for use with all [Mindee V2 models](https://docs.mindee.com/models/).

## Related resources <a href="#related-resources" id="related-resources"></a>

Refer to [Mindee's API Documentation](https://docs.mindee.com/integrations/api-reference) for more information about the service.

## Using API key <a href="#using-api-key" id="using-api-key"></a>

To configure this credential, you'll need:

- An **API Key**: Refer to the Mindee [Create & Manage API Keys documentation](https://docs.mindee.com/integrations/api-keys) for instructions on creating API keys.

## Using Mindee V1 <a href="#using-mindee-v1" id="using-mindee-v1"></a>

{% hint style="warning" %}
It's [no longer possible](https://docs.mindee.com/v1/get-started/setup-your-account) to create new Mindee V1 accounts.

Access to the [V1 platform](https://platform.mindee.com/) allows managing V1 API keys.
{% endhint %}

If you still have access to the [Mindee V1 platform](https://platform.mindee.com/), you can continue to use your existing API credentials with existing Mindee nodes on node versions 1–3:

- Invoice API key: For use with the [Invoice OCR API](https://docs.mindee.com/v1/off-the-shelf-products/invoice-ocr)
- Receipt API key: For use with the [Receipt OCR API](https://docs.mindee.com/v1/off-the-shelf-products/receipt-ocr)

To configure the above V1 credentials, you'll need:

- A **V1 API Key**: Refer to the Mindee V1 [Create & Manage API Keys documentation](https://docs.mindee.com/v1/get-started/create-api-key) for instructions on creating V1 API keys.
