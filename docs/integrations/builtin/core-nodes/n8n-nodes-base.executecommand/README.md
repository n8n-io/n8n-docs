---
title: Execute Command
contentType:
  - integration
  - reference
priority: high
nodeTitle: n8n-nodes-base.executecommand
originalFilePath: integrations/builtin/core-nodes/n8n-nodes-base.executecommand/index.md
originalUrl: >-
  https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.executecommand
url: >-
  https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.executecommand
description: >-
  Documentation for the Execute Command node in n8n, a workflow automation
  platform. Includes guidance on usage, and links to examples.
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

# Execute Command

The Execute Command node runs shell commands on the host machine that runs n8n.

{% hint style="warning" %}
**Security considerations**

The Execute Command node can introduce significant security risks in environments that operate with untrusted users. Because of this, the node is [disabled](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/security/block-specific-nodes#exclude-nodes) by default from n8n 2.0.
{% endhint %}

{% hint style="info" %}
**Which shell runs the command?**

This node executes the command in the default shell of the host machine. For example, `cmd` on Windows and `zsh` on macOS.

If you run n8n with Docker, your command will run in the n8n container and not the Docker host.

If you're using [queue mode](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/scaling/enable-queue-mode), the command runs on the worker that's executing the task in production mode. When running manual executions, it runs on the main instance, unless you set `OFFLOAD_MANUAL_EXECUTIONS_TO_WORKERS` to `true`.
{% endhint %}

{% hint style="info" %}
**Feature availability**

The Execute Command node is available on:

- **Self-hosted:** All editions

It isn't available on n8n Cloud.
{% endhint %}

## Node parameters <a href="#node-parameters" id="node-parameters"></a>

Configure the node using the following parameters.

### Execute Once <a href="#execute-once" id="execute-once"></a>

Choose whether you want the node to execute only once (turned on) or once for every item it receives as input (turned off).

### Command <a href="#command" id="command"></a>

Enter the command to execute on the host machine. Refer to sections below for examples of running [multiple commands](./README.md#run-multiple-commands) and [cURL commands](./README.md#run-curl-command).

#### Run multiple commands <a href="#run-multiple-commands" id="run-multiple-commands"></a>

Use one of two methods to run multiple commands in one Execute Command node:

*   Enter each command on one line separated by `&&`. For example, you can combine the change directory (cd) command with the list (ls) command using `&&`.

    ```bash
    cd bin && ls
    ```
*   Enter each command on a separate line. For example, you can write the list (ls) command on a new line after the change directory (cd) command.

    ```bash
    cd bin
    ls
    ```

#### Run cURL command <a href="#run-curl-command" id="run-curl-command"></a>

You can also use the [HTTP Request](../n8n-nodes-base.httprequest/README.md) node to make a cURL request.

To run `curl` in the Execute Command node with Docker, build an n8n image that includes `curl`. The official n8n image doesn't include the Alpine package manager (`apk`), so mount it only during the build.

Check the Alpine version in your n8n image. Replace `3.6.5` with your n8n version:

```bash
docker run --rm --entrypoint cat n8nio/n8n:3.6.5 /etc/os-release
```

Create a `Dockerfile` with the same n8n image tag. Match the `alpine` tag to the major and minor numbers in `VERSION_ID`. For example, use `alpine:3.24` for `VERSION_ID="3.24"`.

```dockerfile
FROM alpine:3.24 AS tools
FROM n8nio/n8n:3.6.5
USER root
RUN --mount=type=bind,from=tools,target=/tools \
	LD_LIBRARY_PATH=/tools/usr/lib /tools/sbin/apk add --no-cache curl
USER node
```

Build the image from the folder that contains the `Dockerfile`:

```bash
docker build -t n8n-curl .
```

Run n8n with `n8n-curl` instead of `n8nio/n8n`. To check the installation, run `curl --version` in the Execute Command node.

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>

[Browse n8n-nodes-base.executecommand integration templates](https://n8n.io/integrations/execute-command) or [search all templates](https://n8n.io/workflows/)

## Common issues <a href="#common-issues" id="common-issues"></a>

For common questions or issues and suggested solutions, refer to [Common Issues](common-issues.md).
