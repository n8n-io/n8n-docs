---
title: Build and manage agents
description: >-
  Build agents in n8n alongside your workflows, publish them,  and let people
  reach them through chat, channels, and schedules.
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

# Build and manage agents

An agent is an autonomous assistant you build in n8n. Each agent has a language model, instructions, and capabilities you configure, like tools, skills, and access to your knowledge base. Agents live alongside your workflows as first-class artifacts in your project. Use an agent when work is too open-ended for a fixed workflow, and you need an assistant that can reason about requests, pick the right tools, and adapt to responses.

If it's your first time building an agent, try the [Build your first agent](https://app.gitbook.com/s/CxSeOtVxqqhfxMSac0AV/build-your-first-agent) quickstart.

{% hint style="info" %}
**Feature availability**

Agents are available on:

- **n8n Cloud:** All plans
- **Self-hosted:** All plans from n8n 2.32.3. See [Self-hosted](#self-hosted) for setup details.
{% endhint %}

{% hint style="info" %}
**Limited enterprise readiness**

Agents have Limited enterprise readiness. They support the following Enterprise capabilities:

- **Public API:** Full
- **Audit events and log streaming:** Partial
- **External secrets:** Partial
- **OpenTelemetry tracing:** Partial

Other Enterprise capabilities either don't apply to agents or agents don't support them yet. Refer to [Enterprise readiness gaps](#enterprise-readiness-gaps) for the open gaps, and to [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#enterprise-capabilities) for the full list of Enterprise capabilities.
{% endhint %}

### Enable or disable agents

Agents are on by default on all plans, including Enterprise. Instance owners and admins can change this setting for the whole instance:

1. Open **Instance settings > Agents**.
2. Turn **Enable Agents** on or off.

n8n saves your choice across restarts and license changes. The setting is separate from the n8n Assistant setting.

When you turn agents off:

* Users can't create agents. New runs can't start from Preview, chat, schedules, channels, MCP, evaluations, or the **Message an Agent** node.
* Active runs can finish, including runs waiting for approval.
* n8n cancels queued messages for future runs. They don't run after you enable agents again.
* n8n keeps saved agents and session history. You can access them again after you enable agents.

Schedules stay saved. They can trigger new runs again after you enable agents. n8n doesn't replay schedule triggers that occurred while agents was off.

This setting doesn't affect the **AI Agent** workflow node.

### Enterprise readiness gaps

Agents have Limited enterprise readiness because some Enterprise capabilities don't fully cover them yet. These are the open gaps, grouped by Enterprise capability. The **Plan to close** column says whether n8n plans to close each gap.

| Enterprise capability | Open gap | Plan to close |
| --- | --- | --- |
| **Audit events and log streaming** | Log streaming doesn't include events for creating, updating, deleting, publishing, or unpublishing an agent. | Planned |
| **Audit events and log streaming** | Test runs don't produce audit events, and no event records whether a run finished or failed. | Planned |
| **External secrets** | Agents resolve external secrets for model, MCP server, and tool credentials. After a secret rotates, a running agent can keep using the old value for up to 30 minutes. | Planned |
| **OpenTelemetry tracing** | The traces of workflows an agent calls as tools aren't linked to the agent's trace. | Not yet confirmed |
| **OpenTelemetry tracing** | Agents don't send a `traceparent` header on calls to MCP servers and node tools, and don't apply custom span attributes. | Not yet confirmed |
| **Queue mode and multi-main** | Agents don't support queue mode. Run agents in regular mode. | Planned |
| **Data residency** | Agent knowledge needs the n8n sandbox service. n8n doesn't allow that service on n8n Cloud Enterprise yet, so Enterprise cloud accounts can't add documents to agents. This is waiting on legal sign-off. | Planned |
| **Data residency** | n8n hasn't yet documented where agents process data, including the services they send it to. | Planned |
| **Enterprise-scale volumes** | n8n hasn't yet verified how agents perform at Enterprise-scale volumes. | Planned |
| Other | Agents run on every plan. You can't control access to agents through your license or plan. | Planned |
| Other | There are no n8n CLI commands for agents. Use the Public API instead. | Planned |

### Configure the shared sandbox

Agents and n8n Assistant share the same sandbox connection. Changes apply to both features. You can configure the connection while either feature is off.

On self-hosted instances, an instance owner or admin can configure the connection:

1. Open **Instance settings > Agents**.
2. Under **Shared sandbox**, select **Add sandbox**. To edit an existing connection, select the **Code sandbox** row.
3. Choose a sandbox provider and enter its connection details.
4. Select **Save**. n8n checks the connection before saving it.

n8n Cloud manages the sandbox connection. If environment variables configure a self-hosted connection, the page shows **Found in server configuration** without edit controls. If that connection is configured but the sandbox is off, select **Enable sandbox**.

For environment variables and module requirements, see [Enable agents on self-hosted n8n](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/set-up-n8n-assistant#enable-agents).

### Video: how agents fit with workflows and AI

Agents, fixed workflows, and workflows that use AI for specific steps each suit different kinds of work. Watch how the three compare, and how they work together in production-ready systems.

{% embed url="https://www.youtube.com/embed/P5x0nsY8hCg" %}

### What you can build with agents

Use agents to answer questions using your uploaded files and connected services, take actions in tools like Slack, Google Sheets, or Linear, and trigger or coordinate workflows to complete larger tasks. Agents can also delegate to other agents and run on a schedule. See [Sub-agents](#add-sub-agents) and [Schedules](#run-agents-on-a-schedule) below.

### How agents work

An agent runs a reasoning loop. When you send it a message, or a schedule triggers it, the agent reads your instructions, looks at the request, and decides what to do next: call a tool, search your knowledge base, hand off to another agent, or ask a follow-up question. It repeats this loop until it produces a final response.

Each conversation with an agent is a **session**, which n8n stores so you can resume it later and so the agent can recall context through memory.

### Parts of an agent

Configure these parts of an agent in the Agent Builder:

| Part               | What it does                                                                                                    |
| ------------------ | --------------------------------------------------------------------------------------------------------------- |
| **Model**          | The language model that reasons and generates responses. Choose a provider and model when you set up the agent. |
| **Instructions**   | The system prompt that describes the agent's role, tone, and constraints.                                       |
| **Tools**          | Actions the agent can take: workflows, custom code, built-in n8n integrations, and [MCP servers](../integrate-ai/mcp-servers.md).                 |
| **Guardrails**     | Checks on what the agent receives, sends, and passes to tools, with spend limits. See [Guardrails and approvals](guardrails-and-approvals.md). |
| **Web search**     | Lets the agent search the web for current information, using the model's native search tool or a fallback service. |
| **Skills**         | Reusable instructions, with optional reference files, for a specific task.                                      |
| **Channels**       | Places people can reach the agent, like Slack, Telegram, or Linear.                                             |
| **Schedules**      | Tasks the agent runs on a recurring basis once published.                                                       |
| **Sub-agents**     | Other published agents this agent can delegate work to.                                                         |
| **Knowledge base** | Files the agent can search and read for context (n8n Cloud, or self-hosted with a configured sandbox). Enterprise cloud accounts can't add documents yet, see [Enterprise readiness gaps](#enterprise-readiness-gaps). |
| **Collections**    | Sets of files that several agents in the same project can search and read. |
| **Memory**         | Session memory keeps the current conversation. Episodic memory recalls context from earlier sessions.           |

Model, Instructions, Tools, Skills, Knowledge, Memory, and Sub-agents are configured while building the agent. Channels and Schedules take effect once you publish.

### Draft and published versions

Every agent has a **draft** version and, once you're ready, a published version. The draft is where you make changes; n8n saves them automatically. The published version is what runs when someone chats with the agent, a channel triggers it, or a schedule fires.

Publishing takes a snapshot of the draft, so the running agent doesn't change while you edit. Every publish adds a version to the publish history, and you can restore or revert to an earlier version at any time.

### Build an agent

Build agents in the Agent Builder. Start with a name and a model, add instructions, then attach the tools, skills, knowledge, memory, and sub-agents the agent needs. n8n saves your changes to the draft automatically.

#### Create the agent

1. Select your project from the left menu. Then navigate to the **Agents** tab.
2. Select **Create Agent**. n8n opens the Agent Builder with a blank draft.
3. In the **Agent** tab, enter a name for the agent. Use the icon picker to change the icon.

{% hint style="info" %}
**Use n8n Assistant**

Describe what you want the agent to do to the [n8n Assistant](../ways-of-building-workflows/n8n-assistant.md). It suggests instructions, tools, and skills to add. Refine the suggestions in the Agent Builder as you go.
{% endhint %}

#### Choose a model

In the **Agent** tab, open the Model field and pick a provider and model. If the provider needs credentials, follow the prompt to add them.

#### Write instructions

In the **Instructions** field, describe the agent's role, its tone and response format, what it should and shouldn't do, and which tools or skills it should prefer for common tasks.

Keep instructions specific; if the agent doesn't behave as expected, refine the instructions first before adding more tools.

#### Add tools

In the **Tools** section, select **Add tool** and pick from built-in tools (n8n integrations like Slack or Google Sheets), workflows in the same project, custom tools defined by a JSON schema, or external tools using [MCP servers](../integrate-ai/mcp-servers.md).

The agent decides which tool to use based on your instructions and the task, using the credentials you attach when you add the tool. For sensitive tools, you can require approval before the agent runs them. See [Approve tool calls](#approve-tool-calls).

#### Enable web search

In the **Capabilities** section enable **Web search** to let the agent look up current information such as prices, docs, and news without adding a tool yourself.

* If the model you chose offers its own native web search tool, the agent uses it directly.
* If it doesn't, choose [Brave Search](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/credentials/bravesearch) or a self-hosted [SearXNG](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/credentials/searxng) instance as the fallback, and add credentials for whichever one you pick.

#### Bundle capabilities with skills

A skill is a set of instructions, with optional reference files, for a specific task. Use skills when the agent handles several distinct tasks, each with its own steps. You can share a skill across multiple agents, both within n8n and externally.

To add a skill:

1. Open the **Skills** section and select **Add skill**.
2. Search for an existing skill and select it, or select **Create skill** to write a new one.

The agent picks the right skill based on the skill's description and the current request. To create, import, and manage skills, see [Skills](../agentic-context-management/skills.md).

#### Upload knowledge

Add files the agent can search and read from the **Knowledge** tab. Supported file types: csv, pdf, markdown, txt.

{% hint style="info" %}
**Feature availability**

Knowledge bases are available on n8n Cloud. On self-hosted, they need a configured sandbox. See [Self-hosted](#self-hosted).

Enterprise cloud accounts can't add documents to agents yet. See [Enterprise readiness gaps](#enterprise-readiness-gaps).
{% endhint %}

{% hint style="info" %}
**Preview status**

On self-hosted, knowledge bases are in Preview and may change in future releases.
{% endhint %}

Once you upload a file, the agent can search your knowledge base to answer questions and pull in context.

To use the same files in more than one agent, put them in a collection and add the collection to each agent. See [Collections](../agentic-context-management/collections.md).

#### Configure memory

Session memory keeps the context of the current conversation. It's on by default and needs no setup.

To let the agent recall context from earlier sessions:

1. Open the **Memory** tab.
2. Enable **Episodic memory**.

Episodic memory needs an OpenAI credential to store and retrieve memories.

#### Add sub-agents

Sub-agents let this agent hand off work to other published agents. Use sub-agents when a task has clearly separate parts and a specialized agent can handle each part better.

1. Open the **Agents** section in the capabilities list.
2. Select **Add agent** and pick a published agent from your project.
3. Under **When should this agent be used?**, describe situations where this sub-agent should be called.

You can set the maximum number of sub-agents that run in parallel in the agent settings.

#### Preview your agent

Select **Preview** in the header to test the agent without publishing. n8n starts a chat session with the current draft. Use the preview to check the agent's behavior, tool choices, and responses before you publish.

If **Preview** is disabled, the draft has configuration errors. n8n lists the items you need to resolve.

### Publish an agent

Publish an agent to make it available to users, channels, and schedules. Only the published version runs in production, so you can keep editing the draft without changing what people see or what your schedules use.

1. Open the agent in the Agent Builder.
2. If the agent uses workflows as tools, publish those workflows first. n8n won't publish the agent until you publish every workflow it uses as a tool, and names the workflows you still need to publish.
3. Check for errors. If **Publish** is disabled, n8n lists the configuration items you need to resolve.
4. Select **Publish**.

Publishing takes a snapshot of the current draft and marks it as the active version.

You can publish an agent from a team project or from your personal project. In a team project, project admins and editors can publish. In your personal project, you can publish while the **Publishing workflows** personal space policy is on, which is the default. This policy covers agents as well as workflows. Refer to [Manage security policies](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/security/manage-security-policies#publishing-workflows).

#### Update a published agent

Once an agent is published, edits go into the draft. The published version keeps running until you publish again.

To roll out your changes:

1. Edit the draft in the Agent Builder. n8n saves your changes automatically.
2. Test the changes with **Preview**.
3. Select **Publish** again to release a new version.

To discard unsaved changes and match the published version, select **Revert changes** from the publish menu.

#### Unpublish an agent

To take an agent offline while keeping the draft in your project, select **Unpublish** from the publish menu. Users, channels, and schedules can no longer run the agent until you publish it again. The draft remains editable.

### Chat with a published agent

The chat panel in the Agent Builder lets you talk to the agent directly.

1. Open the chat panel.
2. Type a message and send it. The agent starts a session and responds.
3. To review or continue a past conversation, open the session history and select a session.

n8n stores each conversation as a session. Review sessions in the **Sessions** tab, including the messages exchanged, the tools the agent used, and any pending approvals.

#### Approve tool calls

For sensitive tools, the agent pauses and asks for approval before running the tool. In the chat, select **Approve** to let the tool run, or **Reject** to cancel it. The agent continues from where it left off with your decision.

You can also attach agent-wide rules, spend budgets, and channel or workflow approvals. See [Guardrails and approvals](guardrails-and-approvals.md).

### Reach agents from other places

Connect a channel to let people reach the agent outside the Agent Builder chat.

Available channels:

* **Slack**
* **Telegram**
* **Linear**
* **Microsoft Teams**: see [Connect an agent to Microsoft Teams](microsoft-teams/README.md)
* **WhatsApp**: see [Connect an agent to WhatsApp](whatsapp/README.md)
* **API**: see [Connect an agent to your app with the API channel](api/README.md)

Open the **Channels** section on the agent and follow the setup for the channel you want. Each channel has its own connection and permission model.

### Share an agent with other users

You can let someone use your agent, edit it with you, or import their own copy. The steps depend on where you built the agent. Some of these steps need direct workflow sharing or team projects, which aren't available on every plan. Refer to [Organize work in projects](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/manage-users-and-access/organize-work-in-projects) for team project availability.

| You built the agent in | To let someone use it | To edit it together | To give someone a copy on another instance |
| --- | --- | --- | --- |
| An **AI Agent** node in a workflow | Publish the workflow with a Chat Trigger in **Hosted Chat** mode and send them the chat URL. To require sign-in, choose **n8n User Auth**. | [Share the workflow](../manage-workflows/share-with-others.md), or add them as an editor to the team project that contains it. | [Export the workflow as JSON](../manage-workflows/export-and-import.md) and have them import it. |
| The standalone **Agents** tab | Publish the agent to a channel, such as Slack or n8n Chat. n8n Chat makes the agent available to everyone in the project. | Give them an editing role in the team project that owns the agent. | Export the agent as JSON and have them import it. |

When you export an agent or workflow, stored credential secrets don't transfer. The person who imports it needs to reconnect credentials on their instance.

#### What you can't do with a standalone agent

Standalone agents don't share the way workflows do. Compared with workflow sharing:

* **You can't add individual users to an agent.** For a workflow in your **Personal** space, you select **Share** and pick users. For an agent, access comes from the project that owns it, so you give people a role in that team project.
* **You can't move an agent from your personal project to a team project.** **Duplicate** copies the agent into the same project, and moving an agent only changes its folder, so neither reaches a team project. To get the agent into a team project, export it as JSON, create a new agent in the team project, and select **Import JSON** on it.
* **You can't give people a chat URL for the agent.** Hosted Chat URLs come from the Chat Trigger in a workflow. People reach a standalone agent through n8n Chat, through the other channels you connect to it, or through the chat in the Agent Builder if they have access to the project.
* **You can't share an agent with read-only or run-only access directly.** Workflow sharing gives editors view, run, and update permissions. For an agent, access comes from the project role. Give someone the Viewer role for read-only access: they can view the agent and chat with it, but can't change it. Give someone the Chat user role for run-only access: they can chat with the agent in n8n Chat but can't view its configuration. To let people edit the agent, give them an editing role in the project.
* **You can't move credentials with the agent.** Export and import carry the agent's configuration but not credential secrets.

### Manage agents through MCP

You can also build and manage agents from an MCP client, such as Claude Desktop or Claude Code, using n8n's [instance-level MCP server](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/connect-to-n8n-mcp-server). This approach exposes tools to search, create, and configure agents alongside the workflow tools the MCP server already provides.

{% hint style="info" %}
**Reconnect existing MCP clients**

If you connected an MCP client to your n8n instance before agents were available, you'll need to reconnect the client to access the agent management tools. Go to **Instance settings > Instance-level MCP** and reconnect your client to get the new permissions for managing agents through MCP.
{% endhint %}

### Run agents on a schedule

Schedules let agents run on their own on a recurring basis. Add a schedule from the **Schedules** section, describe the task the agent should complete, and pick a frequency:

* Hourly
* Daily
* Weekly
* Monthly
* Custom cron

Schedules run only against the published version of the agent. n8n shows the next run time, the last run time, and the outcome of the last run for each schedule.

### Use agents in workflows

You can use agents within your workflows in two ways:

* **Create agents inline**: Add an agent as a node directly in a workflow. This lets you build and configure an agent without leaving the workflow editor.
* **Message existing agents**: Send messages to already created agents from a workflow. This lets you access published agents and integrate their capabilities into your automation.

#### Message an Agent node

Both options use the [Message an Agent](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/core-nodes/n8n-nodes-base.messageanagent) node. Choose the agent to message and write the message to send. The agent runs its own reasoning loop, calls its own tools and skills, and returns a reply that the nodes after it can use.

The node can also:

* Stream the reply as the agent generates it, through connected Chat and Webhook triggers.
* Reuse a session, so the agent remembers earlier messages. Without one, each execution starts a fresh conversation.
* Constrain the reply to a JSON schema, so later nodes receive predictable fields.

Each message counts as one execution, the same as any other workflow execution.

To let an agent hand work to another agent, connect **Message an Agent Tool** to the **Tool** input of the AI Agent node.

### Self-hosted

There are two ways to set up agents on self-hosted n8n:

* **Build manually**: Agents are on by default. You pick the model, write the instructions, and attach tools and skills yourself. An instance owner or admin can turn agents on or off in **Instance settings > Agents**.
* **Full experience**: also set up [n8n Assistant](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/set-up-n8n-assistant) (`instance-ai`) for AI-assisted building, where you describe an agent and n8n scaffolds it. The knowledge base needs a configured sandbox, and connecting channels needs a public `WEBHOOK_URL`.

{% hint style="info" %}
**Feature availability**

Agents are available on all self-hosted plans from n8n 2.32.3.
{% endhint %}

{% hint style="warning" %}
Queue mode isn't supported for agents yet, and connecting channels (such as Telegram) can fail. Run agents in regular mode for now.
{% endhint %}

For the environment variables and setup steps, see [Enable agents](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/set-up-n8n-assistant#enable-agents).

### Agent executions and pricing

One turn with an agent counts as one execution. A turn is a single exchange, where you send the agent a message and it produces a response.

Agents share the same execution quota as workflows. Executions from your agents and workflows count toward the same total on your plan.

## Related resources

* [Build](../README.md)
* [Understand workflows](../understand-workflows/README.md)
* [Build apps](../build-apps/README.md)
* [Ways of building workflows](../ways-of-building-workflows/README.md)
* [Manage workflows](../manage-workflows/README.md)
* [Flow logic](../flow-logic/README.md)
* [Work with data](../work-with-data/README.md)
* [Code in n8n](../code-in-n8n/README.md)
* [Integrate AI](../integrate-ai/README.md)
* [Keyboard shortcuts](../keyboard-shortcuts.md)
