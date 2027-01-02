---
description: Get an access token for a service account with the OAuth client credentials grant, and use it to call the n8n API or the n8n MCP server.
status: preview
tags:
  - tag: preview
    primary: true
layout:
  description:
    visible: false
---

# Authenticate with a service account

To call n8n as a service account, exchange its client ID and client secret for an access token, then send the token as a bearer token.

{% hint style="info" %}
**Feature availability**

Service accounts are available on:

- **n8n Cloud:** All plans
- **Self-hosted:** All editions

Calls to the n8n API with a service account follow the [n8n API availability](./). The n8n API isn't available on the free trial.
{% endhint %}

{% hint style="info" %}
**Preview status**

Service accounts are in Preview and may change in future releases. Avoid relying on them in production. Refer to [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

## Before you start

You need the **Client ID** and a **Client secret** of a service account. An instance owner or admin creates them. Refer to [Create and manage service accounts](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/manage-users-and-access/service-accounts/create-and-manage-service-accounts) and [Manage client secrets](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/manage-users-and-access/service-accounts/manage-client-secrets).

The examples use `<N8N_HOST>` for your instance URL, for example `https://<name>.app.n8n.cloud` on n8n Cloud.

## Find the resource URL

Every token is valid for one target, called the resource. The token request names it with the `resource` parameter. The resource URL of the n8n API is your instance URL followed by the API path:

```
<N8N_HOST>/api/v1
```

The resource URL of the n8n MCP server is:

```
<N8N_HOST>/mcp-server/http
```

To check a resource URL, request its metadata. Put the resource path after `/.well-known/oauth-protected-resource`:

```shell
curl '<N8N_HOST>/.well-known/oauth-protected-resource/api/v1'
```

The `resource` value in the response is the value to send in the token request.

## Request an access token

Send a `POST` request to `<N8N_HOST>/oauth/token` with `grant_type=client_credentials`:

```shell
curl -X POST '<N8N_HOST>/oauth/token' \
	--data-urlencode 'grant_type=client_credentials' \
	--data-urlencode 'client_id=<CLIENT-ID>' \
	--data-urlencode 'client_secret=<CLIENT-SECRET>' \
	--data-urlencode 'resource=<N8N_HOST>/api/v1'
```

You can send the client ID and secret in an HTTP Basic `Authorization` header instead of the body. Use one method for each request.

The response contains the access token:

```json
{
	"access_token": "<ACCESS-TOKEN>",
	"token_type": "Bearer",
	"expires_in": 3600,
	"scope": "<SCOPES>"
}
```

| Parameter | Required | Description |
| --- | --- | --- |
| `grant_type` | Yes | Always `client_credentials`. |
| `client_id` | Yes | The **Client ID** of the service account. |
| `client_secret` | Yes | An active client secret of the account. |
| `resource` | Yes | The resource URL of the target. |
| `scope` | No | Space-separated scopes. Must be scopes that the target offers. Without it, the token gets all scopes that the target offers. The service account's role and project access still limit what the token can do. |

The access token is valid for one hour (`expires_in` is in seconds) and only for the resource you named. n8n doesn't issue refresh tokens. Request a new token before the old one expires.

## Call the n8n API

Send the access token in the `Authorization` header:

```shell
curl '<N8N_HOST>/api/v1/workflows' \
	-H 'accept: application/json' \
	-H 'Authorization: Bearer <ACCESS-TOKEN>'
```

Use the same endpoints as with an [API key](authentication.md). The account sees only resources in projects it belongs to, and can do only what its roles allow.

Request a token with a `scope` value from the [API scopes list](authentication.md#api-scopes) to narrow it. For example, `scope=workflow:list workflow:read` gives a read-only token for workflows.

## Connect to the n8n MCP server

Request a token with the MCP server's resource URL, then send it as the bearer token from your MCP client. Refer to [Connect to n8n MCP server](../connect-to-n8n-mcp-server.md) for client setup.

## Troubleshooting

| Response | Cause | Fix |
| --- | --- | --- |
| `401` with `invalid_client` | The client ID or secret is wrong, or the secret is revoked or expired, or the account is disabled. n8n returns the same response for each cause. | Check the values. Ask an admin to check the account and its secrets on the **Client secrets** tab. |
| `400` with `invalid_target` | The `resource` value isn't a resource of this instance. | Use the value from the resource metadata request. |
| `400` with `invalid_scope` | The `scope` value includes a scope that the resource doesn't offer. | Remove the scope, or use one from the scopes list. |
| `400` with `invalid_request` | The request is malformed, or it used both an `Authorization` header and `client_secret` in the body. | Use one client authentication method. |
| `429` | You exceeded the token endpoint rate limit. | Reuse your token until it expires. The default limit is 20 requests per 5 minutes. |
| `401` from the API | The token expired, was revoked, or is for a different resource. The account may be disabled. | Request a new token for the right resource. |
| `403` from the API | The service account lacks the role or project access for the action. | Add the account to the project, or change its role. |

## Related resources

- [n8n API](./)
- [Authentication](authentication.md)
- [Service accounts](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/manage-users-and-access/service-accounts)
- [Secure and audit service accounts](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/manage-users-and-access/service-accounts/secure-and-audit-service-accounts)
