---
description: Set up n8n Assistant on self-hosted n8n using environment variables.
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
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

# Set up n8n Assistant

{% hint style="info" %}
**Feature availability**

n8n Assistant is available on:

- **n8n Cloud:** Starter, Pro
- **Self-hosted:** Community, Registered Community, Business, Enterprise

On self-hosted Business and Enterprise plans, use n8n 3.6.0 or later.
{% endhint %}

{% hint style="info" %}
**Limited enterprise readiness**

n8n Assistant has Limited enterprise readiness. It partially supports the following Enterprise capabilities:

- **RBAC and project scoping**
- **Audit events and log streaming**
- **Data residency**
- **Queue mode and multi-main**
- **Environments and source control**

Other Enterprise capabilities either don't apply to n8n Assistant or it doesn't support them yet. Refer to [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#enterprise-capabilities) for the full list of Enterprise capabilities.
{% endhint %}

## What n8n Assistant needs

Every self-hosted n8n Assistant setup needs three things:

* **A model provider:** An API key for Anthropic, OpenAI, or OpenRouter, or an account with Google Vertex AI, Amazon Bedrock, or Microsoft Foundry.
* **A sandbox (required):** An isolated environment where n8n Assistant runs code.
* **A search provider (optional):** Lets n8n Assistant look things up on the web.

On self-hosted Business and Enterprise plans, n8n Assistant is available from n8n 3.6.0. On Enterprise, it's off by default. An instance owner or admin can [enable it](#enable-n8n-assistant) in **Instance settings** > **Assistant**.

How you provide the sandbox is the main decision. For self-hosted production, n8n recommends running the n8n sandbox service (`n8n-sandbox`) with Sysbox runners, ideally on Kubernetes. If you can send workflow data to a third party, Daytona is a managed alternative. The bundled sandbox that the [one-line setup command](../install-options/one-line-setup.md) and [Docker Compose guide](../install-options/install-using-docker-compose.md) set up automatically is for development and testing only. Its privileged runner gives weak isolation.

[Pick your setup](#pick-your-setup) below based on how you installed n8n and where you're running it.

### Before you start

Make sure you have:

* Access to configure environment variables for the n8n instance.
* A recent version of n8n. Run the latest stable release or later. Older versions may work, but newer is better. On self-hosted Business and Enterprise plans, use n8n 3.6.0 or later. Before upgrading from n8n 2.x, review the [n8n 3.0 breaking changes](https://app.gitbook.com/s/hhM8Cox90Piiv0u0EgHM/v30-breaking-changes).
* Access to a supported LLM provider: an API key for Anthropic, OpenAI, or OpenRouter, or an account with Google Vertex AI, Amazon Bedrock, or Microsoft Foundry.
* The `instance-ai` and `agents` modules loaded. Both load by default. n8n Assistant runs on the agents runtime, so it needs the `agents` module too. Make sure `N8N_DISABLED_MODULES` doesn't include either of them.

## Pick your setup

| Setup | When to use this | Sandbox hosted by | Best for |
| --- | --- | --- | --- |
| [1. n8n sandbox service on Kubernetes with Sysbox](#setup-1-n8n-sandbox-service-on-kubernetes-with-sysbox-recommended-for-self-hosted-production) | You're self-hosting in production and can't send workflow data to a third party. | You | Self-hosted production |
| [2. Daytona (managed sandbox)](#setup-2-daytona-managed-sandbox) | You want the easiest setup with no sandbox infrastructure to run, and a third party can process your workflow data. | Daytona | Production, where a third-party service is acceptable |
| [3. Bundled sandbox](#setup-3-bundled-sandbox-for-development-and-testing) | You installed with the one-line setup command or the Docker Compose guide, or you're running the bundled sandbox yourself. | You | Development and testing only |

### Setup 1: n8n sandbox service on Kubernetes with Sysbox (recommended for self-hosted production)

The n8n sandbox service runs sandboxes in Sysbox nodes on a Kubernetes cluster you control. Workflow data stays in your infrastructure, and the runners don't need `privileged: true`. This is the setup n8n recommends for self-hosted production.

**What you need:**

* A Kubernetes cluster, version 1.32 or later.
* A dedicated Linux node pool for the sandbox runners, with Sysbox installed on it. Use Ubuntu worker nodes.
* At least four CPUs and 4 GB RAM per node in that pool.
* The `br_netfilter` kernel module loaded on those nodes.
* An LLM API key.

Provider notes:

* **GKE:** Use Standard clusters with Ubuntu node pools. Autopilot isn't supported.
* **EKS:** Use Ubuntu worker nodes, not the default Amazon Linux.
* **AKS:** The default worker nodes work. Use at least four vCPUs per node.

**Steps:**

1. Follow the [Kubernetes quickstart](https://github.com/n8n-io/n8n-sandbox-service/blob/main/docs/quickstart-k8s.md) in the n8n sandbox service repository to deploy the sandbox API and Sysbox runners.
2. Point n8n at the sandbox API using the same variables as the bundled sandbox:

   ```bash
   N8N_INSTANCE_AI_SANDBOX_ENABLED=true
   N8N_INSTANCE_AI_SANDBOX_PROVIDER=n8n-sandbox
   N8N_SANDBOX_SERVICE_URL=<your-sandbox-api-url>
   N8N_SANDBOX_SERVICE_API_KEY=<your-sandbox-api-key>
   ```

   | Variable | Description |
   | --- | --- |
   | `N8N_INSTANCE_AI_SANDBOX_ENABLED` | Set to `true`. |
   | `N8N_INSTANCE_AI_SANDBOX_PROVIDER` | Set to `n8n-sandbox`. |
   | `N8N_SANDBOX_SERVICE_URL` | URL of the sandbox API, reachable from n8n. |
   | `N8N_SANDBOX_SERVICE_API_KEY` | Must match a value in `SANDBOX_API_KEYS` on the sandbox API. |

3. Add your model key (see [Choose a model provider](#choose-a-model-provider)) and restart n8n.
4. [Finish setup and check the connection](#enable-n8n-assistant).

{% hint style="warning" %}
Some distributions, such as Talos and Bottlerocket, use an immutable root filesystem and can't run Sysbox. The quickstart describes a fallback that uses a privileged runner. That runner has the same weak isolation as the bundled sandbox in [setup 3](#setup-3-bundled-sandbox-for-development-and-testing): code that escapes the sandbox reaches the node. Use it only on a dedicated node pool with no other workloads, keep it private, and proceed only if your security team accepts that risk.
{% endhint %}

### Setup 2: Daytona (managed sandbox)

Daytona creates sandboxes on demand instead of you hosting the containers yourself. It's the easiest option to set up and needs no sandbox infrastructure.

Daytona is a third-party service. You need your own Daytona account, and workflow data that n8n Assistant sends to the sandbox goes to Daytona. It's a valid choice for production if that's acceptable to you. If it isn't, for example because of data sovereignty requirements or an air-gapped environment, use [setup 1](#setup-1-n8n-sandbox-service-on-kubernetes-with-sysbox-recommended-for-self-hosted-production).

**What you need:** a Daytona account and API key, plus an LLM API key.

**Steps:**

1. Set these environment variables on your n8n instance:

   ```bash
   # Enable the module and choose a model
   N8N_ENABLED_MODULES=instance-ai
   N8N_INSTANCE_AI_MODEL=anthropic/claude-sonnet-5-5
   N8N_INSTANCE_AI_MODEL_API_KEY=sk-ant-xxx

   # Sandbox, required
   N8N_INSTANCE_AI_SANDBOX_ENABLED=true
   N8N_INSTANCE_AI_SANDBOX_PROVIDER=daytona
   N8N_INSTANCE_AI_SANDBOX_IMAGE=daytonaio/sandbox:0.5.3-slim

   # Daytona
   DAYTONA_API_URL=https://app.daytona.io/api
   DAYTONA_API_KEY=dtn_xxx

   # Web search, recommended
   INSTANCE_AI_BRAVE_SEARCH_API_KEY=BSA-xxx
   ```

   | Variable | Description |
   | --- | --- |
   | `N8N_ENABLED_MODULES` | Must include `instance-ai` to enable the module. |
   | `N8N_INSTANCE_AI_MODEL` | Selects the LLM in `provider/model` format. Has a default (`anthropic/claude-sonnet-5-5`). Set it explicitly only if you want a different model. |
   | `N8N_INSTANCE_AI_MODEL_API_KEY` | API key for the selected provider. |
   | `N8N_INSTANCE_AI_SANDBOX_ENABLED` | Set to `true`. n8n Assistant requires a sandbox. |
   | `N8N_INSTANCE_AI_SANDBOX_PROVIDER` | Set to `daytona`. |
   | `N8N_INSTANCE_AI_SANDBOX_IMAGE` | Base container image for Daytona sandboxes. |
   | `DAYTONA_API_URL` | Daytona API endpoint. |
   | `DAYTONA_API_KEY` | Your Daytona API key. |
   | `INSTANCE_AI_BRAVE_SEARCH_API_KEY` | Brave Search API key for web search. This variable intentionally doesn't use the `N8N_` prefix. |

   Docker Compose example:

   ```yaml
   services:
     n8n:
       image: n8nio/n8n
       environment:
         N8N_ENABLED_MODULES: instance-ai
         N8N_INSTANCE_AI_MODEL: anthropic/claude-sonnet-5-5
         N8N_INSTANCE_AI_MODEL_API_KEY: sk-ant-xxx
         N8N_INSTANCE_AI_SANDBOX_ENABLED: 'true'
         N8N_INSTANCE_AI_SANDBOX_PROVIDER: daytona
         N8N_INSTANCE_AI_SANDBOX_IMAGE: daytonaio/sandbox:0.5.3-slim
         DAYTONA_API_URL: https://app.daytona.io/api
         DAYTONA_API_KEY: dtn_xxx
         INSTANCE_AI_BRAVE_SEARCH_API_KEY: BSA-xxx
   ```

2. Restart n8n, then [finish setup and check the connection](#enable-n8n-assistant).

**Optional: tune the sandbox lifecycle**

```bash
N8N_INSTANCE_AI_SANDBOX_AUTO_STOP_MINUTES=15
N8N_INSTANCE_AI_SANDBOX_AUTO_ARCHIVE_MINUTES=60
N8N_INSTANCE_AI_SANDBOX_AUTO_DELETE_MINUTES=10080
```

{% hint style="info" %}
By default, Daytona stops an idle sandbox after 15 minutes, archives a stopped sandbox after one hour, and deletes it after seven days. Change these settings with the variables above.
{% endhint %}

### Setup 3: Bundled sandbox (for development and testing)

{% hint style="warning" %}
The bundled sandbox runs `sandbox-runner-1` with `privileged: true` and Docker-in-Docker. That's weak isolation: code that escapes the sandbox reaches the host, so treat the runner as equivalent to root on the host. Use this setup for development and testing, not production. If you run it anyway, use a dedicated host or VM with nothing else running on it, and never expose it to the internet. A dedicated VM limits the damage of an escape but doesn't remove the risk.
{% endhint %}

#### Already running the sandbox

If you installed n8n with the [one-line setup command](../install-options/one-line-setup.md) or built it by hand with the [Docker Compose guide](../install-options/install-using-docker-compose.md), the sandbox and search, using bundled SearXNG, are already running. All that's left is a model key.

**What you need:** an LLM API key. Nothing else.

**Steps:**

The quickest way: open **Instance settings** > **Assistant** and add your model key there. Prefer `.env`? Use the steps below.

1. Add your model key to `.env`:

   ```bash
   N8N_INSTANCE_AI_MODEL_API_KEY=sk-ant-xxx
   ```

2. Restart n8n.
3. [Finish setup and check the connection](#enable-n8n-assistant).

`N8N_INSTANCE_AI_MODEL` defaults to `anthropic/claude-sonnet-5-5` from n8n 3.8.0. From n8n 2.48.0 to 3.7, it defaults to `anthropic/claude-opus-5-5`. Earlier versions default to `anthropic/claude-opus-4-8`. Set it explicitly only if you want a different model (see [Choose a model provider](#choose-a-model-provider)). To keep Claude Opus 5.5, set `N8N_INSTANCE_AI_MODEL=anthropic/claude-opus-5-5`.

If you connect through a gateway with `N8N_INSTANCE_AI_MODEL_URL` and don't set a model, make sure the gateway offers Claude Sonnet 5.5. If it doesn't, set `N8N_INSTANCE_AI_MODEL` to a model it offers, such as `anthropic/claude-opus-4-8`.

Prefer to watch? This [video guide](https://go.n8n.io/RZZWq1) covers the setup end to end, from the one-line install to selecting a provider and model in the editor.

#### Self-host the sandbox manually

Use this if you're configuring n8n outside of the one-line setup command or Docker Compose guide, and you want to run the bundled sandbox yourself for development or testing.

This means hosting two extra containers yourself: the sandbox API and a privileged Docker-in-Docker runner, plus mutual TLS between them. For production, use [setup 1](#setup-1-n8n-sandbox-service-on-kubernetes-with-sysbox-recommended-for-self-hosted-production) or [setup 2](#setup-2-daytona-managed-sandbox) instead.

**What you need:**

* The n8n Sandbox Service running and reachable from n8n. See the [Docker Compose guide](../install-options/install-using-docker-compose.md) for the full stack (`sandbox-certs`, `sandbox-api`, `sandbox-runner-1`) and its secrets.
* An LLM API key.

**Steps:**

1. Stand up the sandbox stack (Docker Compose guide linked above).
2. Point n8n at it:

   ```bash
   N8N_INSTANCE_AI_SANDBOX_ENABLED=true
   N8N_INSTANCE_AI_SANDBOX_PROVIDER=n8n-sandbox
   N8N_SANDBOX_SERVICE_URL=http://sandbox-api:8080
   N8N_SANDBOX_SERVICE_API_KEY=my-sandbox-api-key
   ```

   | Variable | Description |
   | --- | --- |
   | `N8N_INSTANCE_AI_SANDBOX_ENABLED` | Set to `true`. |
   | `N8N_INSTANCE_AI_SANDBOX_PROVIDER` | Set to `n8n-sandbox`. |
   | `N8N_SANDBOX_SERVICE_URL` | URL of the sandbox API, reachable from n8n. |
   | `N8N_SANDBOX_SERVICE_API_KEY` | Must match `SANDBOX_API_KEYS` on the API container. |

3. Add your model key (see [Choose a model provider](#choose-a-model-provider)) and restart n8n.
4. [Finish setup and check the connection](#enable-n8n-assistant).

**Verify:**

```bash
curl http://<sandbox-api-host>:8080/healthz
```

Expected response: `{"status":"ok"}`

**Notes:**

* Replace `my-sandbox-api-key` with your own secret, and set matching registration-token and runner-key secrets on the API and runner containers. See the [Docker Compose guide](../install-options/install-using-docker-compose.md) for the full set of variables and how they connect.
* `N8N_SANDBOX_SERVICE_API_KEY` must match a value in `SANDBOX_API_KEYS` on the sandbox API container.
* The runner pulls its sandbox image on first use. For air-gapped setups, preload that image into the runner's inner Docker.
* Hostnames matter. The certificates are issued for `sandbox-api` and `sandbox-runner-<n>`, so keep those service names or regenerate certificates with matching SANs.

## Choose a model provider

`N8N_INSTANCE_AI_MODEL` uses this format:

```
provider/model
```

Supported providers are:

* `anthropic`
* `openai`
* `openrouter`
* `google-vertex` and `google-vertex-anthropic` (see [Use Google Vertex AI](#use-google-vertex-ai))
* `aws-bedrock` (see [Use Amazon Bedrock](#use-amazon-bedrock))
* `azure-openai` (see [Use Microsoft Foundry](#use-microsoft-foundry))

For a hosted provider, start with `anthropic/claude-sonnet-5-5` or `openai/gpt-5.5`.

Examples:

```bash
# Anthropic
N8N_INSTANCE_AI_MODEL=anthropic/claude-sonnet-5-5

# OpenAI
N8N_INSTANCE_AI_MODEL=openai/gpt-5.5

# OpenRouter
N8N_INSTANCE_AI_MODEL=openrouter/deepseek/deepseek-v4-pro
```

Set `N8N_INSTANCE_AI_MODEL_API_KEY` to the API key for the provider you choose.

If `N8N_INSTANCE_AI_MODEL_API_KEY` isn't set, n8n uses the provider's standard environment variable as a fallback:

* `ANTHROPIC_API_KEY`
* `OPENAI_API_KEY`
* `OPENROUTER_API_KEY`

### Use a local or custom OpenAI-compatible endpoint

To use a local or custom OpenAI-compatible endpoint, set `N8N_INSTANCE_AI_MODEL_URL`.

```bash
N8N_INSTANCE_AI_MODEL_URL=http://localhost:1234/v1
N8N_INSTANCE_AI_MODEL_API_KEY=optional-key
```

Some local servers don't require an API key.

### Connect through a model gateway

If a gateway sits between n8n and the model, set the gateway URL in `N8N_INSTANCE_AI_MODEL_URL`. Two more variables cover what gateways often need. Both are available from n8n 3.6.0.

```bash
N8N_INSTANCE_AI_MODEL=openai/<model-name-on-your-gateway>
N8N_INSTANCE_AI_MODEL_URL=https://<your-gateway-host>/v1
N8N_INSTANCE_AI_MODEL_API_KEY=<your-gateway-key>

# Headers the gateway needs to accept or route a request
N8N_INSTANCE_AI_MODEL_HEADERS='{"x-team":"platform","x-env":"prod"}'

# Use Chat Completions when the gateway doesn't offer the Responses API
N8N_INSTANCE_AI_MODEL_API_FORMAT=chat
```

| Variable | Description |
| --- | --- |
| `N8N_INSTANCE_AI_MODEL_HEADERS` | Extra HTTP headers for every model request, as a JSON object of header names and values. n8n doesn't send them for Google Vertex AI, Amazon Bedrock, Microsoft Foundry, or OpenRouter models, or for a model connection saved in **Instance settings > Assistant**. n8n ignores a value that isn't a JSON object. |
| `N8N_INSTANCE_AI_MODEL_API_FORMAT` | API format for an `openai/` model on a custom endpoint. `auto` (default) tries the Responses API first and then Chat Completions. `responses` uses the Responses API only. `chat` uses Chat Completions. |

For request labels and stream timeouts, see [Custom endpoints and model gateways](basic-configuration/use-environment-variables/n8n-assistant.md#custom-endpoints-and-model-gateways). For output token limits, see [Model](basic-configuration/use-environment-variables/n8n-assistant.md#model).

### Use Google Vertex AI

To run n8n Assistant on a model from Google Vertex AI, use one of these providers in `N8N_INSTANCE_AI_MODEL`:

* `google-vertex`: Gemini and Claude models. It needs a service account key.
* `google-vertex-anthropic`: Claude models. It works with a service account key, or with the Application Default Credentials of the host.

```bash
# Gemini on Vertex AI with a service account key
N8N_INSTANCE_AI_MODEL=google-vertex/gemini-4-neon
N8N_INSTANCE_AI_VERTEX_PROJECT_ID=<your-project-id>
N8N_INSTANCE_AI_VERTEX_LOCATION=global
N8N_INSTANCE_AI_VERTEX_SERVICE_ACCOUNT_JSON='<service-account-key-json>'
```

```bash
# Claude on Vertex AI with Application Default Credentials
N8N_INSTANCE_AI_MODEL=google-vertex-anthropic/claude-opus-5-5
N8N_INSTANCE_AI_VERTEX_PROJECT_ID=<your-project-id>
N8N_INSTANCE_AI_VERTEX_LOCATION=us-east5
```

| Variable | Description |
| --- | --- |
| `N8N_INSTANCE_AI_VERTEX_PROJECT_ID` | Google Cloud project ID. |
| `N8N_INSTANCE_AI_VERTEX_LOCATION` | Google Cloud location, for example `global` or `us-east5`. Defaults to `global`. |
| `N8N_INSTANCE_AI_VERTEX_SERVICE_ACCOUNT_JSON` | Service account key, as a JSON object. Required for `google-vertex/` models. |

You don't need `N8N_INSTANCE_AI_MODEL_API_KEY` for Vertex AI. For the fallback that n8n uses when one of these variables is unset, see [Google Vertex AI](basic-configuration/use-environment-variables/n8n-assistant.md#google-vertex-ai).

### Use Amazon Bedrock

{% hint style="info" %}
**Feature availability**

Amazon Bedrock as a model provider for n8n Assistant is available from n8n 3.7.0.
{% endhint %}

To run n8n Assistant on a model from Amazon Bedrock, use the `aws-bedrock` provider. After the provider, put a model ID, an inference profile ID, or an ARN.

```bash
# Sign in with access keys
N8N_INSTANCE_AI_MODEL=aws-bedrock/<inference-profile-id>
N8N_INSTANCE_AI_BEDROCK_REGION=us-east-1
N8N_INSTANCE_AI_BEDROCK_ACCESS_KEY_ID=<your-access-key-id>
N8N_INSTANCE_AI_BEDROCK_SECRET_ACCESS_KEY=<your-secret-access-key>
```

```bash
# Assume an IAM role with the AWS identity of the host
N8N_AWS_SYSTEM_CREDENTIALS_ACCESS_ENABLED=true
N8N_INSTANCE_AI_MODEL=aws-bedrock/<inference-profile-id>
N8N_INSTANCE_AI_BEDROCK_REGION=us-east-1
N8N_INSTANCE_AI_BEDROCK_ROLE_ARN=arn:aws:iam::123456789012:role/n8n-bedrock
N8N_INSTANCE_AI_BEDROCK_EXTERNAL_ID=<your-external-id>
```

Set the access key ID and the secret access key together, or set neither. With neither, n8n uses the AWS identity of the host, such as an IAM role for a service account, an ECS task role, or an EC2 instance role. That needs `N8N_AWS_SYSTEM_CREDENTIALS_ACCESS_ENABLED` set to `true`.

For temporary keys, a custom endpoint such as a VPC endpoint, and the other options, see [Amazon Bedrock](basic-configuration/use-environment-variables/n8n-assistant.md#amazon-bedrock).

### Use Microsoft Foundry

{% hint style="info" %}
**Feature availability**

Microsoft Foundry as a model provider for n8n Assistant is available from n8n 3.7.0.
{% endhint %}

To run n8n Assistant on a model from Microsoft Foundry, use the `azure-openai` provider with the name of your deployment, and set `N8N_INSTANCE_AI_MODEL_URL` to your Foundry endpoint.

```bash
# Sign in with an API key
N8N_INSTANCE_AI_MODEL=azure-openai/<deployment-name>
N8N_INSTANCE_AI_MODEL_URL=https://<your-resource>.services.ai.azure.com/openai/v1
N8N_INSTANCE_AI_MODEL_API_KEY=<your-api-key>
```

```bash
# Sign in with a Microsoft Entra ID app registration
N8N_INSTANCE_AI_MODEL=azure-openai/<deployment-name>
N8N_INSTANCE_AI_MODEL_URL=https://<your-resource>.services.ai.azure.com/openai/v1
N8N_INSTANCE_AI_FOUNDRY_TENANT_ID=<directory-tenant-id>
N8N_INSTANCE_AI_FOUNDRY_CLIENT_ID=<application-client-id>
N8N_INSTANCE_AI_FOUNDRY_CLIENT_SECRET=<client-secret>
```

Use the API key or the app registration, not both.

n8n doesn't look up which model a deployment runs. It reads the deployment name:

* A name that starts with `claude-`, for example `claude-opus-5-5`, runs as that Claude model.
* A Claude deployment with any other name needs the `anthropic/` prefix, for example `azure-openai/anthropic/opus-prod`. It runs without extended thinking.
* For a deployment that isn't Claude, a name that starts like an OpenAI model name, such as `gpt-` or `o4`, uses the Responses API. Any other name uses Chat Completions. To change this, set `N8N_INSTANCE_AI_MODEL_API_FORMAT`.

For details on each variable, see [Microsoft Foundry](basic-configuration/use-environment-variables/n8n-assistant.md#microsoft-foundry).

## Enable n8n Assistant

After configuring your sandbox and model provider, restart n8n if you changed environment variables. Then complete these steps:

1. Sign in as an instance owner or admin. Open **Instance settings** > **Assistant**. If n8n Assistant is off, select **Enable n8n Assistant**.
2. Complete any setup prompts. If you don't want web search, select **Disable web search** and save your choice.
3. Open n8n Assistant in a project and send a message to check the connection.

You can override the UI toggle with the `N8N_INSTANCE_AI_ENABLED` environment variable. Set it to `true` to enable n8n Assistant or `false` to disable it, then restart n8n. To use the toggle again, remove the variable and restart n8n.

## Enable web search

Web search lets n8n Assistant look things up on the web. It's optional, and the rest of n8n Assistant works without it.

If you used the [one-line setup](../install-options/one-line-setup.md) or the [Docker Compose guide](../install-options/install-using-docker-compose.md), SearXNG is already bundled and running. No setup is needed unless you'd rather use Brave Search instead.

```bash
# Brave Search
INSTANCE_AI_BRAVE_SEARCH_API_KEY=BSA-xxx

# SearXNG
N8N_INSTANCE_AI_SEARXNG_URL=http://searxng:8080
```

{% hint style="info" %}
`INSTANCE_AI_BRAVE_SEARCH_API_KEY` intentionally doesn't use the `N8N_` prefix. Use the variable exactly as shown.
{% endhint %}

If you configure both, Brave Search takes priority over SearXNG. Free or unauthenticated providers, including SearXNG, can hit rate limits, so use Brave Search for a more reliable setup.

When you set either variable, n8n uses it instead of a search credential that an instance admin selected in **Instance settings > Assistant**.

## Enable instance context

{% hint style="info" %}
**Feature availability**

From n8n 3.5.0, instance context is on by default and n8n no longer uses the `114_instance_activity_context` flag. To turn instance context off, set `N8N_ACTIVITY_LOG_ENABLED` to `false`. The flag instructions in this section apply to earlier versions.
{% endhint %}

{% hint style="info" %}
**Feature availability**

The shared instance context flag and activity log retention settings documented here are available from n8n 2.41.0.
{% endhint %}

{% hint style="info" %}
**Preview status**

Instance context is in Preview and may change in future releases. n8n hasn't enabled instance context for all instances. Avoid relying on instance context for production work.
{% endhint %}

Instance context gives n8n Assistant a short summary of the project you open a conversation in. It includes workflows, recent changes, and execution results. It's optional, and the rest of n8n Assistant works without it. See [What n8n Assistant knows about your instance](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/ways-of-building-workflows/n8n-assistant#what-n8n-assistant-knows-about-your-instance).

The `114_instance_activity_context` PostHog flag controls it. n8n evaluates the flag for each instance, not for each user. The same flag controls activity recording, instance context in n8n Assistant, and the instance context tools on the [n8n MCP server](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/connect-to-n8n-mcp-server/mcp-server-tools-reference#instance-context).

On a self-hosted instance, set `N8N_FEATURE_FLAG_OVERRIDES` to override the PostHog value. For example, add this value to your `.env` file. Preserve any other entries in the JSON object.

```bash
N8N_FEATURE_FLAG_OVERRIDES='{"114_instance_activity_context":true}'
```

Restart n8n to apply the change.

| `N8N_FEATURE_FLAG_OVERRIDES` value | Result |
| --- | --- |
| `{"114_instance_activity_context":true}` | On, regardless of the PostHog value |
| `{"114_instance_activity_context":false}` | Off, even when PostHog returns `true` |
| No override for this flag | On only when PostHog returns `true`. Off otherwise |
| Invalid JSON or invalid override data | n8n ignores the overrides and uses the PostHog value |

If PostHog flag evaluation fails, the feature is off unless a valid override enables it.

One flag controls both halves. With the flag off, n8n writes no activity entries and n8n Assistant reads no instance context.

The activity log records that a change happened and which node types you added or removed in it. It never records parameter values. It reports what changed in a save, not what the project uses now. Node type counting reports current usage. It needs its own flag.

Turning the flag off stops new activity recording and new instance context reads. The activity log tool is unavailable. Entries recorded earlier remain subject to these retention settings:

| Variable | Default | Description |
| --- | --- | --- |
| `N8N_ACTIVITY_LOG_RETENTION_DAYS` | `0` | Days to keep activity entries. `0` disables age-based pruning. |
| `N8N_ACTIVITY_LOG_MAX_ENTRIES` | `1000` | Maximum activity entries across all projects. `0` disables count-based pruning. |

By default, n8n keeps the newest 1,000 activity entries across the instance. It doesn't remove entries based on age. An entry can remain indefinitely if the log stays below this limit.

Pruning runs every hour and continues when the flag is off. Restart n8n after changing these environment variables.

## Enable node type counting

{% hint style="info" %}
**Feature availability**

Node type counting is available from n8n 2.39.0. Enable node type counting with the feature flag or environment variable below.
{% endhint %}

Node type counting lets n8n Assistant ask how many workflows in a project use each node type, so it can follow your conventions without reading every workflow. It's separate from instance context and has its own flag.

The `109_instance_ai_node_usage` PostHog flag controls it. On a self-hosted instance, `N8N_INSTANCE_AI_NODE_USAGE_ENABLED` force-enables it:

```bash
N8N_INSTANCE_AI_NODE_USAGE_ENABLED=true
```

| Variable | Default | Description |
| --- | --- | --- |
| `N8N_INSTANCE_AI_NODE_USAGE_ENABLED` | `false` | Set to `true` to turn node type counting on, whatever the PostHog flag returns. |

This variable only turns node type counting on. Setting it to `false`, or leaving it out, hands the decision back to the PostHog flag, so it isn't a way to keep the feature off.

Node type counting reports counts of node types, never parameter values.

## Enable agents

You can [build and run agents on your instance](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-and-manage-agents) with or without n8n Assistant. Agents are in Preview and available from n8n 2.32.3.

{% hint style="info" %}
**Feature availability**

Agents are on by default on all self-hosted plans, including Enterprise.
{% endhint %}

You build agents manually with just the `agents` module: you pick the model, write the instructions, and attach the tools and skills yourself. n8n Assistant (`instance-ai`) is optional and adds AI-assisted building, where you describe an agent and n8n scaffolds it for you.

n8n Assistant itself runs on the agents runtime, so it needs the `agents` module loaded. You can still turn agents off in **Settings > Agents** and keep using n8n Assistant, but don't unload the `agents` module.

To change the instance setting:

1. Sign in as an instance owner or admin.
2. Open **Instance settings > Agents**.
3. Turn **Enable Agents** on or off.

n8n saves this choice across restarts and license changes. The setting is separate from **Instance settings > Assistant**. Turning agents off blocks new runs and cancels queued messages for future runs. Active runs can finish. See [Enable or disable agents](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-and-manage-agents#enable-or-disable-agents) for details.

The `agents` module loads by default. If you disabled it with `N8N_DISABLED_MODULES`, remove `agents` from that list and restart n8n to restore the settings page and n8n Assistant. Module environment variables don't override the saved agents setting.

### Shared sandbox and optional features

Use **Instance settings > Agents > Shared sandbox** to [configure the sandbox connection](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-and-manage-agents#configure-the-shared-sandbox). Agents and n8n Assistant use the same connection. Changes affect both features. You can configure it while either feature is off.

The shared sandbox editor requires the `instance-ai` module, which also loads by default. If you excluded it with `N8N_DISABLED_MODULES`, remove it from that list and restart n8n. You can keep n8n Assistant off in **Instance settings > Assistant**. You can also configure the sandbox with environment variables.

Enabling the shared sandbox also enables the agent knowledge base. For an environment-based setup, use these optional settings:

```bash
# Enable the agent knowledge base with your existing Daytona connection
N8N_AGENTS_AI_SANDBOX_ENABLED=true
N8N_INSTANCE_AI_SANDBOX_PROVIDER=daytona

# Let channels reach your instance
N8N_WEBHOOK_URL=https://<your-public-hostname>
```

| Variable | Description |
| --- | --- |
| `N8N_AGENTS_AI_SANDBOX_ENABLED` | Set to `true` to enable the knowledge base when the shared sandbox isn't already enabled. Requires a configured sandbox. Default: `false`. |
| `N8N_INSTANCE_AI_SANDBOX_PROVIDER` | Shared sandbox provider for agents and n8n Assistant. Use `n8n-sandbox` or `daytona`. Default: `n8n-sandbox`. |
| `N8N_WEBHOOK_URL` | Public, secure URL for your instance. Required to connect agents to channels such as Slack, Telegram, and Linear. Available from n8n 2.30.0; on earlier versions, use `WEBHOOK_URL`. |
| `N8N_AGENTS_WEBHOOK_CHANNEL_RATE_LIMIT` | The most requests one IP address can send to the agent [API channel](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-and-manage-agents/api) in five minutes. Each main instance counts separately. Set to `0` to turn off the limit. Default: `300`. Available from n8n 2.49.0. |

{% hint style="info" %}
**Feature availability**

The knowledge base needs a configured sandbox on self-hosted n8n. Without it, the rest of the agent still works. See [Pick your setup](#pick-your-setup) for sandbox options.
{% endhint %}

{% hint style="info" %}
**Preview status**

On self-hosted, the knowledge base is in Preview.
{% endhint %}

For a full deployment example, see [Installation options](../install-options/README.md). To create your first agent, see [Build and manage agents](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-and-manage-agents).

## Disable n8n Assistant

To turn n8n Assistant off, use **Instance settings > Assistant**. To unload its module, add `instance-ai` to `N8N_DISABLED_MODULES` and restart n8n:

```bash
N8N_DISABLED_MODULES=instance-ai
```

Unloading `instance-ai` also removes the shared sandbox editor from **Instance settings > Agents**. You can still configure the sandbox with environment variables.

Adding `agents` to `N8N_DISABLED_MODULES` also stops n8n Assistant, because it runs on the agents runtime. To turn off only agents, use **Settings > Agents** instead.

## Troubleshooting

If n8n Assistant doesn't appear or doesn't work, check for these issues.

**General**

* n8n Assistant is on in **Instance settings** > **Assistant**, and `N8N_INSTANCE_AI_ENABLED` isn't set to `false`. On Enterprise, n8n Assistant is off by default.
* `N8N_DISABLED_MODULES` doesn't include `instance-ai` or `agents`. n8n Assistant needs both modules. If `agents` is missing, the n8n log shows `The Assistant agent needs the agents module, so it is not registered`.
* The model value uses `provider/model` format if you set `N8N_INSTANCE_AI_MODEL`.
* The API key is valid for the selected provider.
* `N8N_INSTANCE_AI_SANDBOX_ENABLED` is set to `true`.

**n8n sandbox service (setups 1 and 3)**

* `N8N_SANDBOX_SERVICE_API_KEY` matches `SANDBOX_API_KEYS` on the API container.
* The sandbox health check returns `{"status":"ok"}`.
* `N8N_SANDBOX_SERVICE_URL` is reachable from the n8n container.

**Daytona (setup 2)**

* `DAYTONA_API_URL` and `DAYTONA_API_KEY` are set.
* Your Daytona account has capacity to create a new sandbox.

**Web search**

* `INSTANCE_AI_BRAVE_SEARCH_API_KEY` is set, or `N8N_INSTANCE_AI_SEARXNG_URL` is set.
* If nothing is set, this is expected. Web search is optional and the rest of n8n Assistant still works.

**Instance context**

* From n8n 3.5.0, `N8N_ACTIVITY_LOG_ENABLED` isn't set to `false`.
* On earlier versions, the `114_instance_activity_context` flag is on for your instance. Set `N8N_FEATURE_FLAG_OVERRIDES` to `{"114_instance_activity_context":true}` to force it on.
* Nothing changed in the project yet. The activity log only records changes made after the flag went on.
* The project is empty, and nothing has run in it. n8n Assistant reports nothing rather than an empty summary.

**Node type counting**

* The `109_instance_ai_node_usage` flag is on, or `N8N_INSTANCE_AI_NODE_USAGE_ENABLED` has the value `true`.
* Setting the variable to `false` doesn't keep the feature off. It hands the decision back to the flag.
* It's independent of instance context. Turning instance context on doesn't turn node type counting on.

## Related resources

* [Configure n8n](./)
* [n8n Assistant environment variables](basic-configuration/use-environment-variables/n8n-assistant.md)
* [Set up apps](set-up-apps.md)
