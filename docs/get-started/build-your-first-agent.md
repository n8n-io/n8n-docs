---
contentType: tutorial
nodeTitle: Build your first agent
url: https://docs.n8n.io/get-started/build-your-first-agent
description: Create your first agent in n8n and learn some key concepts.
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
Weather Buddy: Yes, take an umbrella-there's drizzle in Berlin today. It's 1.9°C and feels like 1.8°C, so wear a warm coat too.
```

You'll build it with n8n Assistant, which turns a prompt into a working agent. That takes about five minutes. Then you'll call your agent from a workflow, so it can work alongside the rest of your automations.

This guide follows on from [Build your first workflow](build-your-first-workflow.md), but you don't need to have done it first. If you'd rather build the agent by hand, an optional section at the end walks you through the same agent in the Agent Builder.

<!-- TODO: once the companion video is published, add "You can also follow along with this video:" and its embed, as {% embed url="https://www.youtube.com/embed/<video-id>" %} -->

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

3. Approve any prompts from n8n Assistant with **Always allow** or **Allow once**. As it builds the agent, you'll see its progress to the right of the chat.

    ![n8n Assistant asking for permission while it builds Weather Buddy](.gitbook/assets/build-your-first-agent-assistant-03.png)

4. Select **Test agent** on Weather Buddy. Or ask n8n Assistant to test the agent for you.

    ![The Test agent button on Weather Buddy, next to the n8n Assistant chat](.gitbook/assets/build-your-first-agent-assistant-04-test-agent.png)

    Ask `Do I need my umbrella in Berlin?`. You should get a one- or two-sentence answer about the weather in Berlin today, with advice about your umbrella.

    ![Weather Buddy's reply to the umbrella question](.gitbook/assets/build-your-first-agent-assistant-04.png)

5. Ask `Will I be okay wearing shorts in London today?`. You should get an answer based on today's temperature in London.

    ![Weather Buddy's reply to the shorts question](.gitbook/assets/build-your-first-agent-assistant-05.png)

6. Ask `What about New York?`. This step is optional. Mockingbird doesn't have weather for New York, so Weather Buddy should say it can't answer.

    ![Weather Buddy saying New York isn't supported](.gitbook/assets/build-your-first-agent-assistant-06.png)

7. Select **Publish** in the header, then select **Publish** in the **Publish agent** dialog. Or ask n8n Assistant to publish it for you. Publishing makes Weather Buddy available to published workflows, channels, and schedules.

    ![The Publish agent dialog, with the Publish button](.gitbook/assets/build-your-first-agent-assistant-07.png)

8. Select **Personal** in the left menu, then select the **Agents** tab to see Weather Buddy.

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

4. Select **8am** from the **Trigger at Hour** field. Once you publish the workflow, it runs every day at 8 AM.

5. Select the node's name at the top of the panel and change it to `Every day at 8 AM`. Then close the Node details view.

    ![The Every day at 8 AM node with Trigger at Hour set to 8am](.gitbook/assets/build-your-first-agent-workflow-04.png)

6. Select **+** after the trigger, then select **AI**, then select **Message an Agent**. Or type `message an agent` in the **Search nodes** box and select it from the results.

    ![Message an Agent at the top of the AI Nodes list](.gitbook/assets/build-your-first-agent-workflow-05.png)

7. Select **Weather Buddy** from the **Agent** list.

    ![Weather Buddy selected in the Agent list](.gitbook/assets/build-your-first-agent-workflow-06.png)

    If the list is empty, the workflow and the agent are in different projects. Move the workflow to the project that holds Weather Buddy.

8. Enter `What should I wear in Berlin today?` in the **Message** field.

    ![The question entered in the Message field](.gitbook/assets/build-your-first-agent-workflow-07.png)

9. Select **Execute step**. You should see Weather Buddy's reply in the `text` field of the output panel, such as advice to wear a warm coat.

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

The first question to answer is: "What model does the thinking?" The model is the language model that reads each message, decides which tools to call, and writes the reply. Different providers and models vary in speed, cost, and how well they follow instructions.

1. Open the **Model** field and select a provider and model. On n8n Cloud, n8n fills in a model for you, which uses n8n's Gateway credits. On self-hosted, select one yourself.

    ![The Model field with a provider and model selected](.gitbook/assets/build-your-first-agent-optional-02-01.png)

2. Follow the prompt to add your API key, if you're on self-hosted.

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

1. Select **Add tool** under Capabilities, search for **HTTP Request**, then select **Set up** next to it.

    ![HTTP Request in the tool picker](.gitbook/assets/build-your-first-agent-optional-04-01.png)

2. Enter `getWeather` for the tool's name and `Gets today's weather for a European city` for its description. The agent reads the description to decide when to use the tool.

3. Enter `https://mockingbird.n8n.io/v1/weather` in the **URL** field.

4. Turn on **Send Query Parameters**. Leave **Specify Query Parameters** set to **Using Fields Below**.

5. Enter `city` in the **Name** field under **Query Parameters**.

6. Select **Let the agent decide** next to the **Value** field. The field shows **Defined by agent**, and a **Description** field appears below it.

7. Enter `City name in English, lowercase, for example paris` in the **Description** field. The agent reads the description to decide what to send, so it sends `munich` rather than `München`.

    ![The city query parameter with its value defined by the agent and a description](.gitbook/assets/build-your-first-agent-optional-04-07.png)

    {% hint style="info" %}
    **What does "Defined by agent" do?**

    It hands the value to the agent. When Weather Buddy calls the tool, it reads the city from the question and sends it to Mockingbird as the `city` query parameter. To learn more, see [Let AI specify tool parameters](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/integrate-ai/ai-examples/use-ai-for-parameters).
    {% endhint %}

8. Select **Save**.

### 5. Test, schedule, and publish the agent

Your agent is complete. Test it, give it a schedule so it checks the weather every morning, then publish it so workflows, channels, and schedules can use it.

1. Select **Test agent**. n8n opens a chat with your draft agent, so you don't need to publish before you test.

    ![The test chat open next to the Agent Builder](.gitbook/assets/build-your-first-agent-optional-05-01.png)

2. Enter `Do I need my umbrella in Berlin?`. You should get a one- or two-sentence answer about today's weather in Berlin. To check that the agent used the tool, expand the tool calls above the reply and look for `getWeather`, or check the **Sessions** tab.

    ![Weather Buddy 2 answering the umbrella question in the test chat](.gitbook/assets/build-your-first-agent-optional-05-02.png)

3. Select **Add schedule** under **Triggers**.

    ![Add schedule under Triggers in the Agent Builder](.gitbook/assets/build-your-first-agent-optional-schedule-03.png)

4. Enter `What's the weather like in Berlin?` in the **What to do** field. Set **Schedule** to **Daily** at **8:00 AM** in your time zone, then select **Save**.

    ![The New schedule dialog, set to run daily at 8 AM](.gitbook/assets/build-your-first-agent-optional-schedule-04.png)

5. Select **Publish** in the header. The schedule only runs once the agent is published.

    ![The Publish button in the Agent Builder header](.gitbook/assets/build-your-first-agent-optional-05-03.png)

To message Weather Buddy 2 from a workflow, follow [Use your agent from a workflow](#use-your-agent-from-a-workflow) and select **Weather Buddy 2** from the **Agent** list.

## Next steps

- Chat with Weather Buddy outside the Agent Builder: make it available in the **n8n Chat** channel and publish it, then select **New chat** and switch from n8n Assistant to Weather Buddy. See [Build and manage agents](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-and-manage-agents).
- Take the [Introduction to Agents](https://go.n8n.io/zY4dbN) course at n8n Academy.
- Explore more examples in [workflo/w templates](https://n8n.io/workflows/).

## Related resources

* [n8n Docs](./)
* [Choose how to use n8n](choose-how-to-use-n8n.md)
* [Build your first workflow](build-your-first-workflow.md)
* [Build and manage agents](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-and-manage-agents)
* [Message an Agent node](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/core-nodes/n8n-nodes-base.messageanagent)
* [Use n8n Assistant](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/ways-of-building-workflows/n8n-assistant)
* [Learning paths](learning-paths.md)
* [Key concept glossary](key-concept-glossary.md)
