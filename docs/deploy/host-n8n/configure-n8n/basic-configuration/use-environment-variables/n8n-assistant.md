---
description: Environment variables to configure n8n Assistant on a self-hosted n8n instance.
layout:
  description:
    visible: false
---

# n8n Assistant environment variables

These environment variables configure n8n Assistant on a self-hosted instance: the model, the sandbox, web search, approvals, and MCP access. For step-by-step setup, see [Set up n8n Assistant](../../set-up-n8n-assistant.md).

{% hint style="info" %}
**Environment variables and instance settings**

Instance owners and admins can also set the model, sandbox, and web search connections in **Instance settings > Assistant**. The sandbox connection is also under **Shared sandbox** in **Instance settings > Agents**, and both pages change the same connection. When you set one of these connections with environment variables, the environment variables take priority, and admins can't change that connection in the settings.

n8n treats a connection as set by the environment when one of these variables has a value:

* **Model:** `N8N_INSTANCE_AI_MODEL_API_KEY`, `N8N_INSTANCE_AI_MODEL_URL`, or the standard API key variable of the model's provider. For a Google Vertex AI model, it's the project ID, plus the service account key for a `google-vertex/` model. For an Amazon Bedrock or Microsoft Foundry model, it's a complete set of that provider's variables.
* **Sandbox:** `N8N_SANDBOX_SERVICE_URL`, or `DAYTONA_API_KEY` with the `daytona` provider.
* **Web search:** `INSTANCE_AI_BRAVE_SEARCH_API_KEY` or `N8N_INSTANCE_AI_SEARXNG_URL`.

The on/off variables work the same way. When you set `N8N_INSTANCE_AI_ENABLED`, `N8N_INSTANCE_AI_SANDBOX_ENABLED`, or `N8N_INSTANCE_AI_MCP_ACCESS_ENABLED`, the variable overrides the saved choice, and admins can't change it in the settings. `N8N_INSTANCE_AI_PERMISSIONS` does the same for each action that it lists.
{% endhint %}

Restart n8n after you change any of these variables.

## Turn n8n Assistant on or off

| Variable | Type | Default | Description |
| :------- | :--- | :------ | :---------- |
| `N8N_INSTANCE_AI_ENABLED` | Boolean | - | Whether n8n Assistant is on. When set, it overrides the choice in **Instance settings > Assistant**, and admins can't change it there. When unset, the choice in the settings applies. If no one has made a choice, n8n Assistant is off on the Enterprise plan and on for all other plans. An Enterprise instance that already has n8n Assistant conversations stays on. |

For the steps in the settings, see [Enable n8n Assistant](../../set-up-n8n-assistant.md#enable-n8n-assistant). To unload the n8n Assistant module instead, see [Disable n8n Assistant](../../set-up-n8n-assistant.md#disable-n8n-assistant).

## Model

These variables choose the models that n8n Assistant uses. For the supported providers and examples, see [Choose a model provider](../../set-up-n8n-assistant.md#choose-a-model-provider).

| Variable | Type | Default | Description |
| :------- | :--- | :------ | :---------- |
| `N8N_INSTANCE_AI_MODEL` | String | `anthropic/claude-opus-5-5` | Main model in `provider/model` format, for example `openai/gpt-5.5`. With `N8N_INSTANCE_AI_MODEL_URL`, you can use a model name with no provider instead. |
| `N8N_INSTANCE_AI_MODEL_API_KEY` | String | - | API key for the model provider, the custom endpoint, or the Microsoft Foundry endpoint. When unset, n8n uses the provider's standard variable: `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, or `OPENROUTER_API_KEY`. |
| `N8N_INSTANCE_AI_UTILITY_MODEL` | String | - | Smaller model for background tasks, such as conversation memory, conversation titles, and test data for workflow verification. Use the same `provider/model` format as `N8N_INSTANCE_AI_MODEL`, for example `anthropic/claude-haiku-5-5`. It uses the same provider and API key as the main model, so set a model that provider offers. When unset, n8n uses `claude-haiku-5-5` for Anthropic and `gpt-6-luna` for OpenAI. With other providers, or with a custom endpoint, it uses the main model. |
| `N8N_INSTANCE_AI_APPROVAL_JUDGE_MODEL` | String | - | Model that checks actions in the **Approve for me** approval mode, in the same `provider/model` format as `N8N_INSTANCE_AI_MODEL`. It uses the same provider and API key as the main model, so set a fast model that provider offers. When unset, or when n8n can't use this model, n8n uses the same model as for background tasks. |
| `N8N_INSTANCE_AI_REASONING_EFFORT` | Enum string: `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max` | - | How much reasoning n8n Assistant asks the model for. Claude models on Anthropic, Google Vertex AI, and Amazon Bedrock, and OpenRouter models, accept `low`, `medium`, `high`, `xhigh`, and `max`. Gemini models, and a model name with no provider on a custom endpoint, accept every value. When unset, Claude models on Anthropic, Google Vertex AI, and Amazon Bedrock use `medium`, and OpenRouter and Gemini models get no reasoning effort. On Microsoft Foundry, a deployment with a name that starts with `claude-` accepts `low` to `max` and uses `medium` when unset. n8n ignores this variable for a Claude deployment with the `anthropic/` prefix. Any other Foundry deployment accepts every value. n8n ignores this variable for `openai/` models, and it ignores a value that the model doesn't accept. |
| `N8N_INSTANCE_AI_MAX_OUTPUT_TOKENS` | Number | `0` | Maximum number of output tokens, thinking tokens included, for each request to the main model. Set to `0` to let n8n choose the limit. When the value is above the model's limit, n8n lowers it for a Claude model that it recognizes by name. Other endpoints can reject the request. Available from n8n 3.6.0. |

## Custom endpoints and model gateways

Use these variables when n8n Assistant reaches its model through a local server or a gateway, and not through the provider's own API. See [Use a local or custom OpenAI-compatible endpoint](../../set-up-n8n-assistant.md#use-a-local-or-custom-openai-compatible-endpoint).

| Variable | Type | Default | Description |
| :------- | :--- | :------ | :---------- |
| `N8N_INSTANCE_AI_MODEL_URL` | String | - | Base URL of an OpenAI-compatible endpoint, for example `http://localhost:1234/v1`. When set, n8n sends model requests to this URL. For an `azure-openai/` model, set it to the Microsoft Foundry endpoint, for example `https://my-resource.services.ai.azure.com/openai/v1`. |
| `N8N_INSTANCE_AI_MODEL_HEADERS` | String | - | Extra HTTP headers that n8n sends with every model request, as a JSON object of header names and values, for example `{"x-team":"platform","x-env":"prod"}`. Use it when a gateway needs headers to accept or route a request. n8n doesn't send these headers for Google Vertex AI, Amazon Bedrock, Microsoft Foundry, or OpenRouter models, or for a model connection saved in **Instance settings > Assistant**. n8n ignores a value that isn't a JSON object and an entry that isn't a valid HTTP header. Available from n8n 3.6.0. |
| `N8N_INSTANCE_AI_MODEL_API_FORMAT` | Enum string: `auto`, `responses`, `chat` | `auto` | API format for an `openai/` model on a custom endpoint. `auto` tries the Responses API first and then Chat Completions. `responses` uses the Responses API only. `chat` uses Chat Completions. For a model connection saved in **Instance settings > Assistant**, `auto` uses the API format saved with it, and `responses` or `chat` replace that format. A model name with no provider always uses Chat Completions. For an `azure-openai/` model on Microsoft Foundry, `auto` uses the Responses API when the deployment name starts like an OpenAI model name, such as `gpt-` or `o4`, and Chat Completions for any other name. Claude deployments ignore this variable. Available from n8n 3.6.0. |
| `N8N_INSTANCE_AI_MODEL_REQUEST_LABELS` | Boolean | `false` | Whether n8n adds request labels to model calls, so you can attribute usage on a gateway. When `true`, each request carries the headers `x-n8n-feature`, `x-n8n-version`, `x-n8n-run-id`, `x-n8n-thread-id`, and `x-n8n-function-id`. The last one names the part of n8n Assistant that made the call. |
| `N8N_AI_MODEL_STREAM_IDLE_TIMEOUT_MS` | Number | - | Maximum time, in milliseconds, that a model response can stay silent after it started, before the run fails with a stall error. Raise it when a proxy or gateway buffers responses. Set to `0` to turn stall detection off. When unset, n8n uses 90 seconds. |
| `N8N_AI_MODEL_STREAM_FIRST_OUTPUT_TIMEOUT_MS` | Number | - | Maximum time, in milliseconds, that n8n waits for the first output of a model response. Raise it for slow models that spend minutes on a prompt before they answer. n8n uses the idle timeout when that's longer, and it ignores `0` and negative values. When unset, n8n uses three minutes. |

The two stream timeout variables aren't specific to n8n Assistant. They also apply to agents.

## Google Vertex AI

Use these variables with a `google-vertex/` or `google-vertex-anthropic/` model. See [Use Google Vertex AI](../../set-up-n8n-assistant.md#use-google-vertex-ai).

| Variable | Type | Default | Description |
| :------- | :--- | :------ | :---------- |
| `N8N_INSTANCE_AI_VERTEX_PROJECT_ID` | String | - | Google Cloud project ID. When unset, n8n uses `GOOGLE_VERTEX_PROJECT`, then the `project_id` in `N8N_INSTANCE_AI_VERTEX_SERVICE_ACCOUNT_JSON`. |
| `N8N_INSTANCE_AI_VERTEX_LOCATION` | String | - | Google Cloud location, for example `global` or `us-east5`. When unset, n8n uses `GOOGLE_VERTEX_LOCATION`, then `global`. |
| `N8N_INSTANCE_AI_VERTEX_SERVICE_ACCOUNT_JSON` | String | - | Service account key, as a JSON object. Required for `google-vertex/` models. Optional for `google-vertex-anthropic/` models when the host has Application Default Credentials. |

## Amazon Bedrock

{% hint style="info" %}
**Feature availability**

Amazon Bedrock as a model provider for n8n Assistant is available from n8n 3.7.0.
{% endhint %}

Use these variables with an `aws-bedrock/` model. See [Use Amazon Bedrock](../../set-up-n8n-assistant.md#use-amazon-bedrock).

n8n connects to Amazon Bedrock from the environment when you set `N8N_INSTANCE_AI_BEDROCK_REGION` and the other variables are complete. When they're incomplete, n8n logs a warning and uses the model connection in **Instance settings > Assistant**.

| Variable | Type | Default | Description |
| :------- | :--- | :------ | :---------- |
| `N8N_INSTANCE_AI_BEDROCK_REGION` | String | - | AWS region of Amazon Bedrock, for example `us-east-1`. Required. |
| `N8N_INSTANCE_AI_BEDROCK_ACCESS_KEY_ID` | String | - | AWS access key ID. Set it together with `N8N_INSTANCE_AI_BEDROCK_SECRET_ACCESS_KEY`. When both are unset, n8n uses the AWS identity of the host, which needs `N8N_AWS_SYSTEM_CREDENTIALS_ACCESS_ENABLED` set to `true`. |
| `N8N_INSTANCE_AI_BEDROCK_SECRET_ACCESS_KEY` | String | - | AWS secret access key that goes with `N8N_INSTANCE_AI_BEDROCK_ACCESS_KEY_ID`. |
| `N8N_INSTANCE_AI_BEDROCK_SESSION_TOKEN` | String | - | AWS session token, for temporary access keys. |
| `N8N_INSTANCE_AI_BEDROCK_ROLE_ARN` | String | - | ARN of an IAM role that n8n assumes to call Amazon Bedrock, for example `arn:aws:iam::123456789012:role/n8n-bedrock`. n8n assumes the role with the access keys, or with the AWS identity of the host when the keys are unset. A role also needs `N8N_INSTANCE_AI_BEDROCK_EXTERNAL_ID`. |
| `N8N_INSTANCE_AI_BEDROCK_EXTERNAL_ID` | String | - | External ID that n8n sends when it assumes the role in `N8N_INSTANCE_AI_BEDROCK_ROLE_ARN`. Required with a role. |
| `N8N_INSTANCE_AI_BEDROCK_ROLE_SESSION_NAME` | String | `n8n-session` | Session name that n8n uses when it assumes the role. |
| `N8N_INSTANCE_AI_BEDROCK_ENDPOINT` | String | - | Bedrock runtime endpoint that n8n uses instead of the default one, for example a VPC endpoint (PrivateLink). n8n replaces `{region}` with the region. The URL must use `http` or `https` and can't contain a user name or password. |

## Microsoft Foundry

{% hint style="info" %}
**Feature availability**

Microsoft Foundry as a model provider for n8n Assistant is available from n8n 3.7.0.
{% endhint %}

Use these variables with an `azure-openai/` model. See [Use Microsoft Foundry](../../set-up-n8n-assistant.md#use-microsoft-foundry).

To sign in with an API key, set `N8N_INSTANCE_AI_MODEL_URL` and `N8N_INSTANCE_AI_MODEL_API_KEY`. To sign in with a Microsoft Entra ID app registration, set `N8N_INSTANCE_AI_MODEL_URL` and the three variables below, and leave the API key unset. When you set only some of the three variables, or when you also set the API key, n8n logs a warning and uses the model connection in **Instance settings > Assistant**. A complete API key or app registration sign-in takes priority over a model connection saved there.

| Variable | Type | Default | Description |
| :------- | :--- | :------ | :---------- |
| `N8N_INSTANCE_AI_FOUNDRY_TENANT_ID` | String | - | Directory (tenant) ID of the Microsoft Entra ID app registration that signs in to Microsoft Foundry. |
| `N8N_INSTANCE_AI_FOUNDRY_CLIENT_ID` | String | - | Application (client) ID of the app registration. |
| `N8N_INSTANCE_AI_FOUNDRY_CLIENT_SECRET` | String | - | Client secret of the app registration. |

## Sandbox

n8n Assistant needs a sandbox to run code and build workflows. For the sandbox options, see [Pick your setup](../../set-up-n8n-assistant.md#pick-your-setup).

| Variable | Type | Default | Description |
| :------- | :--- | :------ | :---------- |
| `N8N_INSTANCE_AI_SANDBOX_ENABLED` | Boolean | `false` | Whether n8n Assistant can run commands and code in a sandbox. When set, it overrides the choice in **Instance settings > Assistant**, and admins can't change it there. When unset, the choice in the settings applies, and without one, the sandbox is off. |
| `N8N_INSTANCE_AI_SANDBOX_PROVIDER` | Enum string: `n8n-sandbox`, `daytona` | `n8n-sandbox` | Sandbox provider. `n8n-sandbox` uses the n8n sandbox service, and `daytona` uses Daytona. When the environment sets no sandbox connection, a provider saved in **Instance settings > Assistant** applies instead. |
| `N8N_SANDBOX_SERVICE_URL` | String | - | URL of the n8n sandbox service API, reachable from n8n. Required with the `n8n-sandbox` provider. |
| `N8N_SANDBOX_SERVICE_API_KEY` | String | - | API key for the n8n sandbox service. It must match a value in `SANDBOX_API_KEYS` on the sandbox API. |
| `DAYTONA_API_URL` | String | - | Daytona API URL, for example `https://app.daytona.io/api`. When unset, n8n uses the URL of Daytona's hosted service. |
| `DAYTONA_API_KEY` | String | - | Daytona API key. Required with the `daytona` provider. |
| `N8N_INSTANCE_AI_SANDBOX_IMAGE` | String | `daytonaio/sandbox:0.5.0` | Base container image for Daytona sandboxes. |
| `N8N_INSTANCE_AI_SANDBOX_TIMEOUT` | Number | `300000` | Default time limit, in milliseconds, for a command that n8n Assistant runs in the sandbox. |
| `N8N_INSTANCE_AI_SANDBOX_AUTO_STOP_MINUTES` | Number | `15` | Minutes an idle Daytona sandbox waits before Daytona stops it. Set to `0` to keep sandboxes running. |
| `N8N_INSTANCE_AI_SANDBOX_AUTO_ARCHIVE_MINUTES` | Number | `60` | Minutes a stopped Daytona sandbox waits before Daytona archives it. Set to `0` to use Daytona's longest interval. |
| `N8N_INSTANCE_AI_SANDBOX_AUTO_DELETE_MINUTES` | Number | `10080` | Minutes a stopped Daytona sandbox waits before Daytona deletes it. Set to `0` to delete a sandbox when it stops, or to a negative number to keep stopped sandboxes. |

## Web search and web access

Web search is optional. See [Enable web search](../../set-up-n8n-assistant.md#enable-web-search).

| Variable | Type | Default | Description |
| :------- | :--- | :------ | :---------- |
| `INSTANCE_AI_BRAVE_SEARCH_API_KEY` | String | - | Brave Search API key. This variable doesn't use the `N8N_` prefix. When you also set `N8N_INSTANCE_AI_SEARXNG_URL`, Brave Search takes priority. |
| `N8N_INSTANCE_AI_SEARXNG_URL` | String | - | URL of a SearXNG instance, for example `http://searxng:8080`. SearXNG needs no API key. |
| `N8N_INSTANCE_AI_DEFAULT_TRUSTED_DOMAINS_ENABLED` | Boolean | `true` | Whether n8n Assistant can fetch pages from n8n's built-in list of about 150 documentation sites without asking the user first. Set to `false` to make these sites follow the **Fetch URLs** permission, like any other site. You set that permission in **Instance settings > Assistant** or with `fetchUrl` in `N8N_INSTANCE_AI_PERMISSIONS`. Available from n8n 3.7.0. |
| `N8N_INSTANCE_AI_TRUSTED_DOMAINS` | String | - | Comma-separated list of extra domains that n8n Assistant can fetch pages from without asking the user first, for example `docs.example.com,wiki.example.com`. Each domain includes its subdomains. To use only your own list, also set `N8N_INSTANCE_AI_DEFAULT_TRUSTED_DOMAINS_ENABLED` to `false`. Available from n8n 3.7.0. |

## Approvals and MCP access

{% hint style="info" %}
**Feature availability**

`N8N_INSTANCE_AI_PERMISSIONS` and `N8N_INSTANCE_AI_MCP_ACCESS_ENABLED` are available from n8n 3.7.0.
{% endhint %}

These variables set the approval mode of n8n Assistant actions and whether users can connect n8n Assistant to servers from the [MCP registry](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/integrate-ai/mcp-servers). For how approvals look to users, see [Review AI-generated changes](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/ways-of-building-workflows/n8n-assistant#review-ai-generated-changes).

| Variable | Type | Default | Description |
| :------- | :--- | :------ | :---------- |
| `N8N_INSTANCE_AI_PERMISSIONS` | String | - | Approval settings for n8n Assistant actions, as a comma-separated list of `action=mode` pairs, for example `fetchUrl=blocked,webSearch=blocked`. Each action you list overrides its choice under **Permissions** in **Instance settings > Assistant**, and admins can't change it there. Actions you don't list keep the saved choice. See the modes and actions below. |
| `N8N_INSTANCE_AI_MCP_ACCESS_ENABLED` | Boolean | `true` | Whether users can connect n8n Assistant to servers from the MCP registry. When set, it overrides **Let users connect MCP servers** in **Instance settings > Assistant**, and admins can't change it there. It's separate from `N8N_MCP_ACCESS_ENABLED`, which controls n8n's own MCP server. |

### Set approvals with N8N_INSTANCE_AI_PERMISSIONS

```bash
# Block web access, and let n8n Assistant create workflows without asking
N8N_INSTANCE_AI_PERMISSIONS=fetchUrl=blocked,webSearch=blocked,createWorkflow=always_allow
```

Each mode matches an option under **Permissions** in **Instance settings > Assistant**:

| Mode | Option in the settings | Result |
| :--- | :--------------------- | :----- |
| `require_approval` | **Ask first** | n8n Assistant asks for approval before it runs the action. The user approves it, or n8n Assistant approves a routine action itself when the user chooses the **Approve for me** [approval mode](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/ways-of-building-workflows/n8n-assistant#choose-an-approval-mode-for-n8n-assistant). |
| `always_allow` | **Allow** | n8n Assistant runs the action without asking. |
| `blocked` | **Block** | n8n Assistant can't run the action. |

n8n applies these rules to the list:

* `createPreference` accepts only `always_allow` and `blocked`.
* `runWorkflow=blocked` also blocks `executeNode`, unless you list `executeNode` yourself.
* n8n ignores a pair with an unknown action or mode, and a second pair for the same action. It logs a warning that lists the known actions.

Without a saved choice or a pair in this variable, every action uses `require_approval`, except `mcpRead` and `createPreference`, which use `always_allow`.

These are the actions, with the name of each one in the settings:

| Action | Name in the settings |
| :----- | :------------------- |
| `createWorkflow` | **Create workflows** |
| `updateWorkflow` | **Update workflows** |
| `runWorkflow` | **Run workflows** |
| `publishWorkflow` | **Activate workflows** |
| `deleteWorkflow` | **Delete workflows** |
| `restoreWorkflowVersion` | **Restore workflow versions** |
| `tagWorkflow` | **Tag workflows** |
| `moveWorkflowToFolder` | **Move workflows to folders** |
| `executeNode` | **Execute a node** |
| `cleanupTestExecutions` | **Clean up test executions** |
| `createFolder` | **Create folders** |
| `deleteFolder` | **Delete folders** |
| `createDataTable` | **Create data tables** |
| `deleteDataTable` | **Delete data tables** |
| `mutateDataTableSchema` | **Modify data table schema** |
| `mutateDataTableRows` | **Modify data table rows** |
| `createCredential` | **Create credentials from a browser session** |
| `deleteCredential` | **Delete credentials** |
| `fetchUrl` | **Fetch URLs** |
| `webSearch` | **Search the web** |
| `createPreference` | **Save preferences from chat** |
| `createSkill` | **Create skills** |
| `updateSkill` | **Update skills** |
| `deleteSkill` | **Delete skills** |
| `mcpRead` | **Use read-only tools** |
| `mcpWrite` | **Use write and delete tools** |
| `deleteMcpServer` | **Delete MCP servers** |

## Instance context and suggestions

For what these features do and how to turn them on, see [Enable instance context](../../set-up-n8n-assistant.md#enable-instance-context) and [Enable node type counting](../../set-up-n8n-assistant.md#enable-node-type-counting).

| Variable | Type | Default | Description |
| :------- | :--- | :------ | :---------- |
| `N8N_ACTIVITY_LOG_ENABLED` | Boolean | `true` | Whether n8n records recent changes to workflows and credentials in the activity log. From n8n 3.5.0, this variable alone turns instance context on or off. Earlier versions also need the feature flag in [Enable instance context](../../set-up-n8n-assistant.md#enable-instance-context). Set to `false` to stop recording. n8n Assistant and MCP clients then can't read recent activity. Existing entries stay until pruning removes them. |
| `N8N_ACTIVITY_LOG_RETENTION_DAYS` | Number | `0` | Days to keep activity entries. Set to `0` to turn off age-based pruning. |
| `N8N_ACTIVITY_LOG_MAX_ENTRIES` | Number | `1000` | Maximum number of activity entries across all projects. Set to `0` to turn off count-based pruning. |
| `N8N_INSTANCE_AI_NODE_USAGE_ENABLED` | Boolean | `false` | Set to `true` to turn node type counting on, whatever the feature flag returns. `false` doesn't turn it off. It hands the decision back to the feature flag. |
| `N8N_INSTANCE_AI_WORKFLOW_SUGGESTIONS_ENABLED` | Boolean | `true` | Whether workflow suggestions, self-healing investigations, and result review are on. Defaults to `true` from n8n 3.5.0 (`false` in earlier versions). Set to `false` to turn them off. See [Self-healing workflows](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/manage-workflows/self-healing-workflows). |

## Related resources

* [Environment variables](./)
* [Set up n8n Assistant](../../set-up-n8n-assistant.md)
