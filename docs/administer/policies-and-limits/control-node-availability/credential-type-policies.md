---
description: Use credential type policies to control which credential types workflows can use in an instance or a project.
status: preview
layout:
  description:
    visible: false
---

# Credential type policies

Credential type policies decide which credential types workflows can use. They work like all type policies. Refer to [Node and credential policies](./) for how rules, defaults, and instance and project policies combine.

{% hint style="info" %}
**Preview status**

Credential type policies are in Preview and may change in future releases. Avoid relying on them in production. Refer to [Understand feature availability](../../understand-feature-availability.md#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

## Credential selectors

A credential type policy selector matches credential types in one of three ways:

| Selector | Matches | Example |
|----------|---------|---------|
| `{ "kind": "name", "value": "<credential-type>" }` | One credential type, by its exact name. | `slackApi` |
| `{ "kind": "package", "value": "<package-name>" }` | Every credential type in a package. | `n8n-nodes-base` |
| `{ "kind": "extends", "value": "<credential-type>" }` | A credential type and every type built on it, at any depth. | `oAuth2Api` |

Only credential type policies accept the `extends` selector. A rule with `extends` in a node type policy is rejected.

An `extends` rule on `oAuth2Api` matches `googleOAuth2Api`, `googleSheetsOAuth2Api`, and every other credential type built on `oAuth2Api`. A `name` rule on `oAuth2Api` matches only the generic OAuth2 credential.

Rule order still decides. An `allow` rule for `googleSheetsOAuth2Api` placed before a `deny` rule with `extends` on `oAuth2Api` keeps Google Sheets credentials usable. Placed after it, the `allow` rule never matches, and the response to your `PUT` includes a `shadowed` warning.

To find a credential type's name, copy a node that uses the credential and paste it into a text editor. The key in the node's `credentials` field is the credential type name.

## Credential-only nodes

Some nodes, such as **VirusTotal**, **Sysdig**, and **Zabbix**, are built on the **HTTP Request** node with one credential type attached. You can add such a node only if both the **HTTP Request** node and its credential type are available.

To block one of these nodes, write a credential type rule for its credential type. For example, a rule on `virusTotalApi` blocks the **VirusTotal** node and leaves **HTTP Request** and **Sysdig** in place. n8n rejects a node type rule on `n8n-creds-base.*` for these nodes. Write a credential type rule instead.

## What users see when a credential type is blocked

When a credential type is blocked in a project, users in that project see:

- **Credential lists:** credentials of a blocked type show a **Restricted** label. The **Can't be used** filter lists them.
- **Canvas:** a node that uses a credential of a blocked type shows a warning icon. Hover over the icon to see why.
- **Credential pickers:** in a node's credential dropdown, credentials of a blocked type show a lock and users can't select them. Users can't create a new credential of that type from the dropdown. In the credential type picker, a blocked type shows **Restricted on this instance** or **Restricted in this project**.
- **Credential modal:** a callout at the top of the modal says that the credential type is restricted and that workflows can't use it. The callout names the reason:
  - The credential type is restricted on the instance.
  - The credential type is restricted in this project.
  - The credential type needs approval in this project. A user with the **Admin** role in the project can allow it.
- **Agent model selector:** providers whose credential types are all blocked show a restricted marker.
- **Save:** n8n refuses a workflow save that adds a blocked credential type.
- **Create a credential:** n8n refuses to create a credential of a blocked type.
- **Publish and run:** n8n refuses the action and lists each blocked credential type.

A credential also shows as restricted when a node type policy blocks every node that can use it, and the **HTTP Request** node is blocked or can't use that credential type. You can still create the credential, but workflows can't use it.

## Set a credential type policy

To set a credential type policy, use the UI for the [instance](set-a-policy-in-the-ui.md) or a [project](set-a-project-policy-in-the-ui.md), or use the [public API](set-a-policy-with-the-api.md).

## Related resources

* [Node and credential policies](./)
* [Node type policies](node-type-policies.md)
* [Set an instance policy in the UI](set-a-policy-in-the-ui.md)
* [Set a project policy in the UI](set-a-project-policy-in-the-ui.md)
* [Set a policy with the API](set-a-policy-with-the-api.md)
