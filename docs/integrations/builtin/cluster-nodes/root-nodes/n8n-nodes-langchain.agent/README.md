---
title: AI Agent node documentation
description: >-
  Learn how to use the AI Agent node in n8n. Follow technical documentation to
  integrate AI Agent node into your workflows.
contentType:
  - integration
  - reference
priority: critical
nodeTitle: n8n-nodes-langchain.agent
originalFilePath: >-
  integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.agent/index.md
originalUrl: >-
  https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.agent
url: >-
  https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.agent
layout:
  description:
    visible: false
---

# AI Agent node <a href="#ai-agent-node" id="ai-agent-node"></a>

The AI Agent node lets you build an AI agent in n8n. Connect a chat model and one or more tools, and the agent decides which tools to call to complete a task.

An [AI agent](#user-content-fn-1)[^1] is an autonomous system that receives data, makes rational decisions, and acts within its environment to achieve specific goals. The AI agent's environment is everything the agent can access that isn't the agent itself. This agent uses external tools[^2] and APIs to perform actions and retrieve information. It can understand the capabilities of different tools and determine which tool to use depending on the task. 

{% hint style="info" %}
**Connect a tool**

You must connect at least one tool [sub-node](../../sub-nodes/README.md) to an AI Agent node.
{% endhint %}

{% hint style="warning" %}
**Feature availability**

The AI Agent node's agent type setting is deprecated from n8n 1.82.0. All AI Agent nodes now work as a `Tools Agent`, which was the recommended and most frequently used setting. Workflows or templates using an older AI Agent node set to `Tools Agent` continue to work as expected.

The version of the node (v1) that has the agent type setting **will be removed from n8n 3.0**. If you're using v1 of the AI Agent node, update to the latest version. For use cases like an SQL Agent, use a Postgres/MySQL tool sub-node with a recent Agent node instead.
{% endhint %}

## Default tool execution and credentials

By default, an AI Agent runs any connected tool immediately without asking for approval. This applies to all connected tools, including MCP Client tools and sub-workflows called as tools. To require approval before a tool runs, route that tool through a [human-in-the-loop review step](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/integrate-ai/ai-examples/human-in-the-loop-for-tools).

n8n doesn't send credential values to the AI model. When an AI Agent calls a tool, n8n decrypts the tool's credentials server-side during execution. However, if a tool returns a secret in its output (for example, an API response echoing an authorization header or a Code tool returning a secret), the model receives that output. n8n redacts credential values from HTTP Request tool error responses, but doesn't automatically scrub arbitrary tool outputs.

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>

[Browse n8n-nodes-langchain.agent integration templates](https://n8n.io/integrations/agent) or [search all templates](https://n8n.io/workflows/)

## Related resources <a href="#related-resources" id="related-resources"></a>

Refer to [LangChain's documentation on agents](https://docs.langchain.com/oss/javascript/langchain/agents) for more information about the service.

New to AI Agents? Read the [n8n blog introduction to AI agents](https://blog.n8n.io/ai-agents/).

To connect a registry MCP server as a tool with one click, see [MCP servers](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/integrate-ai/mcp-servers).

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/mjXhKRIw98UJ5hk9LWBl/" %}

## Common issues <a href="#common-issues" id="common-issues"></a>

For common errors or issues and suggested resolution steps, refer to [Common Issues](common-issues.md).

[^1]: AI agents are artificial intelligence systems capable of responding to requests, making decisions, and performing real-world tasks for users. They use large language models (LLMs) to interpret user input and make decisions about how to best process requests using the information and resources they have available.
[^2]: In an AI context, a tool is an add-on resource that the AI can refer to for specific information or functionality when responding to a request. The AI model can use a tool to interact with external systems or complete specific, focused tasks.
