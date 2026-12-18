---
description: Use node type policies and credential type policies to control which nodes and credential types users can use in an instance or a project.
status: preview
tags:
  - tag: preview
    primary: true
layout:
  description:
    visible: false
---

# Node and credential policies

Type policies are rules that decide which nodes and which credential types users can use, for the whole instance or for one project.

There are two kinds of policy:

- **Node type policies** control which nodes users can add, publish, and run.
- **Credential type policies** control which credential types workflows can use.

{% hint style="info" %}
**Preview status**

Node type policies and credential type policies are in Preview and may change in future releases. Avoid relying on them in production. Refer to [Understand feature availability](../../understand-feature-availability.md#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

{% hint style="info" %}
**Feature availability**

Type policies are available on:

- **n8n Cloud:** Enterprise
- **Self-hosted:** Enterprise

Node type policies and credential type policies are available from n8n 2.45.0. The restrictions that builders see in the editor are available from n8n 2.50.0 on 2.x and from n8n 3.4.0 on 3.x. The **Node and credential policies** settings page is available from n8n 2.50.0 on 2.x and from n8n 3.4.0 on 3.x. The project policy pages are available from n8n 3.7.0. n8n 3.4.1 to 3.5 have an earlier version of them, with fewer features. In n8n 3.6, set project policies with the API.
{% endhint %}

An instance owner or admin sets the instance policy, and can give a team project its own policy that restricts types further or allows types set to **Projects decide**. They can do both in the UI or with the [public API](set-a-policy-with-the-api.md). For the UI, refer to [Set an instance policy in the UI](set-a-policy-in-the-ui.md) and [Set a project policy in the UI](set-a-project-policy-in-the-ui.md). A user with the **Admin** role in a project can set that project's policy with the public API.

## In this section

* [Node type policies](node-type-policies.md): the node selectors, and what users see when a node is blocked.
* [Credential type policies](credential-type-policies.md): the credential selectors, including `extends`, and what users see when a credential type is blocked.
* [Set an instance policy in the UI](set-a-policy-in-the-ui.md): allow or restrict nodes and credential types for the instance.
* [Set a project policy in the UI](set-a-project-policy-in-the-ui.md): give a team project its own policy, restrict or allow types for that project, and delete the policy.
* [Set a policy with the API](set-a-policy-with-the-api.md): set instance and project policies, with examples.

## How type policies work

A policy has a list of rules and a default action. Both kinds of policy work in the same way. They differ in what a rule matches. Refer to [Node type policies](node-type-policies.md) and [Credential type policies](credential-type-policies.md) for the selectors of each kind.

Each rule has:

- `id`: a name for the rule, unique in the policy. n8n reports this ID when the rule blocks a node or a credential type.
- `action`: `allow`, `deny`, or `delegate`. Only the instance policy accepts `delegate`.
- `selector`: the nodes or credential types the rule matches.

n8n checks the rules in order and uses the first rule that matches. If no rule matches, n8n uses the policy's `defaultAction`.

### How instance and project policies combine

n8n evaluates the instance policy first, then the project policy:

| Instance verdict | In the UI | Result |
|------------------|-----------|--------|
| `deny` | **Restricted** | The node or credential type is blocked. A project can't allow it again. |
| `allow` | **Allowed** | The project policy decides. A project can only restrict further. |
| `delegate` | **Projects decide** | The node or credential type is blocked unless the project has an explicit `allow` rule for it. The project's `defaultAction` doesn't count. |

Use `delegate` for nodes or credential types you want blocked by default but that a project policy can turn on for that project. An instance owner or admin can turn the type on in the UI, and a user with the **Admin** role in the project can turn it on with the API. Only the instance policy accepts `delegate`.

A personal project always follows the instance policy. You can't set a policy for a personal project.

Without any policy, every node and every credential type is available.

Use a policy to block nodes per project and keep them installed. On self-hosted instances, use [`NODES_EXCLUDE`](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/security/block-specific-nodes) to remove nodes from the whole instance.

### Node and credential type policies are independent

n8n checks a node type policy and a credential type policy separately. If either one blocks something in a workflow, n8n blocks the workflow. A rule in one policy never allows what a rule in the other policy blocks.

For example, a credential type policy that blocks `slackApi` has these effects:

- The **Slack** node can't use a `slackApi` credential.
- An **HTTP Request** node that uses the same `slackApi` credential can't use it either.

A node type policy that blocks only the **Slack** node doesn't have the second effect. The **HTTP Request** node can still use the credential. To stop every use of a credential type, block the credential type.

## Where n8n checks type policies

n8n checks node types and credential types at these points:

| Point | Node type policy | Credential type policy |
|-------|------------------|------------------------|
| Save a workflow | Refused if the save adds a blocked node type. | Refused if the save adds a blocked credential type. |
| Publish a workflow | Refused if the workflow has a blocked node type. | Refused if a node uses a blocked credential type. |
| Run a workflow, including from a trigger or as a sub-workflow | Refused. n8n records a failed execution. | Refused. n8n records a failed execution. |
| Move a workflow to another project | Allowed. n8n warns you first. If the workflow is published and the target project blocks one of its node types, n8n unpublishes it. | Allowed. n8n warns you first. If the workflow is published and the target project blocks one of its credential types, n8n unpublishes it. |
| Import a workflow | Checked against the project that receives it. | Checked against the project that receives it. |
| Create a credential | Not checked. | Refused if the type is blocked. |
| Change the type of a credential | Not checked. | Refused if the new type is blocked. |
| Move a credential to another project | Not checked. | Allowed. n8n warns you first. Workflows in the target project can't use the credential if that project blocks its type. |
| Delete a user or a project and transfer their work | Refused if the target project blocks a node type that a transferred workflow uses. | Refused if the target project blocks the type of a transferred credential, or a credential type that a transferred workflow uses. |
| Use a credential | Refused if the node that asks for it is blocked. | Refused if the credential's type is blocked, for any node. |

n8n checks a credential type each time something uses the credential. This includes:

- A workflow run.
- A node that loads options for a parameter, such as a dropdown.
- The credential test.
- OAuth sign-in.

A credential type policy doesn't check the node that asks for the credential. A node type policy doesn't check the type of the credential.

How n8n handles an import depends on where it comes from:

- **Editor:** after the import, n8n shows **Imported with N restricted items** and lists the blocked nodes and credential types. n8n refuses the save if it adds a blocked type to the workflow.
- **CLI import (`n8n import:workflow` and `n8n import:credentials`):** n8n skips each blocked workflow or credential and imports the rest.
- **Package import:** n8n refuses the whole package if a workflow or credential in it uses a blocked type.
- **Source control pull:** n8n skips each blocked workflow or credential and reports it in the pull result.

## Workflows and credentials that already use a blocked type

A new policy doesn't change existing workflows or credentials, but it limits what users can do with them.

For a workflow that has a blocked node or credential type:

| Action | Result |
|--------|--------|
| Open and edit | Allowed. |
| Save | Allowed, as long as the save doesn't add a new blocked node type or credential type. |
| Publish | Refused. |
| Run, including from a trigger or as a sub-workflow | Refused. n8n records the run as a failed execution. |
| Move to another project | Allowed. n8n warns you first. If the target project blocks the type, n8n unpublishes the workflow. |

Published workflows stay marked as published, but they don't run. n8n refuses each execution and records it as failed. When n8n restarts, it logs that the policy blocked the publication, and the workflow stays published. Triggers and webhooks keep working, but n8n refuses each execution that they start. A webhook caller sees the usual response of the webhook's response mode: a webhook that responds immediately returns `200`, and one that waits for the last node returns `500` with the message `Error in workflow`. To run the workflows again, allow the node or credential type, or remove it from the workflow.

To find workflows with a blocked node type, use the **Won't execute** filter in the workflows list. The filter doesn't show workflows that only use a blocked credential type.

A disabled node still counts. Users can't add a blocked node as disabled and turn it on later.

For a credential of a blocked type:

| Action | Result |
|--------|--------|
| See it in lists | Allowed. The credential shows a **Restricted** label. |
| Open it, rename it, and edit its fields | Allowed, as long as the credential type doesn't change. |
| Change its type to a blocked type | Refused. |
| Test it, or use it in a workflow | Refused. |
| Sign in with OAuth | Refused if the instance policy denies or delegates the type. Refer to the [limitation for OAuth sign-in](#limitations). |
| Move it to another project | Allowed. n8n warns you first. Workflows in the target project can't use it if that project blocks its type. |

## Ask an admin for access to a blocked type

Where n8n shows a blocked node or credential type, users can contact an admin to ask for access. n8n picks the admin from the policy that blocks the type:

- **Contact instance admin:** the instance policy blocks the type, or the workflow is in a personal project. The dialog lists instance owners and admins.
- **Contact project admin:** the project policy blocks the type, or the instance sets it to **Projects decide** and the project hasn't allowed it. The dialog lists members with the **Admin** role in the project. If the project has no such member, the dialog lists instance owners and admins instead.

The dialog shows each admin's name and email address. Select an email address to write to them with the subject already filled in. If n8n can't list anyone, the dialog tells users to ask the person who manages the project or the instance.

## Limitations

- **No wildcards:** a `name` rule matches one exact node type or credential type. For a node, it also matches the generated tool versions of that node. To match many, use a `package` rule or, for credential types, an `extends` rule.
- **Rules for types that aren't installed:** n8n saves a rule for a package, node, or credential type that isn't installed and returns a `notLoaded` warning. For example, you can block a community node before anyone installs it. n8n rejects two kinds of rule for credential-only nodes: a `package` rule on `n8n-creds-base`, and a node type `name` rule on `n8n-creds-base.<credential-type>`. Write a credential type rule instead.
- **No nodes are exempt:** if a node type policy denies by default, it also blocks nodes like **Manual Trigger** and **Sticky Note**. Add `allow` rules for every node your users need.
- **Not a data boundary:** a policy limits what workflows can do in n8n. It doesn't block the service behind a node or a credential type.
  - **Node type policy:** blocking a node doesn't block the service behind it. Users can still reach the same API with the **HTTP Request** or **Code** node.
  - **Credential type policy:** blocking a credential type stops workflows from using stored credentials of that type, also in the **HTTP Request** node. Users can still reach the same API with a token that they enter in the **HTTP Request** or **Code** node, or with a generic credential type such as header authentication.
  - On self-hosted instances, to stop n8n from loading a node at all, use [`NODES_EXCLUDE`](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/security/block-specific-nodes).
- **OAuth sign-in ignores the project policy:** n8n doesn't use the credential's project when it checks OAuth sign-in. It uses only the instance policy. A project policy that blocks an OAuth credential type doesn't stop the sign-in, but the credential still can't be used. If the instance policy delegates an OAuth credential type, sign-in fails even when the project allows the type.
- **Source control pulls:** a workflow or credential that n8n skips stays different in Git and in n8n until you allow the node or credential type, or remove it. Before you pull, the pull dialog lists these items under **Not pulled · blocked by policy**.
- **Sub-workflows:** n8n checks a sub-workflow against its own project's policy, not the policy of the workflow that calls it. The exception is a sub-workflow that you define inside a node's parameters. When you save or publish the parent workflow, n8n doesn't check the nodes of that sub-workflow. When the parent workflow runs, n8n checks them against the project of the parent workflow.
- **Checks that can't finish:** if n8n can't finish a policy check in time, it refuses the action.
- **Turning type policies off:** on self-hosted instances, the type policies module loads by default. To turn it off, add `type-availability-policies` to `N8N_DISABLED_MODULES` and restart n8n.
- **Queue mode:** turn type policies on or off the same way on the main instance and on every worker. If you turn them off only on workers, n8n still checks saves and publishes on the main instance, but it doesn't check executions on the workers.
- **License:** if the license no longer includes type policies while n8n runs, n8n stops enforcing them.

## Related resources

* [Set policies and limits](../README.md)
* [Limit workflow executions](../limit-workflow-executions.md)
* [Manage users and access](../../manage-users-and-access/README.md)
* [Understand instance roles](../../manage-users-and-access/set-permissions-and-roles-rbac/understand-instance-roles.md)
* [Set permissions and roles (RBAC)](../../manage-users-and-access/set-permissions-and-roles-rbac/README.md)
* [Verify user identity](../../manage-users-and-access/verify-user-identity/README.md)
* [Follow best practices](../../manage-users-and-access/follow-best-practices.md)
* [Organize work in projects](../../manage-users-and-access/organize-work-in-projects/README.md)
* [Block specific nodes](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/security/block-specific-nodes)
* [Node type policy endpoint reference](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/node-type-policy)
* [Credential type policy endpoint reference](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api/instance-settings/credential-type-policy)
