---
contentType: explanation
nodeTitle: Ask n8n AI
originalFilePath: manage-cloud/ai-assistant.md
originalUrl: https://docs.n8n.io/manage-cloud/ai-assistant
url: https://docs.n8n.io/build/ways-of-building-workflows/use-the-ai-assistant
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

# Ask n8n AI

Ask n8n AI helps you build, debug, and optimize your workflows. From answering questions about n8n to providing help with coding and expressions[^1], Ask n8n AI supports you as you navigate n8n's capabilities.

{% hint style="info" %}
**Feature availability**

Ask n8n AI is available on:

- **n8n Cloud:** All plans

It isn't available on self-hosted.
{% endhint %}

{% hint style="info" %}
Ask n8n AI is n8n's built-in help assistant and is no longer actively developed. To build, edit, and run workflows from a chat, see [Use n8n Assistant](n8n-assistant.md).
{% endhint %}

## Current capabilities <a href="#current-capabilities" id="current-capabilities"></a>

Ask n8n AI offers a range of tools to support you:

* **Debug helper**: Identify and troubleshoot node execution issues in your workflows to keep them running without issues.
* **Answer n8n questions**: Get instant answers to your n8n-related questions, whether they're about specific features or general functionality.
* **Coding support**: Receive guidance on coding, including SQL and JSON, to optimize your nodes and data processing.
* **Expression assistance**: Learn how to create and refine [expressions](../work-with-data/expressions-versus-data-nodes.md) to get the most out of your workflows.
* **Credential setup tips**: Find out how to set up and manage node [credentials](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/credentials) securely and efficiently.

## Tips for getting the most out of the Assistant <a href="#tips-for-getting-the-most-out-of-the-assistant" id="tips-for-getting-the-most-out-of-the-assistant"></a>

1. **Engage in a conversation**: Ask n8n AI can collaborate with you step-by-step. If a suggestion isn't what you need, let it know! The more context you provide, the better the recommendations will be.
2. **Ask specific questions**: For the best results, ask focused questions (for example, "How do I set up credentials for Google Sheets?"). The assistant works best with clear queries.
3. **Iterate on suggestions**: Don't hesitate to build on the assistant's responses. Try different approaches and keep refining based on the assistant's feedback to get closer to your ideal solution.
4. **Things to try out**:
   * Debug any error you're seeing
   * Ask how to setup credentials
   * "Explain what this workflow does."
   * "I need your help to write code: \[Explain your code here]"
   * "How can I build X in n8n?"

## AI usage settings <a href="#ai-usage-settings" id="ai-usage-settings"></a>

{% hint style="info" %}
**Feature availability**

AI usage settings are available from n8n 2.7.0.
{% endhint %}

AI usage settings control what data n8n sends to Ask n8n AI and to [n8n Assistant](n8n-assistant.md). Where you find them depends on your instance:

* If your instance has the **Assistant** settings page, navigate to **Instance settings** > **Assistant** and go to the **Data sent to the model** and **Model training** sections.
* Otherwise, navigate to **Instance settings** > **AI usage**.

These settings are only available to the instance owners and administrators, and apply to all users on the instance.

![The Assistant settings page, with the Send field names and types and Send actual data values switches in the Data sent to the model section, and the Help improve n8n's LLMs switch in the Model training section](../.gitbook/assets/ai_usage_settings.png)

n8n always sends field names and types (the schema) of your data. **Send actual data values** controls whether n8n also sends real values from your workflows and executions (like node parameters). While it's off, Ask n8n AI can't give context-aware help based on your workflows.

Since access to workflow data is essential for the AI Workflow builder and n8n Assistant to function, **keeping this option off also disables the AI Workflow builder** and puts n8n Assistant in a limited mode, where it can't create or edit workflows.

### Disable sending data <a href="#disable-sending-data" id="disable-sending-data"></a>

The **Send actual data values** option is deprecated. Once it's on, you can't turn it off in the settings. To keep it off on a self-hosted instance, set the `N8N_AI_ALLOW_SENDING_PARAMETER_VALUES` environment variable to `false` and restart n8n. The variable is deprecated too and will be removed in n8n 4.

### Help improve n8n's LLMs

The instance owner controls this setting in **Settings** > **Assistant** > **Model training**. It applies to everyone on the instance.

When this is on, n8n uses use cases from your conversations with the n8n Assistant to improve the models behind it:

1. n8n removes identifying details from the conversation, and an AI model writes a one-line use case describing what you wanted to do.
2. n8n groups similar use cases. A use case is only used once at least five different people share it.
3. An AI model writes a made-up scenario covering the use case, and that scenario becomes a practice task for training and testing.

n8n removes names, company names, email addresses, phone numbers, web addresses, IP addresses, card and bank numbers, government IDs, passwords, and API keys before writing the use case. n8n doesn't use your workflows, credentials, files, or data.

n8n also uses metadata, such as which types of nodes a workflow used and whether the Assistant completed the task.

This setting is on by default for Cloud Trial, Starter, and Pro plans. Cloud Enterprise and self-hosted instances are always excluded.

Turning the setting off stops n8n using new conversations. It doesn't remove use cases already collected or change models already trained. The Assistant works the same either way.

## FAQs <a href="#faqs" id="faqs"></a>

### What context does the Assistant have? <a href="#what-context-does-the-assistant-have" id="what-context-does-the-assistant-have"></a>

Ask n8n AI has access to all elements displayed on your n8n screen, excluding actual input and output data values (like customer information). To learn more about what data n8n shares with Ask n8n AI, refer to [AI in n8n](https://app.gitbook.com/s/ukPPOMQ6NId4gpAIkPXa/#ai-in-n8n).

### Who can use the Assistant? <a href="#who-can-use-the-assistant" id="who-can-use-the-assistant"></a>

Ask n8n AI is available on all n8n Cloud plans. It isn't available on self-hosted.

### How does the Assistant work? <a href="#how-does-the-assistant-work" id="how-does-the-assistant-work"></a>

The underlying logic of the assistant is build with the advanced AI capabilities of n8n. It uses a combination of different agents[^2], specialized in different areas of n8n, RAG to gather knowledge from the docs and the community forum, and custom prompts, memory[^3] and context.

[^1]: In n8n, expressions allow you to populate node parameters dynamically by executing JavaScript code. Instead of providing a static value, you can use the n8n expression syntax to define the value using data from previous nodes, other workflows, or your n8n environment.
[^2]: AI agents are artificial intelligence systems capable of responding to requests, making decisions, and performing real-world tasks for users. They use large language models (LLMs) to interpret user input and make decisions about how to best process requests using the information and resources they have available.
[^3]: In an AI context, memory allows AI tools to persist message context across interactions. This allows you to have a continuing conversations with AI agents, for example, without submitting ongoing context with each message. In n8n, AI agent nodes can use memory, but AI chains can't.

## Related resources

* [Ways of building workflows](./)
* [Use n8n Assistant](n8n-assistant.md)
* [Use n8n MCP server](connect-to-n8n-mcp-server.md)
* [Use templates](use-templates.md)
* [Use Chat Hub](chat-hub.md)
