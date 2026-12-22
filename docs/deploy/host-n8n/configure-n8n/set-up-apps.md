---
description: >-
  Set up n8n apps on self-hosted n8n: enable the apps module, give apps their
  own domain, and configure DNS and TLS for it.
status: preview
tags:
  - tag: preview
    primary: true
layout:
  description:
    visible: false
---

# Set up apps

To set up apps on self-hosted n8n, you enable the `apps` module and give apps their own domain, where each app gets its own subdomain.

{% hint style="info" %}
**Feature availability**

Apps are available on:

- **n8n Cloud:** Starter, Pro
- **Self-hosted:** All editions

Apps aren't available on n8n Cloud Enterprise. Apps are available from n8n 3.7.0.
{% endhint %}

{% hint style="info" %}
**Preview status**

Apps are in Preview and may change in future releases. Avoid relying on them in production. Refer to [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

{% hint style="info" %}
**Limited enterprise readiness**

Apps have Limited enterprise readiness. They partially support the following Enterprise capabilities:

- **SSO**
- **RBAC and project scoping**
- **Queue mode and multi-main**

Other Enterprise capabilities either don't apply to apps or apps don't support them yet. Refer to [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#enterprise-capabilities) for the full list of Enterprise capabilities.
{% endhint %}

## What apps need

An n8n app is a small web app that n8n Assistant builds and n8n serves. Refer to [Build apps](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-apps) for what apps are and how people use them.

Every self-hosted apps setup needs four things:

* **n8n Assistant with a sandbox:** n8n Assistant writes the app, and n8n builds it in the same sandbox that n8n Assistant uses.
* **The `apps` module:** It's off by default.
* **A separate domain for apps:** Each app gets its own subdomain under a parent domain, for example `sales.apps.example.net`.
* **DNS and TLS for that domain:** A wildcard DNS record and a wildcard certificate, with every app subdomain reaching n8n. n8n recommends a reverse proxy for this.

The domain is the main part of the setup. To try apps on your own computer first, use [Try apps locally](#try-apps-locally), which needs no DNS or certificates.

### Before you start

Make sure you have:

* n8n 3.7.0 or later.
* Access to configure environment variables for the n8n instance.
* n8n Assistant set up with a working sandbox. Follow [Set up n8n Assistant](set-up-n8n-assistant.md) and check that n8n Assistant replies before you continue. On Enterprise, n8n Assistant is off by default. An instance owner or admin can turn it on in **Instance settings** > **Assistant**.
* For production: a domain you control and a way to get a wildcard TLS certificate for it. n8n also recommends a reverse proxy in front of n8n.

## How app addresses work

You set a parent URL for apps with `N8N_APPS_BASE_URL`, for example `https://apps.example.net`. n8n gives each app two addresses under it:

| Address | Example | Used for |
| --- | --- | --- |
| `<namespace>.<parent>` | `https://sales.apps.example.net` | The published app that people open |
| `<namespace>--preview.<parent>` | `https://sales--preview.apps.example.net` | The app's **Preview** tab in the editor |

The namespace is the part of the **App URL** that the app's builder chooses. Both addresses are one level below the parent, so one wildcard DNS record and one wildcard certificate for `*.apps.example.net` cover every app.

The parent URL must follow these rules:

* It's a full URL with `https://` or `http://`, and an optional port.
* It has no path, query, fragment, user name, or password.
* It uses a host name, not an IP address.
* It's separate from your n8n editor and webhook hosts. For example, with n8n at `n8n.example.com`, you can use `apps.example.net`. Don't use `example.com`, because `n8n.example.com` is one of its subdomains.

n8n handles every request to the parent host and its subdomains as an app request. Don't serve anything else under the parent domain.

## Set up apps for production

These steps use `n8n.example.com` for n8n and `apps.example.net` as the parent domain for apps. Replace them with your own domains.

### Step 1: Create a wildcard DNS record

Point `*.apps.example.net` at the same server as `n8n.example.com`. For example, a DNS record such as:

```text
*.apps.example.net.	300	IN	CNAME	n8n.example.com.
```

Check that a test subdomain resolves:

```bash
dig +short test.apps.example.net
```

### Step 2: Get a wildcard TLS certificate

Get a certificate for `*.apps.example.net`. With Let's Encrypt, wildcard certificates need the DNS-01 challenge, so use a certificate tool or proxy that supports your DNS provider. Refer to [Set up SSL](security/set-up-ssl.md) for how n8n uses certificates.

Use HTTPS in production. Over HTTPS, n8n marks app cookies as secure and lets the editor show the app preview in a frame. Over HTTP, the preview may not work.

### Step 3: Send app subdomains to n8n

Requests for `*.apps.example.net` must reach n8n on the same port as the editor, with the original host name. n8n reads the host name to decide which app to serve.

n8n recommends a reverse proxy for this. Refer to [Use a reverse proxy for apps](#use-a-reverse-proxy-for-apps-recommended) to set it up. You can also [serve apps without a reverse proxy](#serve-apps-without-a-reverse-proxy).

When you've set it up, check that a test subdomain reaches n8n over HTTPS:

```bash
curl -I https://test.apps.example.net
```

Any HTTP response means that DNS, the certificate, and the routing to n8n work. If `curl` reports a certificate error, check that the certificate from [Step 2](#step-2-get-a-wildcard-tls-certificate) covers `*.apps.example.net` and that your reverse proxy or n8n uses it.

### Step 4: Enable the apps module

Set these environment variables on your n8n instance:

```bash
# Load the apps module, which is off by default
N8N_ENABLED_MODULES=apps

# Parent URL for app subdomains
N8N_APPS_BASE_URL=https://apps.example.net

# Number of reverse proxies in front of n8n. Set only if you use a reverse proxy
N8N_PROXY_HOPS=1
```

| Variable | Description |
| --- | --- |
| `N8N_ENABLED_MODULES` | Must include `apps`. If it already lists other modules, add `apps` to the comma-separated list, for example `instance-ai,apps`. |
| `N8N_APPS_BASE_URL` | Parent URL for app subdomains. Required when the `apps` module is on. n8n doesn't start without it. |
| `N8N_PROXY_HOPS` | Number of reverse proxies in front of n8n. Set it only behind a reverse proxy, so n8n reads the app host and client address from your proxy. |

Docker Compose example:

```yaml
services:
  n8n:
    image: n8nio/n8n
    environment:
      N8N_ENABLED_MODULES: apps
      N8N_APPS_BASE_URL: https://apps.example.net
      # Only behind a reverse proxy
      N8N_PROXY_HOPS: '1'
```

Restart n8n. When the module loads, the n8n log shows `The apps module is experimental.`

### Step 5: Check that apps work

1. Open n8n Assistant in a project and ask it to build a small app, for example "Build an app that shows a counter with a button to increase it."
2. When the app is ready, open its **Preview** tab and check that the app loads.
3. Publish the app, then open its address, for example `https://counter.apps.example.net`, in a new browser tab. Sign in when n8n asks you to.

Refer to [Create and edit an app](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-apps/create-and-edit-an-app) and [Publish and share an app](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-apps/publish-and-share-an-app) for these steps in detail.

## Use a reverse proxy for apps (recommended)

A reverse proxy isn't required for apps, but n8n recommends one for production. A reverse proxy:

* Handles TLS and certificate renewals for `*.apps.example.net`, so n8n doesn't have to.
* Lets n8n and apps both use port 443 while n8n listens on its own port.
* Passes each visitor's address to n8n, so rate limits count each visitor separately.

Configure your reverse proxy to:

* Send requests for `*.apps.example.net` to n8n, on the same port as the editor.
* Pass the original `Host` header, or set `X-Forwarded-Host`.
* Not buffer streamed responses. Agent replies in apps stream as server-sent events. n8n sends `X-Accel-Buffering: no`, which turns off buffering in nginx. For other proxies, check how to turn off response buffering.

Then set `N8N_PROXY_HOPS` to the number of proxies in front of n8n. With one reverse proxy, set it to `1`. n8n then trusts `X-Forwarded-Host` and the client address from `X-Forwarded-For`. App rate limits count requests for each client address, so without this setting, all visitors share the proxy's address and its limits.

Example nginx server block:

```nginx
server {
	listen 443 ssl;
	server_name *.apps.example.net;

	ssl_certificate /etc/letsencrypt/live/apps.example.net/fullchain.pem;
	ssl_certificate_key /etc/letsencrypt/live/apps.example.net/privkey.pem;
	ssl_protocols TLSv1.2 TLSv1.3;

	location / {
		# Send app requests to n8n, on the same port as the editor
		proxy_pass http://localhost:5678;
		proxy_http_version 1.1;

		# Pass on information about the original request. n8n uses the host to decide which app to serve.
		proxy_set_header Host $host;
		proxy_set_header X-Forwarded-Host $host;
		proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
		proxy_set_header X-Forwarded-Proto $scheme;
	}
}
```

Refer to [Configure n8n webhooks with reverse proxy](basic-configuration/configuration-examples/configure-webhook-urls-with-reverse-proxy.md) for the rest of a reverse proxy setup for n8n.

### Serve apps without a reverse proxy

n8n can serve HTTPS itself with `N8N_SSL_CERT` and `N8N_SSL_KEY`. Refer to [Set up SSL](security/set-up-ssl.md). For apps:

* The certificate must cover both your n8n host and `*.apps.example.net`.
* n8n must listen on port 443. Otherwise, app addresses include the port, for example `https://sales.apps.example.net:5678`, and `N8N_APPS_BASE_URL` must include it too.
* You renew the certificate yourself and restart n8n after each renewal.
* Don't set `N8N_PROXY_HOPS`.

## Try apps locally

For development and testing, you can run apps on your own computer without DNS or certificates. Browsers send every `*.localhost` address to your own computer, so n8n can run at `n8n.localhost` and apps at addresses such as `http://sales.apps.localhost:5678`.

This works with the [one-line setup command](../install-options/one-line-setup.md) and the [Docker Compose guide](../install-options/install-using-docker-compose.md), which run the sandbox services that n8n Assistant needs.

1. Add these variables to your `.env` file. The one-line setup command already sets the sandbox variables, so skip them if your `.env` has them:

   ```bash
   # Address of your n8n instance
   N8N_WEBHOOK_URL=http://n8n.localhost:5678

   # Turn on the bundled sandbox that n8n uses to build apps
   N8N_INSTANCE_AI_SANDBOX_ENABLED=true
   N8N_SANDBOX_SERVICE_URL=http://sandbox-api:8080

   # Load the apps module and set the parent URL for app subdomains
   N8N_ENABLED_MODULES=apps
   N8N_APPS_BASE_URL=http://apps.localhost:5678
   ```

2. Restart n8n.
3. Open n8n at `http://n8n.localhost:5678`, not `http://localhost:5678`. n8n sends you to its own address when you sign in to an app, so using the editor at a different address means signing in twice.
4. [Check that apps work](#step-5-check-that-apps-work), using `http://<namespace>.apps.localhost:5678` as the app address.

Use the same port as the n8n editor. This setup uses HTTP, so it isn't for production.

## Where n8n stores apps

n8n stores app source code and built app files in the same place as execution data, set by `N8N_EXECUTION_DATA_STORAGE_MODE`:

| Mode | Where app files go |
| --- | --- |
| `database` (default) | The n8n database |
| `filesystem` | The n8n storage folder |
| `s3` | Your S3 bucket, under `apps/artifacts/` |
| `azure` | Your Azure Blob Storage container, under `apps/artifacts/` |

If the mode is `s3` or `azure` and n8n can't connect to the storage, n8n doesn't start. Refer to [External data storage environment variables](basic-configuration/use-environment-variables/external-data-storage.md) to configure S3 or Azure.

By default, apps can use up to 1 GB of storage across the instance. n8n keeps the 20 most recent versions and five built bundles of each app, plus any still in use. Change these limits with the variables in [Apps environment variables](basic-configuration/use-environment-variables/apps.md).

## Sandbox requirements for app builds

n8n builds each app in the sandbox that n8n Assistant uses, with the n8n sandbox service or Daytona. Refer to [Set up n8n Assistant](set-up-n8n-assistant.md#pick-your-setup) to choose and set up the sandbox.

App builds also need:

* The sandbox turned on, with `N8N_INSTANCE_AI_SANDBOX_ENABLED` set to `true`. If the variable isn't set, you can turn the sandbox on in **Instance settings** > **Assistant** instead. When the variable is set, it overrides that setting.
* Node.js 22.12 or later and npm 10 or later in the sandbox image. The standard sandbox images include them.
* Access from the sandbox to an npm registry. Each build installs the app's dependencies with `npm ci`. For air-gapped setups, give the sandbox access to an internal npm registry mirror.

A build can take up to 10 minutes. Change this limit with `N8N_APPS_BUILD_TIMEOUT_MS`.

## Limits and tuning

n8n limits how much load apps can put on the instance. The defaults suit most instances. The main limits are:

| Variable | Default | What it limits |
| --- | --- | --- |
| `N8N_APPS_API_MAX_CONCURRENT_RUNS` | `20` | Workflow runs that apps start and that run at the same time |
| `N8N_APPS_AGENT_MAX_CONCURRENT_TURNS` | `20` | Agent replies in progress at the same time, across all apps |
| `N8N_APPS_AGENT_TURNS_PER_VISITOR_PER_HOUR` | `100` | Messages to an agent from each person in each app, each hour |
| `N8N_APPS_API_RATE_LIMIT` | `120` | App requests from one client address each minute, for each route |

The full list, including build, storage, and sign-in limits, is in [Apps environment variables](basic-configuration/use-environment-variables/apps.md). Refer to [App limits and troubleshooting](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-apps/app-limits-and-troubleshooting) for the limits people see when they use apps.

In [queue mode](scaling/enable-queue-mode.md), n8n serves and builds apps only on main instances. In a multi-main setup, each main instance applies the limits separately. For example, with two main instances and the default settings, apps can run up to 40 workflows at the same time across the instance.

## Disable apps

To turn apps off, remove `apps` from `N8N_ENABLED_MODULES` and remove `N8N_APPS_BASE_URL`, then restart n8n. If `N8N_ENABLED_MODULES` lists other modules, keep them.

n8n stops serving apps, and the **Apps** tab disappears from projects. n8n doesn't delete apps when you disable the module.

## Troubleshooting

If apps don't appear or don't work, find what you see below and follow the fix.

### n8n doesn't start

* The log shows `Set N8N_APPS_BASE_URL before enabling the apps module.`: set `N8N_APPS_BASE_URL`, or remove `apps` from `N8N_ENABLED_MODULES`.
* The log shows `Set N8N_APPS_BASE_URL to a separate parent URL without a path, query, or fragment.`: check the URL against the rules in [How app addresses work](#how-app-addresses-work). The most common cause is a parent domain that contains your n8n host, such as `https://example.com` for n8n at `n8n.example.com`.
* `N8N_EXECUTION_DATA_STORAGE_MODE` is `s3` or `azure`, and n8n can't connect to the storage: check the storage settings in [External data storage environment variables](basic-configuration/use-environment-variables/external-data-storage.md).

### Apps don't appear in projects

* The n8n log doesn't show `The apps module is experimental.` after a restart: the `apps` module didn't load. Add `apps` to `N8N_ENABLED_MODULES`.

### Builds fail

* The app editor shows `Configure a sandbox provider to build apps.`: set up the sandbox and turn it on. Set `N8N_INSTANCE_AI_SANDBOX_ENABLED` to `true`, or, if the variable isn't set, turn the sandbox on in **Instance settings** > **Assistant**. Refer to [Set up n8n Assistant](set-up-n8n-assistant.md#pick-your-setup).
* The build error says `App builds need Node.js 22.12 or later and npm 10 or later.`: use a sandbox image with newer versions.
* The build fails while installing dependencies: check that the sandbox can reach an npm registry.
* The build times out: increase `N8N_APPS_BUILD_TIMEOUT_MS`.

### The app address doesn't load

* `dig +short <namespace>.apps.example.net` returns nothing: create the wildcard DNS record from [Create a wildcard DNS record](#step-1-create-a-wildcard-dns-record).
* The browser shows a certificate error: get a certificate for `*.apps.example.net`. A certificate for `apps.example.net` alone doesn't cover app addresses.
* You use a reverse proxy, and the app address still doesn't load: make sure the proxy forwards `*.apps.example.net` to n8n and keeps the original `Host` header.
* Your reverse proxy sets `X-Forwarded-Host` instead of keeping `Host`, and the app address doesn't load: set `N8N_PROXY_HOPS` to the number of proxies in front of n8n.

### The preview doesn't load in the editor, or sign-in loops

* `N8N_APPS_BASE_URL` uses `http://`: use `https://`. The preview runs in a frame from a different domain than the editor, and over HTTP, browsers may block the cookies that the frame needs.
* The browser console shows a Content Security Policy error: if you set a policy for the n8n editor, with `N8N_CONTENT_SECURITY_POLICY` or at your reverse proxy, let it show `https://*.apps.example.net` in a frame. For example, add `frame-src 'self' https://*.apps.example.net` to the policy.

## Related resources

* [Configure n8n](./)
* [Set up n8n Assistant](set-up-n8n-assistant.md)
* [Apps environment variables](basic-configuration/use-environment-variables/apps.md)
* [Build apps](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/build-apps)

