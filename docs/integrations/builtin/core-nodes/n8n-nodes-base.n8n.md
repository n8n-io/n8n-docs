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
  Use the n8n node to call the n8n public API from a workflow: how operations
  map to endpoints, the n8n API credential, and API key scopes.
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

## Operations and parameters

Each operation in the node calls one endpoint of the [n8n public API](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api). The node takes its names from the [n8n API reference](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/api-reference): the **Resource** is the endpoint group, the **Operation** is the endpoint's summary, and each required endpoint parameter is a field in title case. For example, the `workflowVersionId` parameter is the **Workflow Version ID** field. Optional parameters are in **Options**. Where an endpoint takes a workflow ID, the node shows a **Workflow** field, where you pick the workflow from a list, by URL, or by ID.

The node also has some fields of its own that aren't in the API reference. For example, turn on **Return All** to get every result of a list: the node requests all pages for you.

This page describes version 2 of the node. An n8n node that a workflow already had before version 2 stays on version 1, which uses other operation names, for example **Get** instead of **Retrieve a Workflow**.

## Supported endpoints

n8n aims to cover the stable endpoints of the n8n public API in the node. The node doesn't include endpoints in groups that the API reference marks as **Preview** or **Beta**. These endpoints can still change in ways that break workflows.

The node also doesn't include endpoints that send or return files instead of JSON, such as importing or exporting an n8n package.

n8n adds new stable endpoints to the node over time, so the node might not have an operation for every endpoint yet.

If the operation you need isn't in the node, use the [**HTTP Request**](n8n-nodes-base.httprequest/README.md) node to call the endpoint directly.

## Credentials

The node uses an **n8n API** credential with two fields:

* **API Key**: an API key you create in **Settings** > **n8n API** on the instance you want to call.
* **Base URL**: the instance's API root, for example `https://<your-subdomain>.app.n8n.cloud/api/v1` on n8n Cloud or `https://<your-instance-url>/api/v1` on a self-hosted instance.

Refer to [API authentication](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/authentication) for how to create and delete API keys.

## API key scopes

If you create a scoped API key, give it a scope for each resource and action your workflow uses. Scopes follow the `<resource>:<action>` pattern. For example, a workflow that lists workflows and then publishes them needs `workflow:list` and `workflow:activate`.

If the key is missing a scope, the operation fails with a `403` response. Choose the minimum scopes your workflow needs. For the full list, refer to [API scopes](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/authentication#api-scopes).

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
