---
contentType: reference
nodeTitle: Deprecated nodes
originalFilePath: integrations/builtin/deprecated-and-versioned-nodes.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/deprecated-and-versioned-nodes'
url: 'https://docs.n8n.io/integrations/builtin/deprecated-nodes'
layout:
  description:
    visible: false
---

# Deprecated and versioned nodes <a href="#deprecated-and-versioned-nodes" id="deprecated-and-versioned-nodes"></a>

n8n improves its node library over time. This page lists removed nodes (fully removed), deprecated nodes (retired but still functional), and versioned nodes (active with multiple versions available). For what Deprecated and Removed mean for any n8n feature, not just nodes, see [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#feature-maturity-preview-ga-deprecated-and-removed).

## Deprecated nodes <a href="#deprecated-nodes" id="deprecated-nodes"></a>

n8n won't release further updates or bug fixes for deprecated nodes. Existing workflows that use them continue to run, but you should migrate to a supported alternative.

{% hint style="info" %}
**Migrate deprecated nodes**

Replace deprecated nodes in your workflows before n8n removes them in a future release.
{% endhint %}

| Node | Final node version |
|------|:-----------------:|
| Line | 1 |
| Line Tool | 1 |
| MCP Registry Client (internal) | 1.1 |
| Simulate | 1 |
| Simulate Trigger | 1 |
| Spreadsheet File | 2 |
| Tool Executor | 1 |

## Removed nodes <a href="#removed-nodes" id="removed-nodes"></a>

When n8n removes a node, it is usually in a major release. Before that, n8n deprecates the node, either because a newer node replaces it or because the external service it connects to shut down. From the version in the table, any workflow that still contains the node fails to run. A published workflow that contains the node doesn't run after you upgrade. Earlier versions of n8n still run the node, unless its external service shut down.

{% hint style="warning" %}
**Replace removed nodes before you upgrade**

Before you upgrade to a version that removes a node, add a new replacement node to your workflows and remove the old one. You can't edit an existing deprecated node in the editor. For the steps for each node, see [n8n 3.0 breaking changes](https://app.gitbook.com/s/hhM8Cox90Piiv0u0EgHM/v30-breaking-changes#removed-nodes) and [n8n 2.0 breaking changes](https://app.gitbook.com/s/hhM8Cox90Piiv0u0EgHM/v20-breaking-changes).
{% endhint %}

| Node | n8n version | Final node version |
|------|:-----------:|:-----------------:|
| Embeddings Google PaLM | 1.61.0 | 1 |
| Google PaLM Chat Model | 1.61.0 | 1 |
| Google PaLM Language Model | 1.61.0 | 1 |
| Automizy | 2.0 | 1 |
| crowd.dev | 2.0 | 1 |
| Kitemaker | 2.0 | 1 |
| Spontit | 2.0 | 1 |
| Binary Input Loader | 3.0 | 1 |
| Chat Messages Retriever | 3.0 | 1 |
| Convert to/from binary data | 3.0 | 1.1 |
| Cron | 3.0 | 1 |
| Function | 3.0 | 1 |
| Function Item | 3.0 | 1 |
| GitHub Document Loader | 3.0 | 1.1 |
| HTML Extract | 3.0 | 1 |
| HTTP Request Tool | 3.0 | 1.1 |
| iCalendar | 3.0 | 1 |
| In Memory Vector Store Insert | 3.0 | 1 |
| In Memory Vector Store Load | 3.0 | 1 |
| Interval | 3.0 | 1 |
| Item Lists | 3.0 | 3.1 |
| JSON Input Loader | 3.0 | 1 |
| LangChain Code | 3.0 | 1 |
| Manual Chat Trigger | 3.0 | 1.1 |
| Motorhead | 3.0 | 1.4 |
| OpenAI Assistant | 3.0 | 1.1 |
| OpenAI Model | 3.0 | 1 |
| Orbit | 3.0 | 1 |
| Pinecone: Insert | 3.0 | 1 |
| Pinecone: Load | 3.0 | 1 |
| Read Binary File | 3.0 | 1 |
| Read Binary Files | 3.0 | 1 |
| Read PDF | 3.0 | 1 |
| SerpApi (Google Search) | 3.0 | 1 |
| Supabase: Insert | 3.0 | 1 |
| Supabase: Load | 3.0 | 1 |
| Workflow Trigger | 3.0 | 1 |
| Write Binary File | 3.0 | 1 |
| Zep | 3.0 | 1.4 |
| Zep Vector Store | 3.0 | 1.4 |
| Zep Vector Store: Insert | 3.0 | 1 |
| Zep Vector Store: Load | 3.0 | 1 |

## Versioned nodes <a href="#versioned-nodes" id="versioned-nodes"></a>

When n8n makes significant improvements to a node, n8n releases a new default version and keeps older versions available. Existing workflows using an older version continue to work unchanged.

Always use the current version in new workflows to get the latest features and bug fixes.

| Node | Current node version | Previous node versions |
|------|:--------------------:|:-----------------------|
| AI Agent | 3.1 | 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2, 2.1, 2.2, 2.3, 3 |
| AI Agent Tool | 3 | 2.2 |
| Airtable | 2.2 | 1, 2, 2.1 |
| Airtop | 1.1 | 1 |
| Anthropic Chat Model | 1.6 | 1, 1.1, 1.2, 1.3, 1.4, 1.5 |
| Autopilot | 1.1 | 1 |
| AWS Bedrock Chat Model | 1.2 | 1, 1.1 |
| AWS Lambda | 1.1 | 1 |
| AWS S3 | 2 | 1 |
| Azure AI Search Vector Store | 1.4 | 1, 1.1, 1.2, 1.3 |
| Baserow | 1.1 | 1 |
| Basic LLM Chain | 1.9 | 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8 |
| Bitbucket Trigger | 1.1 | 1 |
| Brandfetch | 2 | 1 |
| Cal.com Trigger | 3 | 1, 2 |
| Calendly Trigger | 2 | 1 |
| Call n8n Workflow Tool | 2.2 | 1, 1.1, 1.2, 1.3, 2, 2.1 |
| Chat | 1.3 | 1, 1.1, 1.2 |
| Chat Memory Manager | 1.1 | 1 |
| Chat Trigger | 1.5 | 1, 1.1, 1.2, 1.3, 1.4 |
| CircleCI | 1.1 | 1 |
| ClickUp | 1.1 | 1 |
| Coda | 1.2 | 1, 1.1 |
| Code | 2 | 1 |
| Code Tool | 1.3 | 1, 1.1, 1.2 |
| Compare Datasets | 2.3 | 1, 2, 2.1, 2.2 |
| Compression | 1.2 | 1, 1.1 |
| Convert to File | 1.2 | 1, 1.1 |
| CrateDB | 1.2 | 1, 1.1 |
| Crypto | 2 | 1 |
| Customer.io | 1.1 | 1 |
| Data table | 1.1 | 1 |
| Databricks | 1.1 | 1 |
| Date & Time | 2 | 1 |
| DeepSeek Chat Model | 1.1 | 1 |
| Default Data Loader | 1.1 | 1 |
| Discord | 2.1 | 1, 2 |
| Discourse | 1.1 | 1 |
| Edit Fields (Set) | 3.5 | 1, 2, 3, 3.1, 3.2, 3.3, 3.4 |
| Edit Image | 2 | 1, 1.1 |
| Email Trigger (IMAP) | 2.2 | 1, 2, 2.1 |
| Embeddings OpenAI | 1.2 | 1, 1.1 |
| ERPNext | 1.1 | 1 |
| Evaluation | 4.8 | 4.6, 4.7 |
| Evaluation Trigger | 4.7 | 4.6 |
| Execute Sub-workflow | 1.4 | 1, 1.1, 1.2, 1.3 |
| Execute Workflow Trigger | 1.3 | 1, 1.1, 1.2 |
| Execution Data | 1.1 | 1 |
| Extract from File | 1.2 | 1, 1.1 |
| Facebook Graph API | 1.1 | 1 |
| FileMaker | 1.1 | 1 |
| Filter | 2.4 | 1, 2, 2.1, 2.2, 2.3 |
| FTP | 1.1 | 1 |
| Ghost | 1.1 | 1 |
| Git | 1.1 | 1 |
| GitHub | 1.1 | 1 |
| GitLab | 1.1 | 1 |
| GitLab Trigger | 1.1 | 1 |
| Gmail | 2.3 | 1, 2, 2.1, 2.2 |
| Gmail Trigger | 1.4 | 1, 1.1, 1.2, 1.3 |
| Google Analytics | 2 | 1 |
| Google BigQuery | 2.2 | 1, 2, 2.1 |
| Google Books | 2.1 | 1, 2 |
| Google Calendar | 1.4 | 1, 1.1, 1.2, 1.3 |
| Google Calendar Trigger | 1.1 | 1 |
| Google Chat | 1.1 | 1 |
| Google Cloud Firestore | 1.2 | 1, 1.1 |
| Google Cloud Storage | 1.1 | 1 |
| Google Docs | 2 | 1 |
| Google Drive | 3 | 1, 2 |
| Google Gemini | 1.2 | 1, 1.1 |
| Google Gemini Chat Model | 1.2 | 1, 1.1 |
| Google Sheets | 4.7 | 1, 2, 3, 4, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6 |
| Google Slides | 2 | 1 |
| Google Translate | 2 | 1 |
| GraphQL | 1.1 | 1 |
| Guardrails | 2 | 1 |
| HighLevel | 2 | 1 |
| HTML | 1.3 | 1, 1.1, 1.2 |
| HTTP Request | 4.5 | 1, 2, 3, 4, 4.1, 4.2, 4.3, 4.4 |
| HubSpot | 2.3 | 1, 2, 2.1, 2.2 |
| If | 2.4 | 1, 2, 2.1, 2.2, 2.3 |
| Information Extractor | 1.2 | 1, 1.1 |
| Invoice Ninja | 2 | 1 |
| Invoice Ninja Trigger | 2 | 1 |
| Iterable | 1.1 | 1 |
| Jenkins | 1.1 | 1 |
| Jira Trigger | 1.1 | 1 |
| Kafka | 2 | 1 |
| Kafka Trigger | 2 | 1, 1.1, 1.2, 1.3 |
| Lemlist | 2.1 | 1, 2 |
| Linear | 1.1 | 1 |
| Loop Over Items (Split in Batches) | 3 | 1, 2 |
| Magento 2 | 1.1 | 1 |
| Mailchimp | 1.1 | 1 |
| MailerLite | 2.1 | 1, 2 |
| MailerLite Trigger | 2 | 1 |
| Matrix | 1.1 | 1 |
| MCP Client | 1.1 | 1 |
| MCP Client Tool | 1.4 | 1, 1.1, 1.2, 1.3 |
| MCP Server Trigger | 2.1 | 1, 1.1, 2 |
| Merge | 3.3 | 1, 2, 2.1, 3, 3.1, 3.2 |
| Message an Agent | 3.1 | 1, 2, 3 |
| Microsoft Agent 365 Trigger | 1.1 | 1 |
| Microsoft Dataverse | 1.1 | 1 |
| Microsoft Excel (OneDrive) | 2.3 | 1, 2, 2.1, 2.2 |
| Microsoft Foundry Chat Model | 1.1 | 1 |
| Microsoft OneDrive | 1.1 | 1 |
| Microsoft Outlook | 2.1 | 1, 2 |
| Microsoft SharePoint | 2 | 1 |
| Microsoft SQL | 1.3 | 1, 1.1, 1.2 |
| Microsoft Teams | 2.1 | 1, 1.1, 2 |
| Milvus Vector Store | 1.4 | 1, 1.1, 1.2, 1.3 |
| Mindee | 4 | 1, 2, 3 |
| MiniMax | 1.2 | 1, 1.1 |
| MiniMax Chat Model | 1.2 | 1, 1.1 |
| Monday.com | 2 | 1 |
| MongoDB | 1.5 | 1, 1.1, 1.2, 1.3, 1.4 |
| MongoDB Atlas Vector Store | 1.4 | 1, 1.1, 1.2, 1.3 |
| MongoDB Chat Memory | 1.1 | 1 |
| Moonshot Kimi Chat Model | 1.1 | 1 |
| MySQL | 2.7 | 1, 2, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6 |
| n8n Form | 2.6 | 1, 2.3, 2.4, 2.5 |
| n8n Form Trigger | 2.8 | 1, 2, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7 |
| Nextcloud | 1.2 | 1, 1.1 |
| NocoDB | 4 | 1, 2, 3 |
| Notion | 3 | 1, 2, 2.1, 2.2 |
| Notion Trigger | 1.1 | 1 |
| Odoo | 2 | 1 |
| Onfleet | 1.1 | 1 |
| OpenAI | 2.3 | 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 2, 2.1, 2.2 |
| OpenAI Chat Model | 1.3 | 1, 1.1, 1.2 |
| OpenWeatherMap | 1.1 | 1 |
| Perplexity | 3 | 1, 2 |
| Pinecone Vector Store | 1.4 | 1, 1.1, 1.2, 1.3 |
| Pipedrive | 2 | 1 |
| Pipedrive Trigger | 1.1 | 1 |
| Postgres | 2.9 | 1, 2, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8 |
| Postgres Chat Memory | 1.4 | 1, 1.1, 1.2, 1.3 |
| Postgres PGVector Store | 1.4 | 1, 1.1, 1.2, 1.3 |
| Qdrant Vector Store | 1.4 | 1, 1.1, 1.2, 1.3 |
| QuestDB | 1.2 | 1, 1.1 |
| Question and Answer Chain | 1.7 | 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6 |
| Qwen Cloud | 1.1 | 1 |
| Qwen Cloud Chat Model | 1.1 | 1 |
| RabbitMQ | 1.2 | 1, 1.1 |
| Read/Write Files from Disk | 1.1 | 1 |
| Redis Chat Memory | 1.6 | 1, 1.1, 1.2, 1.3, 1.4, 1.5 |
| Redis Vector Store | 1.4 | 1, 1.1, 1.2, 1.3 |
| Remove Duplicates | 2 | 1, 1.1 |
| Respond to Webhook | 1.5 | 1, 1.1, 1.2, 1.3, 1.4 |
| RSS Read | 1.2 | 1, 1.1 |
| Rundeck | 1.1 | 1 |
| Salesforce | 1.2 | 1, 1.1 |
| Salesforce Trigger | 1.1 | 1 |
| Schedule Trigger | 1.4 | 1, 1.1, 1.2, 1.3 |
| SeaTable | 2.1 | 1, 2 |
| SeaTable Trigger | 2 | 1 |
| Send Email | 2.2 | 1, 2, 2.1 |
| Sentiment Analysis | 1.1 | 1 |
| Sentry.io | 1.1 | 1 |
| Simple Memory | 1.4 | 1, 1.1, 1.2, 1.3 |
| Simple Vector Store | 1.4 | 1, 1.1, 1.2, 1.3 |
| Slack | 2.7 | 1, 2, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6 |
| Snowflake | 1.2 | 1, 1.1 |
| Split Out | 1.1 | 1 |
| Splunk | 2.1 | 1, 2 |
| Storyblok | 1.1 | 1 |
| Strava | 1.1 | 1 |
| Structured Output Parser | 1.3 | 1, 1.1, 1.2 |
| Summarization Chain | 2.1 | 1, 2 |
| Summarize | 1.1 | 1 |
| Supabase Vector Store | 1.4 | 1, 1.1, 1.2, 1.3 |
| Switch | 3.5 | 1, 2, 3, 3.1, 3.2, 3.3, 3.4 |
| Tapfiliate | 1.1 | 1 |
| Telegram | 1.3 | 1, 1.1, 1.2 |
| Telegram Trigger | 1.5 | 1, 1.1, 1.2, 1.3, 1.4 |
| Text Classifier | 1.1 | 1 |
| TheHive Trigger | 2 | 1 |
| Think Tool | 1.1 | 1 |
| TimescaleDB | 1.3 | 1, 1.1, 1.2 |
| Todoist | 2.2 | 1, 2, 2.1 |
| TravisCI | 1.1 | 1 |
| Typeform Trigger | 1.1 | 1 |
| Unleashed Software | 1.1 | 1 |
| Vector Store Question Answer Tool | 1.1 | 1 |
| Wait | 1.3 | 1, 1.1, 1.2 |
| Weaviate Vector Store | 1.4 | 1, 1.1, 1.2, 1.3 |
| Webflow | 2 | 1 |
| Webflow Trigger | 2 | 1 |
| Webhook | 2.3 | 1, 1.1, 2, 2.1, 2.2 |
| WhatsApp Business Cloud | 1.2 | 1, 1.1 |
| Workflow Retriever | 1.1 | 1 |
| X (Formerly Twitter) | 2 | 1 |
| Xata | 1.5 | 1, 1.1, 1.2, 1.3, 1.4 |
| Xero | 1.1 | 1 |
| Zendesk | 1.1 | 1 |
| Zendesk Trigger | 1.1 | 1 |

