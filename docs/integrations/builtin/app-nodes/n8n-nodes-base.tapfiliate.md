---
title: Tapfiliate node documentation
description: >-
  Learn how to use the Tapfiliate node in n8n. Follow technical documentation to
  integrate Tapfiliate node into your workflows.
contentType:
  - integration
  - reference
nodeTitle: Tapfiliate node documentation
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-base.tapfiliate.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.tapfiliate'
url: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.tapfiliate'
layout:
  description:
    visible: false
---

# Tapfiliate node <a href="#tapfiliate-node" id="tapfiliate-node"></a>

Use the Tapfiliate node to automate work in Tapfiliate, and integrate Tapfiliate with other applications. n8n has built-in support for a wide range of Tapfiliate features, including creating and deleting affiliates, and adding affiliate metadata. 

On this page, you'll find a list of operations the Tapfiliate node supports and links to more resources.

{% hint style="info" %}
**Credentials**

Refer to [Tapfiliate credentials](../credentials/tapfiliate.md) for guidance on setting up authentication.
{% endhint %}

## Node versions

This page describes **node version 1.1**, the default for new **Tapfiliate** nodes.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [1.1](#node-version-1.1) | Default | n8n 2.47.6, n8n 2.48.3, and n8n 3.2.2 | Behavior changed | URL-encodes metadata **Key** as plain text without decoding URL-encoded characters. |
| 1 | Supported | n8n 0.106.0 | Not documented yet | Not documented yet |

For what each status means and how to move to a newer node version, refer to [Node versions](../node-versions.md).

### Choose a node version

* **New workflows**: use node version 1.1.
* **Existing workflows on node version 1**: parameters and outputs don't change. To use node version 1.1, add a new **Tapfiliate** node and set it up again. Check **Metadata** > **Key** in **Affiliate Metadata** > **Add** and **Key** in **Affiliate Metadata** > **Remove**, and pass plain key names instead of URL-encoded values.

## Operations <a href="#operations" id="operations"></a>

* Affiliate
    * Create an affiliate
    * Delete an affiliate
    * Get an affiliate by ID
    * Get all affiliates
* Affiliate Metadata
    * Add metadata to affiliate
    * Remove metadata from affiliate
    * Update affiliate's metadata
* Program Affiliate
    * Add affiliate to program
    * Approve an affiliate for a program
    * Disapprove an affiliate
    * Get an affiliate in a program
    * Get all affiliates in program

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>


[Browse Tapfiliate node documentation integration templates](https://n8n.io/integrations/tapfiliate) or [search all templates](https://n8n.io/workflows/)

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. Each **Upgrade from** note says what to check in the new node when you [move to a newer node version](../node-versions.md#move-to-a-newer-node-version).

Earlier node versions aren't documented yet.

### Node version 1.1

Available from n8n 2.47.6, n8n 2.48.3, and n8n 3.2.2. Default for new nodes.

* **Behavior changed**: in **Affiliate Metadata** > **Add** (**Metadata** > **Key**) and **Affiliate Metadata** > **Remove** (**Key**), the node URL-encodes the metadata key as plain text. Node version 1 decodes URL-encoded characters in **Key** before encoding, so it doesn't encode a URL-encoded key twice. Node version 1.1 encodes `%` characters again if you pass a URL-encoded value. Pass the plain key name instead. This change doesn't affect **Affiliate Metadata** > **Update**.

**Upgrade from node version 1**: check **Metadata** > **Key** in **Affiliate Metadata** > **Add** and **Key** in **Affiliate Metadata** > **Remove**. If a workflow passes a URL-encoded key name, pass the plain value instead.
