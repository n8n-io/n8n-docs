---
description: Use the n8n public API to set node type policies and credential type policies for an instance or a project.
status: preview
layout:
  description:
    visible: false
---

# Set a policy with the API

You can set node type policies and credential type policies with the n8n public API.

{% hint style="info" %}
**Preview status**

Node type policies and credential type policies are in Preview and may change in future releases. Avoid relying on them in production. Refer to [Understand feature availability](../../understand-feature-availability.md#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

## Authentication and permissions

Send an API key in the `X-N8N-API-KEY` header. The key needs the scope for the kind of policy you change. Refer to [Create an API key](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/authentication#create-an-api-key).

| Policy | Scope | Endpoints |
|--------|-------|-----------|
| Node type policy | `nodeTypePolicy:manage` | `/api/v1/node-type-policies` |
| Credential type policy | `credentialTypePolicy:manage` | `/api/v1/credential-type-policies` |

Both kinds have the same endpoints. Replace the path prefix to switch between them.

| Endpoint | Who can call it |
|----------|-----------------|
| `GET` and `PUT /instance` | Instance owners and admins |
| `GET` and `PUT /projects/<project-id>` | Instance owners and admins, and admins of that project |
| All methods on `/policies` and `/scopes/<scope-id>/attachments` | Instance owners and admins, also for a project scope |

To find a project ID, open the project in n8n. The ID is the part of the URL after `/projects/`.

The endpoints return these errors:

- `403 Forbidden`: your license doesn't include type policies, your role can't call the endpoint, or your API key doesn't have the policy scope.
- `503 Service Unavailable`: the type policies module is turned off, or n8n started before you added the license. In the second case, restart n8n.
- `400 Bad Request`: from n8n 3.5.0, a `PUT` for a personal project. Only team projects can have a policy.

## Read, change, then write the policy

Every policy has a `version`. A `PUT` must send the version you last read. This stops two admins from overwriting each other's changes.

To change a policy:

1. Read the current policy with `GET` for the instance or a project. For credential type policies, use the [instance](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/credential-type-policy#get-credential-type-policies-instance) or [project](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/credential-type-policy#get-credential-type-policies-projects-projectid) endpoint. For node type policies, use the [instance](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy#get-node-type-policies-instance) or [project](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy#get-node-type-policies-projects-projectid) endpoint.
2. Change the `rules` or the `defaultAction`.
3. Send the whole policy back with `PUT` and the same `version`.

For example, read the instance policy for nodes with `curl` and save it in `policy.json`. Replace `<N8N_HOST>` with the address of your instance, and set the `N8N_API_KEY` environment variable to your API key:

```bash
curl -H "X-N8N-API-KEY: $N8N_API_KEY" \
  -o policy.json \
  "https://<N8N_HOST>/api/v1/node-type-policies/instance"
```

Send the changed policy back with `PUT`:

```bash
curl -X PUT \
  -H "X-N8N-API-KEY: $N8N_API_KEY" \
  -H "Content-Type: application/json" \
  -d @policy.json \
  "https://<N8N_HOST>/api/v1/node-type-policies/instance"
```

A policy that was never set returns `version: 0`, so the first `PUT` sends `0`. If someone changed the policy after you read it, n8n returns `409 Conflict`. Read the policy again and retry.

A `PUT` also returns `409 Conflict` if the scope has more than one attached policy, or if its policy is shared with another scope. In that case, update the shared policy or the scope's attachments instead. Only instance owners and admins can do this. Refer to [Share one policy across scopes](#share-one-policy-across-scopes).

A `PUT` replaces every rule in the policy. To add one rule, send the existing rules plus the new one.

The response returns the saved policy with its new `version`. It can also include `warnings`. n8n saves the rules anyway:

- `shadowed`: an earlier rule already matches everything this rule matches, so it never applies.
- `notLoaded`: the rule names a node, package, or credential type that isn't loaded on the instance, for example a node in `NODES_EXCLUDE`. The rule still applies.
- `blockedByInstance`: a project `allow` rule that changes nothing, because the instance policy denies every type that the rule matches. This warning is available from n8n 3.6.0.

The change takes effect at once on the instance that handles the request. In queue mode, the other main and worker processes normally pick it up in under a second, and always within 30 seconds.

## Example: Block nodes for the whole instance

This instance policy blocks the **Read/Write Files from Disk** node and lets users with the **Admin** role in a project turn on the **SSH** node for their own project. Send it with [`PUT /node-type-policies/instance`](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy#put-node-type-policies-instance), with the current `version`:

```json
{
	"version": 0,
	"defaultAction": "allow",
	"rules": [
		{
			"id": "block-read-write-files",
			"action": "deny",
			"selector": { "kind": "name", "value": "n8n-nodes-base.readWriteFile" }
		},
		{
			"id": "ssh-on-request",
			"action": "delegate",
			"selector": { "kind": "name", "value": "n8n-nodes-base.ssh" }
		}
	]
}
```

## Example: Turn on a delegated node in one project

The instance policy above delegates the **SSH** node. This project policy turns it on for one project. Send it with [`PUT /node-type-policies/projects/<project-id>`](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy#put-node-type-policies-projects-projectid), with the current `version`:

```json
{
	"version": 0,
	"defaultAction": "allow",
	"rules": [
		{
			"id": "allow-ssh",
			"action": "allow",
			"selector": { "kind": "name", "value": "n8n-nodes-base.ssh" }
		}
	]
}
```

The `allow` rule is necessary. The project's `defaultAction: allow` doesn't turn on a delegated node.

## Example: Block credential types for the whole instance

This instance policy blocks every OAuth2 credential type except Google Sheets, blocks the `slackApi` credential type, and lets users with the **Admin** role in a project turn on `githubApi` for their own project. Send it with [`PUT /credential-type-policies/instance`](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/credential-type-policy#put-credential-type-policies-instance), with the current `version`:

```json
{
	"version": 0,
	"defaultAction": "allow",
	"rules": [
		{
			"id": "allow-google-sheets",
			"action": "allow",
			"selector": { "kind": "name", "value": "googleSheetsOAuth2Api" }
		},
		{
			"id": "block-oauth2",
			"action": "deny",
			"selector": { "kind": "extends", "value": "oAuth2Api" }
		},
		{
			"id": "block-slack",
			"action": "deny",
			"selector": { "kind": "name", "value": "slackApi" }
		},
		{
			"id": "github-on-request",
			"action": "delegate",
			"selector": { "kind": "name", "value": "githubApi" }
		}
	]
}
```

The `allow` rule comes first. n8n uses the first rule that matches, so the `deny` rule never reaches `googleSheetsOAuth2Api`.

## Example: Turn on a delegated credential type in one project

The instance policy above delegates `githubApi`. This project policy turns it on for one project. Send it with [`PUT /credential-type-policies/projects/<project-id>`](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/credential-type-policy#put-credential-type-policies-projects-projectid), with the current `version`:

```json
{
	"version": 0,
	"defaultAction": "allow",
	"rules": [
		{
			"id": "allow-github",
			"action": "allow",
			"selector": { "kind": "name", "value": "githubApi" }
		}
	]
}
```

The `allow` rule is necessary. The project's `defaultAction: allow` doesn't turn on a delegated credential type.

## Share one policy across scopes

The `/policies` and `/scopes/<scope-id>/attachments` endpoints, under both `/node-type-policies` and `/credential-type-policies`, let instance admins reuse one set of rules in more than one project. Most setups don't need them. Only instance owners and admins can call them, also for a project scope.

A `GET` on the attachments endpoint returns the attached policies and the `version` that the `PUT` needs. The `GET` and the `PUT` both return the attachments in the order n8n evaluates them: floor attachments (`isFloor: true`) first, then by ascending `priority`. n8n checks the rules in that order and the first matching rule decides, so the rules of a floor attachment always run before the rules of a normal attachment and a normal attachment can't override them. Refer to the endpoint reference for [node type policies](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy) and [credential type policies](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/credential-type-policy) for details.

## Related resources

* [Node and credential policies](./)
* [Node type policies](node-type-policies.md)
* [Credential type policies](credential-type-policies.md)
* [Set an instance policy in the UI](set-a-policy-in-the-ui.md)
* [Set a project policy in the UI](set-a-project-policy-in-the-ui.md)
