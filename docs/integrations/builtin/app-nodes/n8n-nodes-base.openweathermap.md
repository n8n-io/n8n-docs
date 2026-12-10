---
title: OpenWeatherMap node documentation
description: >-
  Learn how to use the OpenWeatherMap node in n8n. Follow technical
  documentation to integrate OpenWeatherMap node into your workflows.
contentType:
  - integration
  - reference
priority: medium
nodeTitle: OpenWeatherMap node documentation
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-base.openweathermap.md
originalUrl: >-
  https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.openweathermap
url: >-
  https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.openweathermap
layout:
  description:
    visible: false
---

# OpenWeatherMap node <a href="#openweathermap-node" id="openweathermap-node"></a>

Use the OpenWeatherMap node to automate work in OpenWeatherMap, and integrate OpenWeatherMap with other applications. n8n supports retrieving current and upcoming weather data with OpenWeatherMap.

On this page, you'll find a list of operations the OpenWeatherMap node supports and links to more resources.

{% hint style="info" %}
**Credentials**

Refer to [OpenWeatherMap credentials](../credentials/openweathermap.md) for guidance on setting up authentication.
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/6vuTxJwns2nA8U7V56ij/" %}

## Node versions

This page describes **node version 1.1**, the default for new **OpenWeatherMap** nodes.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [1.1](#node-version-1.1) | Default | n8n 2.47.0 and n8n 3.1.0 | Authentication changed | Supports credential base URLs so the node can use Gateway credits. |
| 1 | Supported | n8n 0.2.0 | Not documented yet | Not documented yet |

For what each status means and how to move to a newer node version, refer to [Node versions](../node-versions.md).

### Choose a node version

* **New workflows**: use node version 1.1.
* **Existing workflows on node version 1**: there are no **Security** or **Breaking** entries, and parameters and outputs don't change. Workflows that use your own **OpenWeatherMap API** credential keep working on node version 1. To use node version 1.1, for example to use [Gateway credits](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/use-n8n-cloud/gateway-credits) when available for **OpenWeatherMap**, add a new **OpenWeatherMap** node and set it up again.

## Operations <a href="#operations" id="operations"></a>

* Returns the current weather data
* Returns the weather data for the next 5 days

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>


[Browse OpenWeatherMap node documentation integration templates](https://n8n.io/integrations/openweathermap) or [search all templates](https://n8n.io/workflows/)

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. Each **Upgrade from** note says what to check in the new node when you [move to a newer node version](../node-versions.md#move-to-a-newer-node-version).

Earlier node versions aren't documented yet.

### Node version 1.1

Available from n8n 2.47.0 and n8n 3.1.0. Default for new nodes.

* **Authentication changed**: marks support for a credential-provided base URL in the **OpenWeatherMap API** credential, so the node meets the minimum node version check when [Gateway credits](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/use-n8n-cloud/gateway-credits) support **OpenWeatherMap**. Parameters, credentials, and outputs don't change compared with node version 1.

**Upgrade from node version 1**: you don't need to change any parameters or credentials if you use your own **OpenWeatherMap API** credential. Add a new **OpenWeatherMap** node and set it up again if you need node version 1.1 to use [Gateway credits](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/use-n8n-cloud/gateway-credits).
