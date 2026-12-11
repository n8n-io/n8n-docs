---
title: Use n8n Assistant
description: >-
  Use n8n Assistant to create, edit, test, and troubleshoot n8n workflows from
  a chat.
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
---

# Use n8n Assistant

n8n Assistant is a chat-based agent in n8n that helps you create, edit, test, and troubleshoot workflows from natural language. It can also build agents and help with instance tasks, such as renaming or publishing workflows.

Describe what you want to automate. n8n Assistant can plan the workflow, build it in your selected project, test it, and help you fix errors.

The result is a normal n8n workflow. You can open it, inspect it, edit it, test it, and publish it like any other workflow.

{% hint style="info" %}
**Feature availability**

n8n Assistant is available on:

- **n8n Cloud:** Starter, Pro, Enterprise
- **Self-hosted:** Community, Registered Community, Business, Enterprise
{% endhint %}

{% hint style="info" %}
**Limited enterprise readiness**

n8n Assistant has Limited enterprise readiness. It partially supports the following Enterprise capabilities:

- **RBAC and project scoping**
- **Data residency**
- **Queue mode and multi-main**
- **Environments and source control**

Other Enterprise capabilities either don't apply to n8n Assistant or it doesn't support them yet. Refer to [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#enterprise-capabilities) for the full list of Enterprise capabilities.
{% endhint %}

n8n Assistant can make mistakes. Always review generated workflows before using them in production.

## What n8n Assistant can help with

You interact with n8n Assistant in a chat. It can use tools inside n8n to help you create and debug workflows.

You can ask n8n Assistant to:

* **Create workflows:** describe the automation you want, and n8n Assistant can generate a workflow.
* **Build and manage agents:** describe the agent you want, and n8n Assistant can suggest instructions, tools, and skills to add. It can also archive agents you no longer need, after you confirm each one. Agents also run on self-hosted with the `agents` module. See [Build and manage agents](../build-and-manage-agents/) and [Enable agents](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/set-up-n8n-assistant#enable-agents).
* **Connect MCP servers:** connect a server from the [MCP servers](../integrate-ai/mcp-servers.md) registry directly to the assistant, both to perform tasks and to gather context while it builds workflows for you.
* **Work in your browser:** connect [Browser Use](n8n-assistant/browser-use.md) so n8n Assistant can browse sites, fill in forms, and set up credentials for you.
* **Edit workflows:** ask it to change a workflow, add nodes, update logic, or adjust configuration.
* **Test and troubleshoot workflows and agents:** ask it to run checks, inspect relevant errors, and suggest fixes. From the agent builder, you can send agent sessions that ended in errors to n8n Assistant to investigate.
* **Help with credentials:** prompt you to select an existing credential or create a new one, without pasting secrets into chat.
* **Use n8n resources:** create or update supporting resources such as [Data Tables](../work-with-data/data-tables.md) when needed.
* **Research approved websites:** when web access is enabled, n8n Assistant asks for permission before accessing a domain.
* **Pick up recent work:** ask about a workflow you built earlier or an execution that failed, and n8n Assistant can find it from instance context without you naming it.

## What n8n Assistant knows about your instance

At the start of a conversation, n8n Assistant receives instance context: a short summary of the project you opened it in. This helps n8n Assistant respond to prompts such as "find the last failed execution" without you naming a workflow.

Instance context draws on three sources:

| What instance context reports                                      | Source                    |
| ------------------------------------------------------------------ | ------------------------- |
| Which workflows exist in the project, and their publication status | Your workflows            |
| Recent changes and who made them                                   | The instance activity log |
| Which workflows ran, how many failed, and the last failure         | Your execution history    |

n8n Assistant gets an initial summary with your first message in a conversation. The summary limits the number of workflows, activity entries, and execution records it includes. n8n Assistant can retrieve more details when needed. After that, each message carries only what changed since then. Start a new conversation for unrelated work, and n8n Assistant reads the project again from the start.

Instance context, activity recording, node context, folder exploration, and Assistant skills are on for every instance that has n8n Assistant. You don't need a feature flag to turn them on. This includes self-hosted instances with telemetry turned off.

### Turn off activity recording

n8n records workflow and credential changes in the instance activity log by default. On a self-hosted instance, set the `N8N_ACTIVITY_LOG_ENABLED` environment variable to `false` to stop activity recording. The default is `true`.

With activity recording off, n8n doesn't add new entries to the activity log, so instance context can't report recent changes.

The `N8N_INSTANCE_AI_NODE_CONTEXT_ENABLED` and `N8N_INSTANCE_AI_FOLDER_EXPLORATION_ENABLED` environment variables no longer exist. You don't need to set them. For the rest of the self-hosted configuration, see [Set up n8n Assistant](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/set-up-n8n-assistant).

### What n8n Assistant can look up from instance context

Instance context holds pointers, not contents. From it, n8n Assistant can:

* **Read further back through recent changes.** Instance context covers a recent window. n8n Assistant can list older entries, filter to workflow or credential changes, or open one entry to see a single workflow's recent change history.
* **Open the live record.** Every line carries an ID, so n8n Assistant can fetch the workflow, execution, or credential it points to.

Activity entries follow your [activity log retention settings](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/set-up-n8n-assistant#enable-instance-context). Executions follow your [execution data retention settings](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/scaling/manage-execution-data). If n8n has pruned an activity entry, n8n Assistant continues without it.

### How n8n Assistant learns which nodes you use

n8n Assistant can ask how many workflows in a project use each node type, instead of reading every workflow to work out your conventions. It reports counts of node types, never parameter values, so it can tell that 10 of your 10 workflows use the **Slack** node, never how you configured any of them. To follow a convention rather than name it, n8n Assistant reads one workflow in full.

### What instance context doesn't include

The activity log records that a change happened, not what the change contained. To answer questions about a workflow's structure or configuration, n8n Assistant reads the workflow itself.

Instance context doesn't include:

* **Parameter values.** A change entry names the node types you added or removed, and which settings you changed. It never records the values you set.
* **Individual nodes.** A save entry names added or removed node types, not individual nodes. Adding a second **Slack** node changes the total node count but doesn't add a new type.
* **Every node type in a large change.** When one save exceeds the node type limit, the entry lists a subset and reports the total.
* **Work in projects you didn't open.** See [Instance context stays inside one project](n8n-assistant.md#instance-context-stays-inside-one-project).

## How n8n Assistant applies your preferences

{% hint style="info" %}
**Feature availability**

Preferences are available from n8n 2.40.0. Saving preferences from n8n Assistant is available from n8n 2.42.0.
{% endhint %}

{% hint style="info" %}
**Preview status**

Preferences are part of agentic context management, which is in Preview and may change in future releases. Avoid relying on them in production workflows.
{% endhint %}

[Preferences](../agentic-context-management/preferences.md) are short instructions, such as "Name nodes in English, starting with a verb", that n8n Assistant applies every time it builds for you. n8n Assistant reads them on every message you send, so a preference you save or edit applies from your next message, even in an open conversation.

In a conversation, n8n Assistant applies the **Global** preferences, your own preferences, and the preferences of the project you opened the conversation in. If a preference conflicts with your prompt, n8n Assistant follows your prompt.

To see which preferences n8n Assistant applied to its latest reply, open the **+** menu in the chat input, then select **Preferences**.

When you state a lasting rule in the chat, for example "From now on, always add an error workflow", n8n Assistant saves it as a preference that applies only to you, in every project. It shows a card with the saved text. Select **Edit** on the card to change the text or the scope, or to remove the preference. Instance owners and admins can stop n8n Assistant from saving preferences with the **Save preferences from chat** permission in **Instance settings** > **Assistant** > **Permissions**.

To manage all your preferences, go to **Instance settings** > **Context** > **Preferences**.

From n8n 2.50.0, instance owners and admins can turn preferences off for the whole instance. With preferences off, n8n Assistant doesn't read or save preferences, and doesn't show the preference card. n8n keeps the saved preferences. Refer to [Turn preferences on or off for your instance](../agentic-context-management/preferences.md#turn-preferences-on-or-off-for-your-instance).

## Before you start

To use n8n Assistant, you need access to an n8n instance with the feature enabled.

Make sure that:

* You can access the project where you want n8n Assistant to work.
* You have permission to use the workflows, credentials, and resources needed for the task.
* You know what you want the workflow to do.

n8n Assistant uses the permissions of your n8n user. It can only access workflows, credentials, and resources that you have permission to use.

## Write effective prompts

Specific prompts help n8n Assistant produce better results with fewer iterations.

When you write a prompt, include:

* what should trigger the workflow,
* which apps or services the workflow should use,
* what data the workflow should read, send, or update,
* what should happen when the workflow succeeds,
* what should happen when the workflow fails,
* whether n8n Assistant should ask before publishing the workflow.

## Example prompts

### Create a workflow

```
Create a workflow that checks Gmail every morning for invoices,
saves PDF attachments to Google Drive, and adds a row to a Data Table.
Ask me before publishing the workflow.
```

### Debug a failed execution

```
Debug the latest failed execution of this workflow.
Explain what failed, then suggest a fix before changing anything.
```

### Update an existing workflow

```
Update this workflow so failed orders are sent to Slack,
then retry the API request after 10 minutes.
```

### Archive an agent

```
Archive the Support triage agent. I don't use it anymore.
```

## Review AI-generated changes

n8n Assistant can take actions in your n8n instance, but you stay in control.

Before you use an AI-generated workflow in production:

* Review the workflow logic.
* Check node configuration and credentials.
* Test the workflow with expected input data.
* Check execution results and error handling.
* Confirm that the workflow doesn't perform unintended actions.

n8n Assistant asks for confirmation before high-impact actions, such as publishing, deleting, or making other important changes.

## Approve Assistant actions and respect project limits

n8n Assistant only takes destructive actions after you approve them, and only within the permissions you have in the current project. Archiving an agent shows how these limits work.

### Archive an agent from the chat

Ask n8n Assistant to archive an agent, and it unpublishes the agent. n8n keeps the agent's data.

To archive an agent from the chat, you need:

* The `agent:delete` permission in the current project.
* Agents turned on for your instance. See [Enable agents](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/set-up-n8n-assistant#enable-agents).
* A writable instance. n8n Assistant can't archive agents on read-only or protected instances.

n8n Assistant shows a separate confirmation for each agent it archives. If you deny a confirmation, n8n Assistant doesn't archive that agent.

If more than one agent has the name you gave, n8n Assistant asks which one you mean before it continues.

Archiving fails if:

* The agent is already archived.
* Someone is editing the agent.

## Use n8n Assistant on protected instances

On a protected instance, n8n Assistant can read Skills but can't change them. A protected instance is one connected to a read-only branch in source control.

n8n blocks every Skill write on a protected instance, including:

* Creating, editing, deleting, or moving Skills.
* Accepting source updates.
* Importing Skill packages.

If you try one of these actions, n8n shows the error `Cannot modify Skills on a protected instance.`

On a protected instance, n8n Assistant can still:

* List Skills.
* Get a Skill.
* List Skill sources.
* Discover a Skill source.

To change Skills, make the change on a writable instance, then sync it to the protected instance through source control. n8n Assistant suggests this when you ask it to change a Skill on a protected instance.

## Fix agent session errors with n8n Assistant

When agent sessions end in errors, the agent builder flags them and lets you send them to n8n Assistant to investigate.

### Find flagged sessions

When at least one session has an error flag, the **Sessions** tab in the agent builder shows an error icon. Hover over the icon to see a tooltip.

Open the **Sessions** tab to see a card above the session list. The card shows how many sessions have errors. It updates automatically while you have the tab open.

If you don't have permission to update the agent, the card doesn't appear. The session list still works.

### Act on flagged sessions

The card offers three actions:

* **Fix errors:** sends the flagged sessions to n8n Assistant, which reviews each session and looks closely at the turns that failed. After you send them, the button disappears.
* **View sessions:** filters the session list to the flagged sessions. It doesn't dismiss the flags.
* **Dismiss:** clears the flags and hides the card.

Sending sessions to n8n Assistant doesn't clear the flags. The card stays visible until you dismiss it.

The **Fix errors** button only appears when n8n Assistant is available on your instance. Without it, the card still shows **View sessions** and **Dismiss**.

One **Fix errors** action sends a limited number of sessions to n8n Assistant. n8n also checks your access to each session, and n8n Assistant only receives the sessions you can access.

### Filter sessions by ID

**View sessions** fills in the **Session IDs** filter with the flagged sessions. You can remove IDs from the filter one at a time. When you remove the last ID, the filter turns off and the list shows all sessions again. The filter indicator counts **Session IDs** as an active filter while it has values.

## Credential handling

Your credential secrets are never sent to the AI, and the AI never sees them.

n8n Assistant can read credential descriptions from n8n 2.41.0. From n8n 2.42.0, n8n Assistant only reads descriptions if your instance enables credential descriptions.

n8n Assistant uses available credential descriptions to help choose between credentials of the same type. For example, a description can identify a production account or a test account. If the choice remains unclear, n8n Assistant asks you which credential to use.

The AI can receive credential descriptions. Don't include API keys, passwords, or tokens in them.

When a workflow needs credentials, n8n Assistant prompts you with a credential card in the chat. From that card, you can:

* Select an existing credential that you have access to in the project.
* Create a new credential.

You can also ask n8n Assistant to create the credential for you in your browser with [Browser Use](n8n-assistant/browser-use.md#set-up-credentials-with-browser-use). The secret goes straight into the credential and the AI never sees it.

If you create a new credential yourself, you enter the secret in the standard n8n credential screen, not in the chat. Don't paste API keys, passwords, or tokens into the conversation.

## Web access

When you enable web access, n8n Assistant asks for permission before accessing an external domain.

Review the requested domain before you approve access.

## Limitations

Availability, supported actions, and behavior of n8n Assistant may change.

Be aware that:

* n8n Assistant may not support some actions yet.
* Some features may roll out gradually.
* n8n Assistant may ask for clarification more often than expected.
* Generated workflows may need manual review and correction.
* UI, credit usage, and supported resources may change.

## Data and privacy

n8n Assistant processes the information it needs to help build and troubleshoot workflows.

Depending on the task, this can include:

* your prompts and chat messages,
* workflow structure and node configuration,
* selected execution and error details used for troubleshooting,
* agent sessions you send to it from the agent builder,
* credential names, types, descriptions, or connection status,
* approved web pages or domains, when you enable web access,
* the names of the workflows in the project you opened it in,
* a record of recent workflow and credential changes in that project,
* which of those workflows ran, and which executions failed.

n8n Assistant doesn't require you to paste secrets into chat. Enter API keys, passwords, and tokens through the standard n8n credential screens.

{% hint style="warning" %}
Don't paste sensitive data into chat unless it's necessary for the task. AI-generated outputs can be incorrect, so review workflows and configurations before using them in production.
{% endhint %}

### Instance context stays inside one project

A conversation uses the project you opened it in. Automatic instance context and activity log searches read only that project. Workflow searches and node type counting can include other projects you have permission to read.

n8n Assistant reads instance context with your own permissions, and n8n checks them on every message rather than once at the start. If you lose access to the project, n8n Assistant stops reading it.

Looking up an activity-entry ID outside the conversation's project gives the same answer as looking up a missing entry. These requests don't reveal whether an entry exists in another project.

## Credit usage

On n8n Cloud, n8n Assistant uses [Assistant credits](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/use-n8n-cloud/assistant-credits), based on the tokens processed by the underlying AI model. Your plan includes a monthly allowance of Assistant credits that resets on the first day of every month. If you use it up, the instance owner can buy extra credits to keep using n8n Assistant until the next reset. Everyone on the instance shares one balance.

Assistant credits and [Gateway credits](../understand-workflows/use-gateway-credits.md) are separate. Assistant credits pay for your conversations with n8n Assistant, not for the AI models your workflows or agents call when they run. Gateway credits pay for those model calls, not for n8n Assistant. Topping up one doesn't add to the other.

Longer conversations, larger workflows, debugging sessions, and repeated iterations use more credits.

To reduce unnecessary usage:

* Be specific about the workflow goal and constraints.
* Start a new conversation for unrelated tasks.
* Review n8n Assistant's plan before asking it to build.
* Avoid asking it to regenerate the same workflow without adding new guidance.

To check your balance, open the credits menu in the n8n Assistant panel. For your plan's monthly allowance, see [n8n plans and pricing](https://n8n.io/pricing/).

Self-hosted n8n doesn't use Assistant credits. On a self-hosted instance, n8n Assistant runs on your own AI provider account. Refer to [Set up n8n Assistant](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/set-up-n8n-assistant).

## Related resources

* [Ways of building workflows](./)
* [Work with Browser Use](n8n-assistant/browser-use.md)
* [Use n8n MCP server](connect-to-n8n-mcp-server.md)
* [Use templates](use-templates.md)
* [Use Ask n8n AI](use-the-ai-assistant.md)
* [Use Chat Hub](chat-hub.md)
* [Preferences](../agentic-context-management/preferences.md)
* [Build and manage agents](../build-and-manage-agents/)