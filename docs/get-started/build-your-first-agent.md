---
description: Build an n8n agent that answers weather questions, then message it from a workflow.
layout:
  description:
    visible: false
status: preview
tags:
  - tag: preview
    primary: true
---

# Build your first agent

In this quick start, you'll build Weather Buddy, an agent that answers questions about today's weather in European cities with practical advice, like whether to take an umbrella.

{% hint style="info" %}
**Feature availability**

Agents are available on:

- **n8n Cloud:** All plans
- **Self-hosted:** All editions

On self-hosted, agents are available from n8n 2.32.3.
{% endhint %}

{% hint style="info" %}
**Preview status**

Agents are in Preview and may change in future releases. Refer to [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

A workflow follows the same fixed steps every time it runs. An agent reads each request and decides what to do, such as which city to look up and what advice to give. That makes an agent more flexible than a workflow, but less predictable.

![Weather Buddy answering a question about taking an umbrella in Berlin, in the agent chat](.gitbook/assets/build-your-first-agent.png)

When you ask your agent a question, you get a reply like this:

```
You: Do I need my umbrella in Berlin?
Weather Buddy: No umbrella needed today. It's overcast in Berlin with no rain, but it's around -1°C, so wrap up warm.
```

You'll build it with n8n Assistant, which turns a prompt into a working agent. That takes about five minutes. Then you'll call your agent from a workflow, so it can work alongside the rest of your automations.

This guide follows on from [Build your first workflow](build-your-first-workflow.md), but you don't need to have done it first. If you'd rather build the agent by hand, an optional section at the end walks you through the same agent in the Agent Builder.

You can also follow along with this video:

<!-- TODO: add the companion video embed once it's published, as {% embed url="https://www.youtube.com/embed/<video-id>" %} -->

You don't need any coding experience. The weather data comes from Mockingbird, a sample-data service n8n provides for tutorials, so you'll get similar results to this guide.

## Before you start

You need an n8n instance with n8n Assistant set up. Either:

- **n8n Cloud:** [sign up for a free trial](https://go.n8n.io/7fbx9N), or
- **Self-hosted:** follow the [host n8n](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n) guide to install n8n, then [set up n8n Assistant](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/set-up-n8n-assistant) with your own AI provider account

n8n Assistant is available on n8n Cloud Starter and Pro, and on self-hosted Community, Registered Community, and Business. On Enterprise, contact your Customer Success Manager about Preview access.

Your agent also needs an AI model to answer questions, whichever way you build it. On n8n Cloud, you can use n8n's [Gateway credits](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/understand-workflows/use-gateway-credits). On self-hosted, bring an API key from a provider like OpenAI or Anthropic. If you haven't set up an AI credential yet, n8n Assistant asks which one to use while it builds the agent.

## Build the agent with n8n Assistant

{% hint style="info" %}
**Feature availability**

n8n Assistant is available on:

- **n8n Cloud:** Starter, Pro
- **Self-hosted:** Community, Registered Community, Business

On n8n Cloud Enterprise and self-hosted Enterprise, contact your Customer Success Manager about Preview access.
{% endhint %}

{% hint style="info" %}
Your agent's replies may differ from the ones in this guide, and so may the screenshots.
{% endhint %}

n8n Assistant builds agents from prompts. You describe what the agent should do, approve each step, and end up with an agent you can test, edit, and publish.

1. Log in to your n8n instance and select **New chat** in the left menu to talk to n8n Assistant.

    ![New chat selected in the left menu, with the n8n Assistant chat box open](.gitbook/assets/build-your-first-agent-assistant-01.png)

2. Enter this prompt, or dictate it, and select the send arrow:

    ```
    Build an agent called Weather Buddy that answers questions about today's weather in European cities:
    - Get the weather from https://mockingbird.n8n.io/v1/weather/<city>, using the city in the question
    - Answer in one or two sentences with practical advice, like whether to take an umbrella or wear shorts
    - If a city isn't supported, say so
    ```

    ![The Weather Buddy prompt entered in the n8n Assistant chat box](.gitbook/assets/build-your-first-agent-assistant-02.png)

    {% hint style="info" %}
    Mockingbird is a sample API with weather for 40 European cities. Other cities return an error that lists the supported cities.
    {% endhint %}

3. Approve any prompts from n8n Assistant with **Allow once**. As it builds the agent, you'll see its progress to the right of the chat.

    <!-- TODO: verify in app - what n8n Assistant asks to approve for an agent build, the approval button label, and what shows in the right-hand pane -->

    ![n8n Assistant asking for permission while it builds Weather Buddy](.gitbook/assets/build-your-first-agent-assistant-03.png)

4. Select **Test agent** on Weather Buddy and ask `Do I need my umbrella in Berlin?`. Or ask n8n Assistant to test the agent with that question. You should get a one- or two-sentence answer about the weather in Berlin today, with advice about your umbrella.

    <!-- TODO: verify in app - whether n8n Assistant runs a test itself, and where the reader chats with the draft agent (n8n Assistant's pane or Test agent in the Agent Builder) -->

    ![Weather Buddy's reply to the umbrella question](.gitbook/assets/build-your-first-agent-assistant-04.png)

5. Ask `Will I be okay wearing shorts in London today?`. You should get an answer based on today's temperature in London.

    ![Weather Buddy's reply to the shorts question](.gitbook/assets/build-your-first-agent-assistant-05.png)

6. Ask `What about New York?`. This step is optional. Mockingbird doesn't have weather for New York, so Weather Buddy should say it can't answer.

    ![Weather Buddy saying New York isn't supported](.gitbook/assets/build-your-first-agent-assistant-06.png)

7. Select **Publish** if n8n Assistant asks whether to publish the agent. Otherwise, ask n8n Assistant to publish it for you. Publishing makes Weather Buddy available to published workflows, channels, and schedules.

    <!-- TODO: verify in app - the publish prompt and its button label. Build and manage agents says you can't publish an agent from your personal project, so check which project n8n Assistant saves the agent to and whether publishing works there -->

    ![Weather Buddy marked as published](.gitbook/assets/build-your-first-agent-assistant-07.png)

8. Select **Personal** in the left menu, then select the **Agents** tab to see Weather Buddy.

    <!-- TODO: verify in app - which project n8n Assistant saves agents to -->

    ![Weather Buddy listed in the Agents tab, marked as Published](.gitbook/assets/build-your-first-agent-assistant-08.png)

## What your agent does

Open **Weather Buddy** in the Agent Builder and you'll see the three parts n8n Assistant set up:

| Part | What it does |
| --- | --- |
| **Model** | The [language model](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-and-manage-agents#choose-a-model) that reads each question, decides what to do, and writes the reply. |
| **Instructions** | The [instructions](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-and-manage-agents#write-instructions) that tell the agent its job: answer weather questions in one or two sentences with practical advice, and say so when it can't answer. |
| Weather tool | A [tool](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-and-manage-agents#add-tools) that fetches today's weather for a city from Mockingbird. The agent picks the city from the question. |

{% hint style="info" %}
n8n Assistant chooses the model, instructions, and tool names itself, so yours may differ from the ones in this table.
{% endhint %}

### How an agent differs from a workflow

A workflow runs the same steps in the same order every time. The weather workflow in [Build your first workflow](build-your-first-workflow.md) fetches the weather for Berlin at 8 AM every day, because you told it to. It never decides anything.

Weather Buddy has no fixed steps. Each time you send it a message, the model reads your question and decides what to do:

- **Which city to look up**: it finds the city in your question and passes it to the weather tool.
- **Whether to call the tool at all**: a follow-up like "Should I take sunglasses too?" may not need a new lookup.
- **What the weather means for you**: rain points to an umbrella, while a cold, dry day points to a coat. You didn't write a rule for either.
- **What to do when something goes wrong**: when Mockingbird returns an error for New York, the agent tells you it can't answer instead of making up the weather.

Use a workflow when you know the steps in advance. Use an agent when the request changes each time and you need something that can work out the steps. The two work well together: [Use your agent from a workflow](#use-your-agent-from-a-workflow) shows a workflow that asks Weather Buddy for advice. For a side-by-side comparison, watch the video on [Build and manage agents](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-and-manage-agents#video-how-agents-fit-with-workflows-and-ai).

## Use your agent from a workflow

Workflows can send messages to your agents and use their replies in later steps. In this section, you'll build a workflow that asks Weather Buddy, your new agent, what to wear in Berlin. You could use a workflow like this to send yourself that advice every morning.

The **Message an Agent** node only lists agents in the same project as the workflow, so create the workflow in the project that holds Weather Buddy.

1. Select **Personal** in the left menu, then select **Create workflow**. This opens the canvas.

    ![Personal in the left menu and the Create workflow button](.gitbook/assets/build-your-first-agent-workflow-01.png)

2. Select the workflow's name and change it to `What to wear`. Select anywhere on the canvas to save the name.

3. Select **Add first step**, then select **On a schedule**.

4. Select **8am** from the **Trigger at Hour** field and close the Node details view. Once you publish the workflow, it runs every day at 8 AM.

    ![Schedule Trigger with Trigger at Hour set to 8 AM](.gitbook/assets/build-your-first-agent-workflow-04.png)

5. Select **+** after the trigger, type `message an agent` in the **Search nodes** box, and select **Message an Agent**.

    ![Message an Agent in the search results](.gitbook/assets/build-your-first-agent-workflow-05.png)

6. Select **Weather Buddy** from the **Agent** list.

    ![Weather Buddy selected in the Agent list](.gitbook/assets/build-your-first-agent-workflow-06.png)

    If the list is empty, the workflow and the agent are in different projects. Move the workflow to the project that holds Weather Buddy.

7. Enter `What should I wear in Berlin today?` in the **Message** field.

    ![The question entered in the Message field](.gitbook/assets/build-your-first-agent-workflow-07.png)

8. Select **Execute step**. You should see Weather Buddy's reply in the `text` field of the output panel, such as advice to wear a warm coat.

    ![Weather Buddy's reply in the text field of the node output](.gitbook/assets/build-your-first-agent-workflow-08.png)

When you run the workflow yourself, it messages the agent's current draft. Once you publish the workflow, the 8 AM schedule messages the agent's published version, so publish Weather Buddy again after you change it.

## Optional: Build the agent yourself

This section builds Weather Buddy by hand in the Agent Builder, without n8n Assistant.

You'll end up with a second agent that has the same three parts: a model, instructions, and a weather tool. On n8n Cloud, you can use n8n's [Gateway credits](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/understand-workflows/use-gateway-credits) for the model. On self-hosted, you need an API key from a provider like OpenAI or Anthropic.

### 1. Create the agent

You'll use: **Agent Builder**

The Agent Builder is where you set up and test an agent. n8n saves your changes to a draft as you go.

1. Select **Personal** in the left menu, then select the **Agents** tab.

    ![The Agents tab under Personal](.gitbook/assets/build-your-first-agent-optional-01-01.png)

2. Select **Create agent**. n8n opens the Agent Builder with a blank draft, and a chat on the left.

    ![A blank agent in the Agent Builder, with a chat open on the left](.gitbook/assets/build-your-first-agent-optional-01-02.png)

3. Close the chat on the left. It builds agents from prompts, like n8n Assistant, and you won't need it for this section.

4. Select the agent's name at the top, which starts as something like **Untitled 2**, and change it to `Weather Buddy 2`.

### 2. Choose a model

You'll use: **Model**

The first question to answer is: "What does the thinking?" The model is the language model that reads each message, decides which tools to call, and writes the reply. Different providers and models vary in speed, cost, and how well they follow instructions.

1. Open the **Model** field and select a provider and model. On n8n Cloud, n8n fills in a model for you, which uses n8n's Gateway credits.

    ![The Model field with a provider and model selected](.gitbook/assets/build-your-first-agent-optional-02-01.png)

2. Follow the prompt to add your API key, if you're on self-hosted.

    <!-- TODO: verify in app - the credential prompt's wording -->

### 3. Write the instructions

You'll use: **Instructions**

Next, tell the agent what its job is. Instructions are the agent's system prompt: they describe its role, how it should answer, and what to do when it can't.

Paste these instructions into the **Instructions** field:

```
You're Weather Buddy. You answer questions about today's weather in European cities.
- Use the weather tool to get today's weather for the city in the question.
- Answer in one or two sentences with practical advice, like whether to take an umbrella or wear shorts.
- If the weather tool says a city isn't supported, say so.
```

![The Weather Buddy instructions in the Instructions field](.gitbook/assets/build-your-first-agent-optional-03-01.png)

### 4. Add the weather tool

You'll use: **HTTP Request** tool

The agent knows its job, but it can't see the weather yet. A tool is an action the agent can take. Here, the tool fetches the weather from Mockingbird, and the agent fills in the city.

1. Select **Add tool** under Capabilities, then search for and select **HTTP Request**.

    <!-- TODO: verify in app - whether HTTP Request is listed under that name in the tool picker -->

    ![HTTP Request in the tool picker](.gitbook/assets/build-your-first-agent-optional-04-01.png)

2. Enter `getWeather` for the tool's name and `Gets today's weather for a European city` for its description. The agent reads the description to decide when to use the tool.

    <!-- TODO: verify in app - whether the tool has separate name and description fields -->

3. Enter `https://mockingbird.n8n.io/v1/weather` in the **URL** field.

4. Turn on **Send Query Parameters**. Leave **Specify Query Parameters** set to **Using Fields Below**.

5. Enter `city` in the **Name** field under **Query Parameters**.

6. Select **Let the agent decide** next to the **Value** field. The field shows **Defined by agent**, and a **Description** field appears below it.

    <!-- TODO: verify in app - the button's tooltip label -->

7. Enter `City name in English, lowercase, for example paris` in the **Description** field. The agent reads the description to decide what to send, so it sends `munich` rather than `München`.

    ![The city query parameter with its value defined by the agent and a description](.gitbook/assets/build-your-first-agent-optional-04-07.png)

    {% hint style="info" %}
    **What does "Let the agent decide" do?**

    It hands the value to the agent. When Weather Buddy calls the tool, it reads the city from the question and sends it to Mockingbird as the `city` query parameter. To learn more, see [Let AI specify tool parameters](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/integrate-ai/ai-examples/use-ai-for-parameters).
    {% endhint %}

8. Select **Save**.

### 5. Test and publish the agent

Your agent is complete. Test it, then publish it so workflows and channels can use it.

1. Select **Test agent**. n8n opens a chat with your draft agent, so you don't need to publish before you test.

    ![The test chat open next to the Agent Builder](.gitbook/assets/build-your-first-agent-optional-05-01.png)

2. Enter `Do I need my umbrella in Berlin?`. You should get a one- or two-sentence answer about today's weather in Berlin. To check that the agent used the tool, look for the `getWeather` call in the chat or in the **Sessions** tab.

    <!-- TODO: verify in app - how a tool call shows in the test chat -->

    ![Weather Buddy 2 answering the umbrella question in the test chat](.gitbook/assets/build-your-first-agent-optional-05-02.png)

3. Select **Publish** in the header.

    <!-- TODO: verify in app - Build and manage agents says you can't publish an agent from your personal project. Check whether this step works under Personal -->

    ![The Publish button in the Agent Builder header](.gitbook/assets/build-your-first-agent-optional-05-03.png)

To message Weather Buddy 2 from a workflow, follow [Use your agent from a workflow](#use-your-agent-from-a-workflow) and select **Weather Buddy 2** from the **Agent** list.

## Next steps

- Chat with Weather Buddy outside the Agent Builder: make it available in the **n8n Chat** channel and publish it, then select **New chat** and switch from n8n Assistant to Weather Buddy. See [Build and manage agents](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-and-manage-agents).

    <!-- TODO: verify in app - the n8n Chat channel's labels and how to switch New chat to an agent -->
- Take the [Introduction to Agents](https://go.n8n.io/zY4dbN) course at n8n Academy.
- Explore more examples in [workflow templates](https://n8n.io/workflows/).

## Related resources

* [n8n Docs](./)
* [Choose how to use n8n](choose-how-to-use-n8n.md)
* [Build your first workflow](build-your-first-workflow.md)
* [Build and manage agents](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-and-manage-agents)
* [Message an Agent node](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/core-nodes/n8n-nodes-base.messageanagent)
* [Use n8n Assistant](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/ways-of-building-workflows/n8n-assistant)
* [Learning paths](learning-paths.md)
* [Key concept glossary](key-concept-glossary.md)
* [Enterprise Hub](enterprise-hub.md)
