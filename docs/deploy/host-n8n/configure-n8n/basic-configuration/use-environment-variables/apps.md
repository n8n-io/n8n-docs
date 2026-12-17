---
title: Apps environment variables
description: >-
  Environment variables to configure n8n apps on your self-hosted n8n instance,
  including the apps domain, rate limits, builds, and storage.
status: preview
tags:
  - tag: preview
    primary: true
  - environment variables
layout:
  description:
    visible: false
---

# Apps environment variables

These environment variables configure n8n apps on a self-hosted instance. For how to set up apps, including DNS, TLS, and your reverse proxy, see [Set up apps](../../set-up-apps.md).

{% hint style="info" %}
**Feature availability**

Apps are available from n8n 3.7.0.
{% endhint %}

{% hint style="info" %}
**Preview status**

Apps are in Preview and may change in future releases. Avoid relying on them in production. Refer to [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

Limits that apply "in each main instance" count separately on each main instance in a multi-main setup. For example, with two main instances, apps can run up to 40 workflows at the same time across the instance with the default `N8N_APPS_API_MAX_CONCURRENT_RUNS`.

## Setup

| Variable | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `N8N_ENABLED_MODULES` | String | - | Must include `apps` to turn on apps. The `apps` module is off by default. |
| `N8N_APPS_BASE_URL` | String | - | Parent URL for app subdomains, for example `https://apps.example.net`. Include the scheme and an optional port. Required when the `apps` module is on. Must be separate from the n8n editor and webhook hosts. |

## Rate limits

| Variable | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `N8N_APPS_SERVE_RATE_LIMIT` | Number | `1200` | Maximum requests for app pages and assets from one client address each minute, across all apps, in each main instance. Set to `0` to turn off the limit. |
| `N8N_APPS_API_RATE_LIMIT` | Number | `120` | Maximum app requests from one client address each minute, for each route, in each main instance. App requests read and write data tables, run workflows, and send messages to agents. Set to `0` to turn off the limit. |
| `N8N_APPS_AUTH_RATE_LIMIT` | Number | `60` | Maximum app sign-in requests from one client address each minute, for each sign-in route, in each main instance. App previews in the editor also sign in through these routes. Set to `0` to turn off the limit. |

## Workflow runs and agents

| Variable | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `N8N_APPS_API_MAX_CONCURRENT_RUNS` | Number | `20` | Maximum workflow runs that apps start and that run at the same time, in each main instance. A run counts until it finishes, even after the app stops waiting for it. Requests above this limit get a "too many requests" error. Set to `0` to turn off the limit. |
| `N8N_APPS_API_RUN_WAIT_MS` | Number | `60000` | Maximum time in milliseconds an app waits for a workflow run to finish. After this time, the app gets the execution ID and checks the run later. |
| `N8N_APPS_AGENT_MAX_CONCURRENT_TURNS` | Number | `20` | Maximum agent replies in progress at the same time, across all apps and visitors, in each main instance. Requests above this limit get a "too many requests" error. Set to `0` to turn off the limit. |
| `N8N_APPS_AGENT_MAX_CONCURRENT_TURNS_PER_VISITOR` | Number | `2` | Maximum agent replies in progress at the same time for one person in one app, in each main instance. Set to `0` to turn off the limit. |
| `N8N_APPS_AGENT_TURNS_PER_VISITOR_PER_HOUR` | Number | `100` | Maximum agent messages one person can send in one app each hour, in each main instance. A new message and an answer to a question from the agent each count as one message. Set to `0` to turn off the limit. |

## Builds

| Variable | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `N8N_APPS_BUILD_TIMEOUT_MS` | Number | `600000` | Maximum time in milliseconds for one app build attempt. Increase it for apps that need more time to install dependencies or compile. |
| `N8N_APPS_BUILD_START_TIMEOUT_MS` | Number | `60000` | Maximum time in milliseconds an app version can wait to start building before n8n marks the build as failed. |
| `N8N_APPS_MAX_BUILD_ATTEMPTS` | Number | `3` | Maximum attempts for each build, including the first. n8n retries temporary sandbox and storage failures within this limit. |
| `N8N_APPS_MAX_BUILD_LOG_BYTES` | Number | `32768` | Maximum build output in bytes that n8n returns with a build error. |

## Storage and versions

| Variable | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `N8N_APPS_MAX_STORAGE_BYTES` | Number | `1073741824` | Maximum storage in bytes for app files across the instance (1 GB). Uploads in progress and files waiting for deletion count toward this limit. |
| `N8N_APPS_MAX_VERSIONS_PER_APP` | Number | `20` | Maximum versions n8n keeps for each app. n8n also keeps versions still in use, such as the published version. |
| `N8N_APPS_MAX_BUNDLES_PER_APP` | Number | `5` | Maximum built bundles n8n keeps for each app. n8n also keeps bundles still in use. |
| `N8N_APPS_MAX_ARTIFACT_SIZE_BYTES` | Number | `20971520` | Maximum compressed size in bytes of one app source snapshot or built bundle (20 MB). |
| `N8N_APPS_MAX_ARTIFACT_UNPACKED_SIZE_BYTES` | Number | `209715200` | Maximum uncompressed size in bytes of one app source snapshot or built bundle (200 MB). |
| `N8N_APPS_MAX_ARTIFACT_ENTRIES` | Number | `20000` | Maximum files and folders in one app source snapshot or built bundle. |
| `N8N_APPS_BUNDLE_CACHE_MAX_BYTES` | Number | `67108864` | Maximum memory in bytes for caching built apps, in each main instance (64 MB). n8n serves larger apps without caching them. |

n8n stores app files in the same place as execution data, set by `N8N_EXECUTION_DATA_STORAGE_MODE`. Refer to [External data storage](external-data-storage.md).

## Related resources

* [Environment variables](./)
* [Set up apps](../../set-up-apps.md)
