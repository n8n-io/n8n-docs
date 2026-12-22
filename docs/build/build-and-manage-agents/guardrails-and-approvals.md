---
title: Guardrails and approvals
status: preview
description: >-
  Add guardrails to constrain what an n8n agent does, set spend budgets, and use approvals to let people or workflows review sensitive requests before they run.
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
tags:
  - tag: preview
    primary: true
---

# Guardrails and approvals

Add guardrails to constrain what an agent does, and approvals to let people review sensitive requests before they run.

{% hint style="info" %}
**Feature availability**

Agent guardrails and budgets are available from n8n 3.7.0.
{% endhint %}

{% hint style="info" %}
**Preview status**

Agent guardrails and approvals are in Preview and may change in future releases. Avoid relying on them in production. See [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#feature-maturity-preview-ga-deprecated-and-removed).
{% endhint %}

Guardrails are rules you attach to an agent. They apply to the whole agent, so you set them up once instead of on each tool. When an event the guardrail checks breaks a rule, the agent runs the response you configured under **When it triggers**: **Block execution**, **Redact the match**, or **Send to review**. Approvals pause the agent until a person or an approval workflow decides what happens next. You can use approvals from a guardrail, from a tool call, or both.

Agent guardrails are separate from the [Guardrails node](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/core-nodes/n8n-nodes-langchain.guardrails), which checks text inside a workflow.

{% hint style="warning" %}
If human review is off on the instance, the agent's guardrails don't run. If a review request can't reach a reviewer, the tool call continues.
{% endhint %}

## Add a guardrail

Each guardrail has a type (what to check), a response (what the agent does when the check fires), and a scope (which events and tools it checks). Agents have no guardrails until you add them.

1. Open the agent in the Agent Builder.
2. Go to the **Guardrails** section and select **Add guardrail**.
3. Name the guardrail, for example *Jailbreak prevention*.
4. Under **Guardrail type**, pick a default type, or build a custom check with a workflow.
5. Configure the check. For **Blocked keywords**, add the keywords to block.
6. Under **When it triggers**, pick the response: **Block execution**, **Redact the match**, or **Send to review**.
7. Under **Where it runs**, choose when the guardrail checks. n8n selects all four by default, and you must keep at least one:
   * **User messages agent**
   * **Agent responds to user**
   * **Agent calls a tool**
   * **Tool responds to agent**
8. Use **Run on all tools** to choose which tools the guardrail checks. It's on by default. Turn it off to select specific tools. This applies to the two tool events.
9. Select **Save**. To delete the guardrail, open it and select **Remove**.

### Default guardrails

n8n ships these guardrails out of the box:

| Type | What it checks | Default response |
| --- | --- | --- |
| **Blocked keywords** | Words or phrases you list. | Block execution |
| **PII detection** | Personally identifiable information, such as names, emails, or ID numbers. | Redact the match |
| **Secret keys** | API keys, tokens, and other credentials. | Redact the match |
| **URL control** | URLs that aren't in your **Allowed URLs** list or don't use an **Allowed scheme**. | Block execution |
| **Jailbreak detection** | Attempts to bypass the agent's instructions. | Block execution |
| **NSFW detection** | Content that isn't safe for work. | Block execution |
| **Topical alignment** | Requests that drift off the topics you define. | Block execution |

### Custom guardrails with a workflow

For a check the defaults don't cover, build the rule as a workflow. The agent calls the workflow for each message the guardrail checks, your logic decides whether the request passes, and the workflow returns the result to the agent.

Build the workflow from the guardrail template:

1. A **Request from agent** trigger receives the input from the agent.
2. Your own logic runs the check.
3. A **Respond to agent** node returns whether the guardrail passed, with an optional reason.

## Guardrail responses

When a guardrail fires, the agent runs one of three responses:

| Response | What happens |
| --- | --- |
| **Block execution** | The agent stops and doesn't run the request or tool call. |
| **Redact the match** | The agent removes the matched text and continues with the request. |
| **Send to review** | The agent sends the request to an approval workflow and continues based on its decision. See [Approvals](#approvals). |

Not every type supports every response. Pattern-based types (keywords, PII, secret keys, URLs) support all three. Model-based types (jailbreak, NSFW, topical alignment) and custom workflow guardrails support **Block execution** or **Send to review**.

## Budgets

Set budgets in **Usage and limits**. Budgets cover the estimated cost of the agent's model, including memory and guardrail checks. They don't cover n8n Assistant usage.

| Setting | What happens |
| --- | --- |
| **Cost cap per session** | The agent stops when a session reaches the cap. |
| **Monthly budget** | The agent stops when it reaches the budget. Set a **Budget alert** to get a warning at a percentage of the budget first. |

When a run stops, the chat offers **Increase cap** to raise the limit and continue.

## Approvals

An approval pauses the agent until a person or a workflow confirms the action. Guardrail reviews always use an approval workflow, while tool approvals can route to a connected channel, the user in the chat, or an approval workflow.

### Approve through a connected channel

If the agent has a connected channel such as Slack or Microsoft Teams, you can route tool approvals through it. Pick a user or a channel the approval goes to, and the reviewer approves or rejects from where they already work. For example, send the request to a manager on Slack before the agent sends an email or updates a production record.

Guardrail reviews always go to an approval workflow. You can't send them to a channel.

### Approve through a workflow

Build an approval workflow when you want custom logic to approve the request, or when the reviewer isn't on a connected channel.

Build the workflow from the approval template:

1. A **Request from agent** trigger receives the request.
2. Your approval logic runs. This can be a notification, a wait-for-input node, or a rule that automatically approves certain cases.
3. A **Respond to agent** node returns the decision.

The agent pauses while the workflow runs and continues once the response comes back.

{% hint style="info" %}
**One template, two uses**

The same **Request from agent** and **Respond to agent** nodes power custom guardrail workflows and approval workflows. The difference is what the workflow returns: a guardrail workflow returns whether the check passed; an approval workflow returns whether to approve the action.
{% endhint %}

### Require approval on a tool

Tools support human-in-the-loop approval on their own. Turn it on so the agent pauses before running the tool.

1. Open the agent and select the tool.
2. Turn on **Require approval**.
3. Pick who approves: the user in the chat, a user or channel on a connected channel, or an approval workflow.

For an MCP server tool, set **Require approval** to **Ask all** or **Ask selected**, and choose the tools.

Routing a tool approval to a second party, such as a manager, HR, or an admin, keeps the chat smooth for the end user while the right reviewer owns the sensitive action. Routing to an approval workflow lets you automatically approve the clear cases and only notify a person for the rest.

## Audit guardrail hits

Every guardrail that fires is visible in the agent session. Open the session, find the tool call or message that triggered the rule, and see which guardrail ran, what it matched, and the response it produced.

Use the session view to review why an agent blocked a request, redacted a match, or waited on an approval.

## Related resources

* [Build and manage agents](./)
* [Connect an agent to Microsoft Teams](microsoft-teams/README.md)
* [Connect an agent to WhatsApp](whatsapp/README.md)
* [Connect an agent to your app with the API channel](api/README.md)
* [Integrate AI](../integrate-ai/README.md)
* [Guardrails node](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/core-nodes/n8n-nodes-langchain.guardrails)
