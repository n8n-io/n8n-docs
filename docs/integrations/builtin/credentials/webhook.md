---
title: Webhook credentials
contentType:
  - integration
  - reference
priority: critical
nodeTitle: Webhook credentials
originalFilePath: integrations/builtin/credentials/webhook.md
originalUrl: https://docs.n8n.io/integrations/builtin/credentials/webhook
url: https://docs.n8n.io/integrations/builtin/credentials/webhook
description: >-
  Documentation for Webhook credentials. Use these credentials to authenticate
  Webhook in n8n, a workflow automation platform.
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

# Webhook credentials

You can use these credentials to authenticate the following nodes:

* [Webhook](../core-nodes/n8n-nodes-base.webhook/README.md)

## Prerequisites <a href="#prerequisites" id="prerequisites"></a>

You must use the authentication method required by the app or service you want to query.

## Supported authentication methods <a href="#supported-authentication-methods" id="supported-authentication-methods"></a>

* Basic auth
* Header auth
* JWT auth
* n8n User Auth (OAuth2)
* None

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/vIyn1XsEkjlolZzHTfTG/" %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/fjWxEWe1g0CDvsx1igf6/" %}

## Using n8n User Auth (OAuth2) <a href="#using-n8n-user-auth-oauth2" id="using-n8n-user-auth-oauth2"></a>

This method doesn't use a credential. Only users of this n8n instance can call the webhook. Each call needs an OAuth2 bearer token that the instance issues, and the workflow runs as the calling user. Refer to [Using n8n User Auth (OAuth2)](../core-nodes/n8n-nodes-base.webhook/README.md#using-n8n-user-auth-oauth2) to set it up, and to [Calling a webhook that uses n8n User Auth (OAuth2)](../core-nodes/n8n-nodes-base.webhook/README.md#calling-a-webhook-that-uses-n8n-user-auth-oauth2) to call the webhook from your own application.

## Using JWT auth <a href="#using-jwt-auth" id="using-jwt-auth"></a>

[**JWT Auth**](https://jwt.io/introduction/) is a method of authentication that uses JSON Web Tokens (JWT) to digitally sign data. This authentication method uses the **JWT credential** and can use either a **Passphrase** or **PEM Key** as key type. Refer to [JWT credential](jwt.md) for more information.
