---
title: n8n
contentType:
  - integration
  - reference
priority: medium
nodeTitle: n8n
originalFilePath: integrations/builtin/core-nodes/n8n-nodes-base.n8n.md
originalUrl: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.n8n
url: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.n8n
description: >-
  Documentation for the n8n node in n8n, a workflow automation platform.
  Includes guidance on usage, and links to examples.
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

# n8n

The n8n node calls the n8n public API from a workflow, so you can manage workflows, executions, and other resources on an n8n instance without writing HTTP requests.

The node can call the instance it runs on or any other n8n instance you have an API key for.

## How the node maps to the n8n API

Each operation in the node calls one endpoint of the [n8n public API](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api). The node's **Resource** matches the API resource, such as workflows or executions, and the **Operation** matches the endpoint's action. The parameters match the endpoint's path, query, and body parameters.

For the parameters of each operation and the data it returns, refer to the matching endpoint in the [n8n API reference](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/api-reference).

## Which API endpoints the node supports

n8n aims to cover the stable endpoints of the n8n public API in the node. The node doesn't include endpoints that the API reference marks as not yet stable. These endpoints can still change in ways that break workflows.

n8n adds new stable endpoints to the node over time, so the node might not have an operation for every endpoint yet.

If the operation you need isn't in the node, use the [**HTTP Request**](n8n-nodes-base.httprequest/README.md) node to call the endpoint directly.

## Credentials

The node uses an **n8n API** credential with two fields:

* **API Key**: an API key you create in **Settings** > **n8n API** on the instance you want to call.
* **Base URL**: the instance's API root, for example `https://<your-subdomain>.app.n8n.cloud/api/v1` on n8n Cloud or `https://<your-instance-url>/api/v1` on a self-hosted instance.

Refer to [API authentication](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/authentication) for how to create and delete API keys.

## API key scopes

If you create a scoped API key, give it a scope for each resource and action your workflow uses. Scopes follow the `<resource>:<action>` pattern. For example, a workflow that lists executions and then retries failed ones needs `execution:list` and `execution:retry`.

If the key is missing a scope, the operation fails with a `403` response. Choose the minimum scopes your workflow needs. For the full list, refer to [API scopes](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/authentication#api-scopes).

## Parameters shared by many operations

Some parameters work the same way in every operation that has them:

* **Workflow**: operations that act on one workflow let you select it in three ways:
  * **From list**: select the workflow from the list of workflows on the instance.
  * **By URL**: enter the workflow's URL, for example `https://<your-instance-url>/workflow/<workflow-id>`.
  * **By ID**: enter the workflow's ID.
* **Return All** and **Limit**: operations that return a list let you choose how many results to get. Turn on **Return All** to get every result. The node requests all pages for you. Turn it off to get the number of results you enter in **Limit**.
* **JSON fields**: operations that create or update an object, such as a workflow or a credential, take the object as JSON. The JSON follows the request body schema of the matching endpoint in the [n8n API reference](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/api-reference).

{% hint style="warning" %}
**Custom SSL certificates**

You can't add a client certificate or a custom certificate authority (CA) to the n8n node. If the instance you call needs either of them, use the [**HTTP Request**](n8n-nodes-base.httprequest/README.md) node to call the n8n API and [provide the SSL certificate](../credentials/httprequest.md#provide-an-ssl-certificate) there.
{% endhint %}

{% hint style="info" %}
**Rate limits**

From n8n 2.47.0, your instance can limit requests to the n8n public API. When the limits are on and your workflow sends too many requests, this node fails with a `429` response. To send fewer requests at a time, add **Batching** in **Request Options**. Refer to [API rate limits](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/rate-limits#calls-from-an-n8n-workflow).
{% endhint %}

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>

[Browse n8n integration templates](https://n8n.io/integrations/n8n) or [search all templates](https://n8n.io/workflows/)
