---
title: Security environment variables
description: >-
  Configure authentication and environment variable access in self-hosted n8n
  instance.
contentType: reference
tags:
  - environment variables
hide:
  - toc
  - tags
nodeTitle: Security
originalFilePath: hosting/configuration/environment-variables/security.md
originalUrl: 'https://docs.n8n.io/hosting/configuration/environment-variables/security'
url: >-
  https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/use-environment-variables/security
layout:
  description:
    visible: false
---

# Security environment variables <a href="#security-environment-variables" id="security-environment-variables"></a>

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/ASsLuMLGKMy2O0q7awMF/" %}

| Variable | Type  | Default  | Description |
| :------- | :---- | :------- | :---------- |
| `N8N_BLOCK_ENV_ACCESS_IN_NODE` | Boolean | `true` | Whether to block users from accessing environment variables in expressions and the Code node (true) or allow it (false). n8n only allows access when you set this to the exact string `false`. |
| `N8N_BLOCK_FILE_ACCESS_TO_N8N_FILES` | Boolean | `true` | Set to `true` to block access to all files in the `.n8n` directory and user defined configuration files. |
| `N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS` | Boolean | `true` | Starting in n8n 2.0, n8n tries to set the settings file permissions to `0600` so only the owner can read and write the file. n8n ignores this setting on Windows. |
| `N8N_RESTRICT_FILE_ACCESS_TO` | String | `~/.n8n-files` | Starting in n8n 2.0, limits file access to the specified directories. Separate multiple directories with semicolons. |
| `N8N_SECURITY_AUDIT_DAYS_ABANDONED_WORKFLOW` | Number | 90 | Number of days to consider a workflow abandoned if it's not executed. |
| `N8N_CONTENT_SECURITY_POLICY` | String | `script-src <nonce> 'strict-dynamic' 'unsafe-eval'; object-src 'none'; base-uri 'none'` | The [Content-Security-Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/CSP) n8n serves on its own pages. Accepts a policy string, for example `frame-ancestors http://localhost:3000`, or a [helmet.js](https://helmetjs.github.io/#content-security-policy) directives object. Write `<nonce>` where n8n inserts the per-request nonce. Set to `default` for n8n's policy, or `{}` for no header. Before n8n 3.0, the default is no policy, so n8n doesn't send the header. |
| `N8N_CONTENT_SECURITY_POLICY_REPORT_ONLY` | String |  | The policy n8n serves as `Content-Security-Policy-Report-Only`, in the same formats as `N8N_CONTENT_SECURITY_POLICY`. The browser reports violations but doesn't block them, so use it to try a policy before enforcing it. Before n8n 3.0, the default is the policy that `N8N_CONTENT_SECURITY_POLICY` uses from n8n 3.0. Set it to `""` or `{}` to turn off the report-only header. From n8n 3.0, to report without enforcing, also set `N8N_CONTENT_SECURITY_POLICY` to `{}`. |
| `N8N_SECURE_COOKIE` | Boolean | `true` | Ensures that cookies are only sent over HTTPS, enhancing security.|
| `N8N_SAMESITE_COOKIE` | Enum string: `strict`, `lax`, `none` | `lax` | Controls cross-site cookie behavior ([learn more](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Set-Cookie/SameSite)):<ul><li>`strict`: Sent only for first-party requests.</li><li>`lax` (default): Sent with top-level navigation requests.</li><li>`none`: Sent in all contexts (requires HTTPS).</li></ul> |
| `N8N_INSECURE_DISABLE_FORM_HTML_SANDBOX` | Boolean | `false` | Whether to remove the `sandbox` directive from the Content Security Policy (CSP) on form pages. Only for forms on a separate hostname from the editor. Available from n8n 2.15.0. Refer to [Configure webhook URLs with reverse proxy](../configuration-examples/configure-webhook-urls-with-reverse-proxy.md#when-its-safe-to-disable-the-form-sandbox) for full details and safety conditions. |
| `N8N_GIT_NODE_DISABLE_BARE_REPOS` | Boolean | `false` | Set to `true` to prevent the [Git node](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/core-nodes/n8n-nodes-base.git) from working with bare repositories, enhancing security. |
| `N8N_GIT_NODE_ENABLE_HOOKS` | Boolean | `false` | Set to `true` to allow the [Git node](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/builtin/core-nodes/n8n-nodes-base.git) to execute Git hooks. |
| `N8N_POSTMESSAGE_ALLOWED_ORIGINS` | String |  | Origins allowed to exchange `postMessage` commands with the editor when it's embedded in another page. Only relevant when embedding the editor is possible, for example when running with `N8N_PREVIEW_MODE=true`. Provide multiple origins as a comma-separated list, for example `https://n8n.io,https://app.example.com`. When empty (the default), the editor accepts messages from any origin. |

## Security policy using environment variables <a href="#security-policy-using-environment-variables" id="security-policy-using-environment-variables"></a>

Set `N8N_SECURITY_POLICY_MANAGED_BY_ENV` to `true` to manage the security policy from environment variables. See [Manage instance settings using environment variables](../../manage-settings-using-environment-variables.md) for how the activation pattern works.

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/xVIddGVtWAPFZlRYTrwL/" %}

## Related resources

* [Environment variables](./)
