---
title: Jenkins node documentation
description: >-
  Learn how to use the Jenkins node in n8n. Follow technical documentation to
  integrate Jenkins node into your workflows.
contentType:
  - integration
  - reference
nodeTitle: Jenkins node documentation
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-base.jenkins.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.jenkins'
url: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.jenkins'
layout:
  description:
    visible: false
---

# Jenkins node <a href="#jenkins-node" id="jenkins-node"></a>

Use the Jenkins node to automate work in Jenkins, and integrate Jenkins with other applications. n8n has built-in support for a wide range of Jenkins features, including listing builds, managing instances, and creating and copying jobs. 

On this page, you'll find a list of operations the Jenkins node supports and links to more resources.

{% hint style="info" %}
**Credentials**

Refer to [Jenkins credentials](../credentials/jenkins.md) for guidance on setting up authentication.
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/6vuTxJwns2nA8U7V56ij/" %}

## Node versions

This page describes **node version 1.1**, the default for new **Jenkins** nodes.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [1.1](#node-version-1.1) | Default | n8n 2.47.6, n8n 2.48.3, and n8n 3.2.2 | Behavior changed | URL-encodes **Job Name or ID** segments without decoding URL-encoded characters. |
| 1 | Supported | n8n 0.159.0 | Not documented yet | Not documented yet |

For what each status means and how to move to a newer node version, refer to [Node versions](../node-versions.md).

### Choose a node version

* **New workflows**: use node version 1.1.
* **Existing workflows on node version 1**: parameters and outputs don't change. To use node version 1.1, add a new **Jenkins** node and set it up again. Check **Job Name or ID** in **Job** > **Trigger**, **Job** > **Trigger with Parameters**, and **Build** > **Get Many**, and pass plain job names or folder paths instead of URL-encoded values.

## Operations <a href="#operations" id="operations"></a>

* Build
    * List Builds
* Instance
    * Cancel quiet down state
    * Put Jenkins in quiet mode, no builds can be started, Jenkins is ready for shutdown
    * Restart Jenkins immediately on environments where it's possible
    * Restart Jenkins once no jobs are running on environments where it's possible
    * Shutdown once no jobs are running
    * Shutdown Jenkins immediately
* Job
    * Copy a specific job
    * Create a new job
    * Trigger a specific job
    * Trigger a specific job

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>


[Browse Jenkins node documentation integration templates](https://n8n.io/integrations/jenkins) or [search all templates](https://n8n.io/workflows/)

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. Each **Upgrade from** note says what to check in the new node when you [move to a newer node version](../node-versions.md#move-to-a-newer-node-version).

Earlier node versions aren't documented yet.

### Node version 1.1

Available from n8n 2.47.6, n8n 2.48.3, and n8n 3.2.2. Default for new nodes.

* **Behavior changed**: in **Job** > **Trigger**, **Job** > **Trigger with Parameters** (including loading its **Parameters** list), and **Build** > **Get Many**, the node URL-encodes each path segment of **Job Name or ID** as plain text. Node version 1 decodes URL-encoded characters in each segment before encoding, so it doesn't encode a URL-encoded job name or folder path twice. Node version 1.1 encodes `%` characters again if you pass a URL-encoded value. Pass the plain job name or folder path instead. This change doesn't affect **Job** > **Copy**.

**Upgrade from node version 1**: check **Job Name or ID** in **Job** > **Trigger**, **Job** > **Trigger with Parameters**, and **Build** > **Get Many**. If a workflow passes a URL-encoded job name or folder path, pass the plain value instead.
