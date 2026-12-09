---
title: Kafka node documentation
description: >-
  Learn how to use the Kafka node in n8n. Follow technical documentation to
  integrate Kafka node into your workflows.
contentType:
  - integration
  - reference
priority: medium
nodeTitle: Kafka node documentation
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-base.kafka.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.kafka'
url: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.kafka'
layout:
  description:
    visible: false
---

# Kafka node <a href="#kafka-node" id="kafka-node"></a>

Use the Kafka node to automate work in Kafka, and integrate Kafka with other applications. n8n has built-in support for a wide range of Kafka features, including sending messages. 

On this page, you'll find a list of operations the Kafka node supports and links to more resources.

{% hint style="info" %}
**Credentials**

Refer to [Kafka credentials](../credentials/kafka.md) for guidance on setting up authentication.
{% endhint %}

{% hint style="info" %}
**Schema Registry**

To encode messages with an authenticated Confluent Schema Registry (for example, Confluent Cloud), enable **Use Schema Registry** in the node and add a [Schema Registry credential](../credentials/schemaregistry.md).
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/6vuTxJwns2nA8U7V56ij/" %}

## Node versions

This page describes **node version 2**, the default for new Kafka nodes. A workflow keeps the node version it was built with until you change it. You can find a node's version at the bottom of its **Settings** tab.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [Node version 2](#node-version-2) | Default | n8n 2.35.0 | Breaking, Behavior changed | Changes **Compression** to a dropdown and makes **Acks** wait for all replicas. |
| Node version 1 | Supported | n8n 0.91.0 | Not documented yet | Not documented yet |

Status values:

* **Default**: new nodes get this version. Use it unless you have a reason not to.
* **Supported**: existing workflows run. n8n has no control to change the node version of an existing node. To use a newer node version, add a new node and set it up again.
* **Deprecated**: existing workflows run, but you can't add or edit a node on this version while your instance blocks deprecated nodes. Refer to [Deprecated and versioned nodes](../deprecated-nodes.md).
* **Removed**: the node version no longer exists in current n8n releases.

### Choose a node version

* **New workflows**: use node version 2 (the default).
* **Existing workflows on node version 1**: keep running your workflow on node version 1 if it works as expected. To move to node version 2, add a new **Kafka** node and set it up again.
* **Existing workflows that need new compression codecs or all-replica acknowledgments**: add a new **Kafka** node and set it up again, then set **Compression** (**GZIP**, **LZ4**, **Snappy**, **Zstd**, or **None**) or turn on **Acks**. Use **GZIP** or **None** while node version 1 of the **Kafka Trigger** consumes the topic.
* **Self-hosted instance on an older n8n release**: you can only use node versions available in your release. Compare your n8n version with the **Available from** column.

## Operations <a href="#operations" id="operations"></a>

- Send message

## Kafka node version 2

{% hint style="info" %}
**Feature availability**

Version 2 of the Kafka node is the default from n8n 2.45.0: nodes you add from the Nodes panel use version 2. Version 2 is available from n8n 2.36.0 for workflows that opt in. Existing workflows keep the version they were built with until you switch them.
{% endhint %}

Version 2 runs on a new, actively maintained Kafka engine. The node keeps the same operation, fields, and credential as version 1. Two things change:

- **Compression** becomes a dropdown with **GZIP**, **LZ4**, **Snappy**, **Zstd**, and **None** (the default). Version 1 offers a GZIP on/off toggle only. A version 1 Kafka Trigger can't decode **LZ4**, **Snappy**, or **Zstd**, so keep **GZIP** or **None** while version 1 triggers consume the topic.
- With **Acks** on, version 2 waits for acknowledgment from all in-sync replicas, as the option's description states. Version 1 waited for the topic leader only. With **Acks** off (the default), neither version waits.

### Switch a workflow to Kafka node version 2

Nodes you add from the Nodes panel are already version 2. The editor has no version picker, so to move an existing version 1 workflow:

1. Download the workflow (**Workflow menu** > **Download**) and keep that file unchanged: it's your rollback point.
2. In a copy of the file, set `"typeVersion": 2` on the Kafka node.
3. Import the copy into a new, empty workflow (**Workflow menu** > **Import from File**). Importing adds nodes next to any already on the canvas, so don't import into the workflow that still holds the version 1 node.
4. Re-select the Kafka credential on the node if the import cleared it. To move production to version 2, unpublish the version 1 workflow, then publish the version 2 workflow.

Refer to [Export and import workflows](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/manage-workflows/export-and-import) for details on the menu.

n8n checks with every build that version 2's native component loads in the official n8n Docker images, on both amd64 and arm64. Other install methods, such as npm or custom images, aren't checked.

### Roll back to Kafka node version 1

The editor has no control to change an existing node's version. If the original version 1 workflow still exists, unpublish the version 2 workflow, then publish the original again. Otherwise, use one of these paths. Prefer the first if you still have the export from step 1 of the switch. Use the second for a workflow that started on version 2 and has no version 1 export.

- **Restore the export:** unpublish the version 2 workflow. Then import the file from step 1 of the switch into a new, empty workflow (**Workflow menu** > **Import from File**), or restore the previous version from [workflow history](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/manage-workflows/view-change-history), if your plan keeps it. Re-select the Kafka credential if the import cleared it, then publish the restored workflow.
- **Edit the workflow JSON:** unpublish the version 2 workflow and download it (**Workflow menu** > **Download**). In a copy of the file, set `"typeVersion": 1` on the Kafka node, then import the copy into a new, empty workflow. Re-select the Kafka credential if the import cleared it, then publish the restored workflow. A node you add from the Nodes panel is version 2, so adding a new node doesn't roll you back.

To consume messages with version 2, including how to choose the consumer group ID, refer to [Kafka Trigger version 2](../trigger-nodes/n8n-nodes-base.kafkatrigger.md#kafka-trigger-version-2).

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>


[Browse Kafka node documentation integration templates](https://n8n.io/integrations/kafka) or [search all templates](https://n8n.io/workflows/)

## Version history

Newest node version first. Each entry lists only what changed from the previous node version.

### Node version 2

Available from n8n 2.35.0. Default for new nodes from n8n 2.45.0.

* **Breaking**: **Compression** changes from a GZIP on/off toggle to a dropdown with **GZIP**, **LZ4**, **Snappy**, **Zstd**, and **None** (default). Saved **Compression** settings from node version 1 don't carry over, so set **Compression** again on node version 2. Node version 1 of the **Kafka Trigger** can't read **Snappy**, **LZ4**, or **Zstd**, so use **GZIP** or **None** while node version 1 of the **Kafka Trigger** consumes the topic.
* **Behavior changed**: With **Acks** turned on, the node waits for acknowledgment from all in-sync replicas instead of only the topic leader. With **Acks** turned off (the default), neither node version waits.

**Upgrade from node version 1**: Re-select **Compression** if your node version 1 setup used **GZIP** compression, because the toggle setting doesn't carry over to the dropdown. Keep **Compression** set to **GZIP** or **None** if node version 1 of the **Kafka Trigger** consumes the topic. If you use **Acks**, verify your Kafka topic's in-sync replica configuration, because node version 2 waits for all in-sync replicas rather than only the topic leader.

Earlier node versions aren't documented yet.
