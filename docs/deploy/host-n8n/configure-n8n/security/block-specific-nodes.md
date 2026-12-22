---
title: Block access to nodes
description: Prevent your n8n users from accessing specific nodes.
contentType: howto
nodeTitle: Block specific nodes
originalFilePath: hosting/securing/blocking-nodes.md
originalUrl: 'https://docs.n8n.io/hosting/securing/blocking-nodes'
url: >-
  https://docs.n8n.io/deploy/host-n8n/configure-n8n/security/block-specific-nodes
layout:
  description:
    visible: false
---

# Block access to nodes <a href="#block-access-to-nodes" id="block-access-to-nodes"></a>

For security reasons, you may want to block your users from accessing or working with specific n8n nodes. This is helpful if your users might be untrustworthy.

Use the `NODES_EXCLUDE` environment variable to prevent your users from accessing specific nodes.

To block nodes per project, or without restarting n8n, use [node type policies](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/manage-users-and-access/control-node-availability) instead. `NODES_EXCLUDE` stops n8n from loading a node at all, so it's the stronger option for nodes that must never run.

## Exclude nodes <a href="#exclude-nodes" id="exclude-nodes"></a>

Update your `NODES_EXCLUDE` environment variable to include an array of strings containing any nodes you want to block your users from using.

For example, setting the variable this way:

```
NODES_EXCLUDE: "[\"n8n-nodes-base.executeCommand\", \"n8n-nodes-base.readWriteFile\"]"
```

Blocks the [Execute Command](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/core-nodes/n8n-nodes-base.executecommand) and [Read/Write Files from Disk](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/core-nodes/n8n-nodes-base.readwritefile) nodes.

Your n8n users won't be able to search for or use these nodes.

{% hint style="warning" %}
**`NODES_EXCLUDE` replaces the default list**

By default, n8n blocks the **Execute Command** (`n8n-nodes-base.executeCommand`) and **Local File Trigger** (`n8n-nodes-base.localFileTrigger`) nodes. When you set `NODES_EXCLUDE`, your value replaces that default instead of adding to it. The example above unblocks **Local File Trigger**. To keep both default nodes blocked and block more, include them in your list:

```
NODES_EXCLUDE: "[\"n8n-nodes-base.executeCommand\", \"n8n-nodes-base.localFileTrigger\", \"n8n-nodes-base.readWriteFile\"]"
```
{% endhint %}

{% hint style="info" %}
**Git node**

From n8n 3.8.0, n8n disables the [Git](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/core-nodes/n8n-nodes-base.git) node. When you upgrade, n8n removes it if no workflows use it. If workflows use it, they keep running, but you can’t add or edit Git nodes. To enable it, set `N8N_OVERRIDE_SOFT_EXCLUDE` and restart n8n:

```
N8N_OVERRIDE_SOFT_EXCLUDE: "[\"n8n-nodes-base.git\"]"
```
{% endhint %}

## Suggested nodes to block <a href="#suggested-nodes-to-block" id="suggested-nodes-to-block"></a>

The nodes that can pose security risks vary based on your use case and user profile. Here are some nodes you might want to start with:

* [Execute Command](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/core-nodes/n8n-nodes-base.executecommand)
* [Read/Write Files from Disk](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/core-nodes/n8n-nodes-base.readwritefile)

## Enable nodes that are blocked by default <a href="#enable-nodes-that-are-blocked-by-default" id="enable-nodes-that-are-blocked-by-default"></a>

Some nodes, like Execute Command, are blocked by default. Remove them from the exclude list to enable them:

```
NODES_EXCLUDE: "[]"
```

n8n blocks some nodes by default in two different ways:

* Some nodes, like **Execute Command** and **Local File Trigger** are in the default `NODES_EXCLUDE` list. To enable them, remove them from the list: `NODES_EXCLUDE: "[]"`
n8n blocks some nodes by default in two different ways:

* Some nodes, like **Execute Command** and **Local File Trigger**, are in the default `NODES_EXCLUDE` list. orkers and webhook process To enable them, remove them from the list: `NODES_EXCLUDE: "[]"`
* From n8n 3.8.0, n8n disables the **Git** node. `NODES_EXCLUDE` doesn't control this. To enable it, set `N8N_OVERRIDE_SOFT_EXCLUDE` to the same value on every n8n process, including workers and webhook processes, then restart n8n: `N8N_OVERRIDE_SOFT_EXCLUDE: "[\"n8n-nodes-base.git\"]"`

## Related resources <a href="#related-resources" id="related-resources"></a>

* [Security](../security.md): audit, harden, and restrict a self-hosted instance.
* [Nodes environment variables](../basic-configuration/use-environment-variables/nodes.md): more information on this environment variable.
* [Configuration](../basic-configuration.md): how to set environment variables.
