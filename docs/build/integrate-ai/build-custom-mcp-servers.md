---
description: >-
  Package workflows, agents, nodes, and skills into your own MCP server, share it
  with your project, and connect AI clients to it.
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
  anchors:
    visible: true
status: preview
tags:
  - tag: preview
    primary: true
---

# Build custom MCP servers

Custom MCP servers let you bring workflows, agents, nodes, and skills together in one shareable package. You then share the package with your team through a unique MCP connection. Find custom MCP servers in the **MCP** tab of a project.

{% hint style="info" %}
**Feature availability**

Custom MCP servers are available on:

* **n8n Cloud:** Starter, Pro
* **Self-hosted:** Community, Registered Community, Business

Custom MCP servers are available from n8n 3.6.0.
{% endhint %}

{% hint style="info" %}
**Preview status**

Custom MCP servers are in [Preview](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#feature-maturity-preview-ga-deprecated-and-removed) and may change in future releases. They aren't on every instance yet. Avoid relying on them in production.
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/KbKP88R2IFii1k97togq/" %}

## What custom MCP servers are for

Use a custom MCP server to convert workflows, agents, skills, and nodes into a set of tools that you can give your team, such as "Marketing tools" or "Support triage". The team uses the tools in the AI clients they already have, such as Claude, ChatGPT, or Cursor. You choose each tool, its name, and its description. People connect with their own n8n account, and see only the tools you added.

n8n has three ways to offer tools over MCP:

| Option | Use it when |
| ------ | ----------- |
| Custom MCP server | You need control and visibility over what a server does. You choose each tool and who can connect, you can block a person, and the log shows each tool call with the person, the client, and the result. Each project can have multiple servers. |
| [Instance-level n8n MCP server](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/connect-to-n8n-mcp-server) | You want an AI client to build, change, and run workflows on the whole instance. |
| [MCP Server Trigger](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/core-nodes/n8n-nodes-langchain.mcptrigger) node | You already have an MCP server that one workflow builds. For a new server, use a custom MCP server. Unlike the node, a custom MCP server combines workflows, agents, nodes, and skills from the whole project, always has people sign in with their n8n account, and logs each tool call. |

## What a custom MCP server contains

A server belongs to one project. It has a name, a URL, a description, and the items that you add. Each item is a tool or a skill that AI clients can use:

| Item | What AI clients get | Requirements |
| ---- | ------------------- | ------------ |
| **Workflows** | A tool that runs the workflow and returns its output | The project owns the workflow, the workflow is published, and it starts with a supported trigger. See [Add workflows as tools](build-custom-mcp-servers.md#add-workflows-as-tools). |
| **Agents** | A tool that sends a message to the agent and returns its answer | The agent is published. See [Add agents as tools](build-custom-mcp-servers.md#add-agents-as-tools). |
| **Tools** | A tool that runs one node, such as an HTTP request or a Slack message | The node can run as a tool. See [Add nodes as tools](build-custom-mcp-servers.md#add-nodes-as-tools). |
| **Skills** | Instructions that the AI client reads | A [skill](../agentic-context-management/skills.md) of the project, or a Global skill. See [Add skills](build-custom-mcp-servers.md#add-skills). |

The server's description goes to AI clients as the server's instructions. Each tool's description tells AI clients when to call the tool.

### Server limits

| Limit | Value |
| ----- | ----- |
| Server name | 128 characters |
| Server URL | 64 characters. Lowercase letters, digits, and single hyphens between them. Unique on the instance. |
| Server description | 2,000 characters |
| Tool name | 64 characters. Lowercase letters, digits, and underscores. Unique in the server. |
| Tool description | 2,000 characters |
| Input description | 1,000 characters |
| Fixed input value | 16 KB |
| Skills in one server | 100 |

The tool names `list_skills` and `read_skill` are reserved for the n8n MCP server. The server uses them to give its skills to AI clients.

## Who can build and connect

A server's project decides who can change it and who can connect to it:

| Role | View the server | Create, edit, and delete servers | Connect an AI client |
| ---- | --------------- | -------------------------------- | -------------------- |
| Project admin | Yes | Yes | Yes |
| Project editor | Yes | Yes | Yes |
| Project viewer | Yes | No | Yes |
| Chat user | No | No | Yes |
| Owner of a personal project | Yes | Yes | Yes. In a personal project, only the owner can connect. |

People outside the project can't connect, even with the server URL. Instance owners and admins can see and manage the servers of every project.

## Create a custom MCP server

1. Open a project, then select the **MCP** tab. You can also select **+** > **New MCP server** in the left menu.
2. Select **Create MCP server**.
3. In **Project**, choose the project. Only members of this project can connect.
4. In **Name**, enter a name, for example `Marketing tools`.
5. Check the **URL**. n8n fills it in from the name. AI clients connect to this URL.
6. Optional: in **Description**, say what the server is for and who uses it. AI clients read this when they connect.
7. Select **Create**.

n8n opens the server on the **Build** tab. Add the items in **Capabilities**.

The server URL has the form `https://<your-n8n-host>/mcp-servers/<url-field-value>`, where `<url-field-value>` is the value in **URL**. A URL that a deleted or renamed server used stays reserved while the project exists, so no other server can take it.

## Add workflows as tools

1. On the **Build** tab, select **Add workflow**.
2. Select the workflows. n8n lists the workflows that the project owns, and shows why a workflow can't be a tool.
3. Select **Add**.

n8n writes a draft of the tool name and description for each workflow. Check them, and change them if necessary. See [Name and describe tools](build-custom-mcp-servers.md#name-and-describe-tools).

A workflow can be a tool when it meets all of the following criteria:

* The project owns it. A workflow that another project shares with this project can't be a tool.
* It's published. A server always runs the published version.
* It starts with one of these triggers: **Execute Sub-workflow Trigger**, **Webhook**, **Form Trigger**, **Chat Trigger**, or **Schedule Trigger**.
* Its settings allow calls from other workflows.
* It has no node that can't run as a tool.

From n8n 3.7.5 and n8n 3.8.1, you need the `workflow:list`, `workflow:read`, and `workflow:execute` permissions in the server's project to add workflows as tools. You need the same permissions to change the inputs of a workflow tool, to generate a draft of its name and description, and to restore a server version that adds or changes a workflow tool. Project admins and project editors have these permissions. Without them, n8n hides **Add workflow** and you can't change the inputs of a workflow tool. In earlier versions, permission to edit the server is enough.

### Inputs and output of a workflow tool

Select a workflow tool, then open **Advanced**. **Inputs** lists the inputs that the workflow trigger declares. For each input, choose where the value comes from:

* **AI**: the AI client fills in the value. Add a **Description for the model** that says what to send, for example the format.
* **Fixed**: n8n sends the same **Value** on every call. AI clients don't see this input.

**Output** shows the output fields of the last successful execution. AI clients get the result as JSON text. Run the workflow once to see its output fields.

## Add agents as tools

1. On the **Build** tab, select **Add agent**.
2. Select a published agent of the project.
3. Select **Add**.

An AI client sends a message to the agent and gets its answer. An agent can't ask an AI client for approval. If one of the agent's tools has **Require approval** on, the call returns an error when the agent tries to use that tool. To prevent this, turn off **Require approval** for that tool in the agent.

## Add nodes as tools

1. On the **Build** tab, select **Add tool**.
2. Select a node, then set its parameters and its credential.
3. Save the tool.

Set the parameters that AI clients mustn't change to fixed values. For the **HTTP Request** node, n8n needs these values to be fixed:

* The URL. A URL that uses an expression isn't allowed, because an AI client could change it.
* The proxy, and the next page URL in pagination. n8n doesn't allow a proxy from an expression, or a next page URL that comes from the response.

The credential must belong to the project or be shared with it.

## Add skills

1. On the **Build** tab, in **Skills**, select **Add skill**.
2. Search for a skill, then select **Add**. You can add the project's skills and Global skills.

AI clients get the skills in one of two ways:

* A client that supports the [MCP skills extension](https://modelcontextprotocol.io/seps/2640-skills-extension) reads them as resources, and loads a skill when a task matches its description.
* Other clients get two tools, `list_skills` and `read_skill`, that do the same reads.

A server serves the latest saved version of each skill. A skill that someone deleted or moved to another project stops working in the server. Remove it from the server.

## Name and describe tools

AI clients see each tool's name and description, and use them to decide which tool to call. When you add a workflow, n8n writes a draft with n8n Assistant. Select **Generate** to write a new draft.

* Use a name that says what the tool does, for example `create_support_ticket`.
* Start the description with when to call the tool, then say what it returns.
* Describe each AI input, so that the client sends a value in the right format.

A tool without a description shows **Add a description**. AI clients need it to pick the right tool.

## Build a server with n8n Assistant

On a server, select **Assistant** to open n8n Assistant. It can add tools, improve their descriptions, and get a workflow ready to be a tool. On an empty server, select **Build with Assistant**, then say what the server is for and who uses it. n8n Assistant picks the workflows and names each tool.

## Build a server from an MCP client

An MCP client connected to the [instance-level n8n MCP server](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/connect-to-n8n-mcp-server) can build custom MCP servers with these tools:

| Tool | What it does |
| ---- | ------------ |
| `list_custom_mcp_servers` | Lists the servers you can see |
| `get_custom_mcp_server` | Reads a server with its tools and skills |
| `create_custom_mcp_server` | Creates a server |
| `update_custom_mcp_server` | Changes a server's name, URL, description, or skills |
| `delete_custom_mcp_server` | Deletes a server |
| `list_custom_mcp_server_tool_candidates` | Lists the workflows, agents, and skills that you can add, and why an item can't be added |
| `add_custom_mcp_server_workflow_tools` | Adds workflows as tools |
| `add_custom_mcp_server_agent_tool` | Adds an agent as a tool |
| `add_custom_mcp_server_node_tool` | Adds a node as a tool |
| `update_custom_mcp_server_tool` | Changes a tool's name, description, or inputs |
| `remove_custom_mcp_server_tool` | Removes a tool |

The roles of [Who can build and connect](build-custom-mcp-servers.md#who-can-build-and-connect) apply to these tools.

From n8n 3.7.5 and n8n 3.8.1, `list_custom_mcp_server_tool_candidates` with workflows, `add_custom_mcp_server_workflow_tools`, and a change of inputs with `update_custom_mcp_server_tool` also need the `workflow:list`, `workflow:read`, and `workflow:execute` permissions in the server's project. Without them, the tool returns `ok: false` with the error `You need the permission to list, read, and execute the workflows of this project.`

When you connect an MCP client with OAuth, the consent screen shows these tools in the **Custom MCP servers** group:

| OAuth scope | Tools |
| ----------- | ----- |
| `mcpServer:read` | `list_custom_mcp_servers`, `get_custom_mcp_server` |
| `mcpServer:write` | All the tools in the table above |

## Test a server in your own AI client

Before you share a server, connect it to your own AI client:

1. Open the server, then select **Connect**.
2. Choose your AI client, and follow the steps.

The steps are the same as on the share page. See [Connect an AI client to a custom MCP server](build-custom-mcp-servers.md#connect-an-ai-client-to-a-custom-mcp-server).

## Share a server

Open the server's **Options menu** <img src="../.gitbook/assets/three-dot-options-menu.png" alt="Options menu icon" data-size="line">, then select **Copy share link**. Send the link to the project's members. You can share a server after you add one or more tools.

The share page shows the server's name, its tools, its URL, and the setup steps for each AI client. People who aren't signed in to n8n see a message that they must sign in. Only members of the project can connect. For a personal project, only the owner can connect.

To copy only the server URL, select **Copy server URL**.

## Connect an AI client to a custom MCP server

Open the share link, then choose your AI client. The share page has steps for these clients:

| Client | How to add the server |
| ------ | --------------------- |
| Claude | Select **Add to Claude**, or in Claude go to **Customize** > **Connectors**, select **Add custom connector**, and paste the URL. On Claude Team and Enterprise plans, an owner adds the server for the organization, then each person connects with their own account. |
| ChatGPT | On the web, open **Plugins** and select **+**. Select **Add custom MCP server**, enter the server URL, and choose OAuth. On ChatGPT Business plans, only admins and owners can add plugins. |
| Mistral Vibe | Open **Connectors**, select **Add Connector**, open **Custom MCP Connector**, enter a name without spaces, and paste the URL. Only an administrator can add a custom connector. |
| Claude Code, Codex, Gemini CLI | Run the command from the share page in a terminal, then run the sign-in command. |
| Cursor, VS Code | Select **Add to** and the client name, or paste the URL where the client asks for a server URL. |
| Antigravity, Devin | Add the entry from the share page to the MCP configuration file of the client. |

After you add the server, the client opens n8n. Sign in, then select **Allow**. The client can now see the server's tools, and use them on your behalf.

n8n refuses the connection in these cases:

* You aren't a member of the server's project.
* Your role in the project can't connect.
* A project admin or editor blocked you. See [Manage who can connect](build-custom-mcp-servers.md#manage-who-can-connect).

## Manage who can connect

The **Access** tab of a server lists each person who connected, with their client, **First use**, and **Last use**. Open the person's **Options menu** <img src="../.gitbook/assets/three-dot-options-menu.png" alt="Options menu icon" data-size="line"> for these actions:

| Action | What it does |
| ------ | ------------ |
| **Block** | All the person's clients lose access now. The person can't connect again until you restore access. |
| **Restore access** | Ends the block. The person must sign in again from their AI client. |
| **Remove** | Deletes the person's connections from the list and ends a block. A member of the project can connect again. |

To stop a person from connecting for good, remove them from the project.

## Read the tool call log

The **Logs** tab lists each tool call with the **Tool**, the **Person**, the **Client**, the **Status**, the start time, and the **Run time**. A call has one of these statuses:

* **Succeeded**: the tool returned a result.
* **Error**: the tool returned an error.
* **Unfinished**: the run didn't end before the call returned.

Filter the log by tool, person, status, or start time. Select **View execution** to open a workflow tool's execution. Turn on **Auto refresh** to see new calls as they come in.

## Rename, change the URL, or delete a server

Open the server's **Options menu** <img src="../.gitbook/assets/three-dot-options-menu.png" alt="Options menu icon" data-size="line">:

* **Rename**: change the name. To change the URL too, select **Change the URL too**. The old URL stays reserved and stops working. Each person who connected must add the new URL and sign in again. n8n shows how many people this affects.
* **Delete**: AI clients lose access to the tools now. The URL stays reserved while the project exists. You can't undo this.

## Tools that stop working

n8n checks a server's tools each time you open it. A tool that can't run shows a badge, and AI clients get an error when they call it:

| Badge | Cause | Fix |
| ----- | ----- | --- |
| **Not published** | The workflow or the agent isn't published. | Publish it. |
| **Workflow deleted** | Someone deleted the workflow or the agent. | Remove the tool. |
| **Trigger missing** | The workflow doesn't start with a supported trigger. | Add a supported trigger. |
| **Unsupported node** | The workflow uses a node that can't run as a tool. | Remove the node. |
| **Calls not allowed** | The workflow settings don't allow calls from other workflows. | Change the workflow settings. |
| **Fixed value invalid** | A fixed input value doesn't match the type of the trigger input. | Update the value in **Advanced**. |

A tool also stops working when its workflow or agent moves to another project, when its credential isn't available to the project, or when agents are off on the instance.

## Turn custom MCP servers on or off

Instance owners and admins control custom MCP servers for the whole instance:

1. Select **Instance settings** > **MCP servers**.
2. Turn **Enable MCP servers** on or off.

Once the feature is available on the instance, the **Enable MCP servers** switch is on by default, except on the Enterprise plan. On Enterprise, the switch is off until an instance owner or admin turns it on. An Enterprise instance that already has an active server keeps the switch on.

When custom MCP servers are off, n8n hides the **MCP** tab and blocks the server URLs. Saved servers stay, and work again when you turn custom MCP servers back on.

## Turn on custom MCP servers on a self-hosted instance

n8n is turning on custom MCP servers gradually, with the `155_custom_mcp_servers` feature flag. To turn them on yourself, set `N8N_FEATURE_FLAG_OVERRIDES`. For example, add this value to your `.env` file. If `N8N_FEATURE_FLAG_OVERRIDES` already has other entries, keep them in the same JSON object.

```bash
N8N_FEATURE_FLAG_OVERRIDES='{"155_custom_mcp_servers":"test"}'
```

Restart n8n to apply the change. The value must be the string `"test"`. A boolean value, such as `true`, doesn't turn custom MCP servers on.

Custom MCP servers are part of the `mcp-servers` module. If you turned off this module with `N8N_DISABLED_MODULES`, custom MCP servers are off too.

### Custom MCP server environment variables

| Variable | Default | What it does |
| -------- | ------- | ------------ |
| `N8N_MCP_SERVERS_MAX_CONCURRENT_RUNS` | `10` | The maximum number of tool calls that can run at the same time for each server, in each main process. When a server reaches this limit, n8n answers new calls with an error that says the server is busy. Set to `0` to remove the limit. |
| `N8N_MCP_SERVERS_RATE_LIMIT` | `100` | The maximum number of requests from one IP address to the server URLs, in each five-minute window. Set to `0` to remove the limit. |

## Troubleshoot custom MCP servers

### The MCP tab doesn't appear

On a self-hosted instance, first check the feature flag. When the flag is off, n8n also hides **Instance settings** > **MCP servers**. See [Turn on custom MCP servers on a self-hosted instance](build-custom-mcp-servers.md#turn-on-custom-mcp-servers-on-a-self-hosted-instance).

Then check that custom MCP servers are on in **Instance settings** > **MCP servers**.

### A workflow doesn't appear in Add workflow, or you can't select it

The workflow must belong to the server's project, be published, start with a supported trigger, allow calls from other workflows, and have no node that can't run as a tool. See [Add workflows as tools](build-custom-mcp-servers.md#add-workflows-as-tools).

### A tool call returns "The workflow is still running"

A tool call waits 50 seconds for its execution, because most AI clients stop waiting after 60 seconds. If the execution takes longer, the call returns this message and the execution continues. The tool call log shows the call as **Unfinished**. Make the workflow faster, or start the long part in a separate workflow.

### An AI client says that the server is busy

The server reached the limit of tool calls that can run at the same time. Try again later. On a self-hosted instance, change `N8N_MCP_SERVERS_MAX_CONCURRENT_RUNS`.

### An AI client stops working after a URL change

Each person must add the new URL to their client and sign in again. The old URL doesn't redirect.

## Related resources

* [Integrate AI](./)
* [MCP servers](mcp-servers.md)
* [Understand AI components](understand-ai-components/README.md)
* [LangChain in n8n](langchain-in-n8n.md)
* [Test and improve AI workflows](test-and-improve-ai-workflows/README.md)
* [AI examples](ai-examples.md)
* [Skills](../agentic-context-management/skills.md)
* [Build and manage agents](../build-and-manage-agents/)
* [Use n8n Assistant](../ways-of-building-workflows/n8n-assistant.md)
* [Connect to n8n MCP server](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/connect-to-n8n-mcp-server)
* [MCP server tools reference](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/connect-to-n8n-mcp-server/mcp-server-tools-reference)
