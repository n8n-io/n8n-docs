---
title: Ask n8n AI environment variables
description: Environment variables to configure Ask n8n AI.
contentType: reference
tags:
  - environment variables
hide:
  - toc
  - tags
nodeTitle: Ask n8n AI
originalFilePath: hosting/configuration/environment-variables/ai-assistant.md
originalUrl: 'https://docs.n8n.io/hosting/configuration/environment-variables/ai-assistant'
url: >-
  https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/use-environment-variables/ai-assistant
layout:
  description:
    visible: false
---

# Ask n8n AI environment variables <a href="#ai-assistant-environment-variables" id="ai-assistant-environment-variables"></a>

This variable configures Ask n8n AI, the built-in AI help assistant. For the variables of n8n Assistant, see [n8n Assistant environment variables](n8n-assistant.md).

| Variable | Type  | Default  | Description |
| :------- | :---- | :------- | :---------- |
| `N8N_AI_ASSISTANT_BASE_URL` | String | (empty) | Base URL of the AI assistant service, specified as `https://ai-assistant.n8n.io `. Required if you self-host n8n and want to enable Ask n8n AI. |

## Related resources

* [Environment variables](./)
