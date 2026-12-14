---
title: Microsoft Teams Trigger node documentation
description: >-
  Learn how to use the Microsoft Teams Trigger node in n8n. Follow technical
  documentation to integrate Microsoft Teams Trigger node into your workflows.
contentType:
  - integration
  - reference
nodeTitle: Microsoft Teams Trigger node documentation
originalFilePath: integrations/builtin/trigger-nodes/n8n-nodes-base.microsoftteamstrigger.md
originalUrl: >-
  https://docs.n8n.io/integrations/builtin/trigger-nodes/n8n-nodes-base.microsoftteamstrigger
url: >-
  https://docs.n8n.io/integrations/builtin/trigger-nodes/n8n-nodes-base.microsoftteamstrigger
layout:
  description:
    visible: false
---

# Microsoft Teams Trigger node <a href="#microsoft-teams-trigger-node" id="microsoft-teams-trigger-node"></a>

Use the Microsoft Teams Trigger node to respond to events in [Microsoft Teams](https://www.microsoft.com/en-us/microsoft-teams/group-chat-software) and integrate Microsoft Teams with other applications.

On this page, you'll find a list of events the Microsoft Teams Trigger node can respond to and links to more resources.

{% hint style="info" %}
**Credentials**

Refer to the [Microsoft credentials documentation](../credentials/microsoft.md) for authentication information for this node. This node also supports the [Microsoft Entra Service Principal credentials](../credentials/microsoftentraserviceprincipal.md) for app-only access with no signed-in user: select **Service Principal (App-Only)** in the **Authentication** dropdown.
{% endhint %}

{% hint style="info" %}
**Government Cloud Support**

If you're using a government cloud tenant (US Government, US Government DOD, or China), make sure to select the appropriate **Microsoft Graph API Base URL** in your Microsoft credentials configuration.
{% endhint %}

## Public HTTPS URL for the webhook

Microsoft Graph sends the events to the webhook URL of your n8n instance. The URL must be a public HTTPS URL that Microsoft Graph can reach. A `localhost` URL doesn't work.

If the webhook URL doesn't start with `https://`, publishing the workflow or listening for a test event fails with this error. The details show the webhook URL of your instance:

```text
Invalid Notification URL
The webhook URL "<webhook-url>" is invalid. Microsoft Graph requires an HTTPS URL.
```

If you self-host n8n, set the public HTTPS URL in the `N8N_WEBHOOK_URL` environment variable. `N8N_WEBHOOK_URL` is available from n8n 2.30.0. On earlier versions, use `WEBHOOK_URL`. Refer to [Configure webhook URLs with reverse proxy](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/basic-configuration/configuration-examples/configure-webhook-urls-with-reverse-proxy) for more information.

## Events <a href="#events" id="events"></a>

* **New Channel**
* **New Channel Message**
* **New Chat**
* **New Chat Message**
* **New Team Member**

Each event starts the workflow only when someone creates or adds something: a channel, a message, a chat, or a team member. An edited or deleted message, a renamed channel, and a removed team member don't start the workflow.

**New Channel Message** also starts the workflow for a reply to a message in the channel.

## Watch all teams, channels, and chats

Instead of one team, channel, or chat, the trigger can watch them all. The options depend on the event:

| Option | Events | What the trigger watches |
|---|---|---|
| **Watch All Teams** | **New Channel**, **New Channel Message**, **New Team Member** | The teams that the signed-in account is a member of. For **New Channel Message**, all the channels of those teams. |
| **Watch All Channels** | **New Channel Message** | All the channels of the selected team. |
| **Watch All Chats** | **New Chat Message** | All the chats of the signed-in account. |

**Watch All Teams** and **Watch All Channels** watch the teams and channels that exist when you publish the workflow. The trigger lists them at that moment and creates one subscription for each. What the trigger misses depends on the event:

* With **Watch All Teams**, a team created after you publish the workflow isn't watched until the trigger next cleans up its subscriptions.
* For **New Channel Message**, a channel created after you publish the workflow isn't watched until the trigger next cleans up its subscriptions. This applies to **Watch All Teams** and **Watch All Channels**.
* For **New Channel**, a channel created in a watched team after you publish the workflow still starts the workflow.

To make sure the trigger watches a new team, or a new channel for **New Channel Message**, unpublish the workflow and publish it again. Refer to [One subscription for each watched resource](#one-subscription-for-each-watched-resource) for when the trigger cleans up its subscriptions.

**Watch All Chats** uses one subscription for all the chats of the signed-in account. A chat created after you publish the workflow is watched too. **New Chat** always watches all the chats of the signed-in account in the same way.

Microsoft Graph allows 10 subscriptions for the messages in all the chats of one account. Each published workflow that uses **Watch All Chats** with the same account uses one of them. **New Chat** subscriptions have their own limit of 10 for each account. Refer to the Microsoft Graph [change notifications overview](https://learn.microsoft.com/en-us/graph/change-notifications-overview) for the subscription limits.

When the account reaches the limit of 10, publishing another workflow or listening for a test event with the same account fails. To fix it, do one of these, then try again:

* For **New Chat Message**, unpublish another workflow that uses **Watch All Chats** with the same account.
* For **New Chat**, unpublish another workflow that uses **New Chat** with the same account.
* If no published workflow uses the old subscription, for example after you deleted a workflow, wait up to three days for it to expire.

**Watch All Teams** and **Watch All Channels** aren't available with the **Service Principal (App-Only)** credential. With that credential, select a team. For **New Channel Message**, also select a channel. **New Chat** and **New Chat Message** aren't available with that credential.

## Required scopes

Each event subscribes to a Microsoft Graph resource and needs one of the delegated permissions in the table, least privileged first:

| Event | Delegated permission |
|---|---|
| **New Channel** | `Channel.ReadBasic.All` |
| **New Channel Message** | `ChannelMessage.Read.All` |
| **New Chat** | `Chat.ReadBasic`, `Chat.Read`, or `Chat.ReadWrite` |
| **New Chat Message** | `Chat.Read` or `Chat.ReadWrite` |
| **New Team Member** | `TeamMember.Read.All` |

Listing teams in the node needs `Team.ReadBasic.All`, and listing channels needs `Channel.ReadBasic.All`. `ChannelMessage.Read.All` and `TeamMember.Read.All` need admin consent from a Microsoft Entra administrator. The `Team`, `Channel`, and `Chat` permissions don't.

From n8n 2.45.0, the **Teams OAuth2** credential covers every event by default: `TeamMember.Read.All` is one of its [default scopes for Microsoft Teams](../credentials/microsoft.md#default-scopes-for-microsoft-teams).

The credential's default `User.Read.All` and `Group.ReadWrite.All` scopes are higher-privileged alternatives that also cover the team list, the channel list, and the **New Channel** subscription. The credential needs no extra grant for those. `User.Read.All` and `Group.ReadWrite.All` need admin consent.

A credential connected before n8n 2.45.0 requests `TeamMember.Read.All` when you reconnect it. A Microsoft Entra administrator must consent to the scope before you reconnect, or the sign-in fails. Refer to [New scopes need a new approval](../credentials/microsoft.md#new-scopes-need-a-new-approval) in the Microsoft credentials documentation for how an administrator approves it on n8n Cloud. If the credential uses **Custom Scopes**, add the scope to **Enabled Scopes** if it isn't there, then reconnect. Before n8n 2.45.0, turn on **Custom Scopes** (available from n8n 2.6.0) in the credential, add the scope to **Enabled Scopes**, and reconnect.

With the **Microsoft OAuth2 (Graph)** credential, enter the scopes in the credential's **Scope** field. Include `openid offline_access` so the credential can refresh its tokens. For example, to use every event with the least privileged scopes:

```
openid offline_access Team.ReadBasic.All Channel.ReadBasic.All Chat.Read ChannelMessage.Read.All TeamMember.Read.All
```

The **Service Principal (App-Only)** credential uses application permissions instead. Refer to [Required application permissions by node](../credentials/microsoftentraserviceprincipal.md#required-application-permissions-by-node) in the Microsoft Entra Service Principal credentials documentation for the permission each event needs. Chat events aren't available with this credential.

## Filters

{% hint style="info" %}
**Feature availability**

Message **Filters** in the **Microsoft Teams Trigger** node are available from n8n 3.6.0. No n8n 2.x release includes them.
{% endhint %}

With the **New Channel Message** and **New Chat Message** events, you can use **Filters** to start the workflow only for some messages. Select **Add Filter** and choose one or more filters. All filters are off by default.

| Filter | Description |
|---|---|
| **Keyword** | Only trigger when the message text or subject contains this text. The match ignores case. |
| **Mentions Me** | Only trigger when the message mentions you by name. Needs the **Teams OAuth2** or **Microsoft OAuth2 (Graph)** credential with the `User.Read` permission. Doesn't work with the **Service Principal (App-Only)** credential. |
| **Skip Bot Messages** | Skip messages that a bot or app sent. Doesn't skip system messages, which have no sender. |
| **Skip System Messages** | Skip system messages, for example the message that Teams posts when someone adds a member. |

A message must pass every filter that you turn on. A message that a filter skips starts no execution. The filters don't change the fields of the output items.

### Keyword filter

The **Keyword** match ignores case. A run of spaces, line breaks, or no-break spaces counts as one space. The node checks the subject and the body of the message one at a time, so a keyword doesn't match text that starts in the subject and ends in the body.

For a message body in HTML, the node matches the text that you see in Teams:

* It matches the text of a link, but not the link target.
* It ignores images.
* It matches the alt text of an emoji.
* In a reply that quotes another message, it ignores the quoted message and matches only the new text.

The node doesn't check attachments, so a keyword doesn't match the text of an adaptive card.

If **Keyword** has an expression that resolves to empty text, for example a variable with no value, the execution fails with this error:

```text
The Keyword filter did not resolve to text
```

Set **Keyword** to text that isn't empty, or remove the filter.

### Mentions Me filter

**Mentions Me** counts only mentions of the signed-in user of the credential by name. `@channel`, `@team`, and tag mentions don't count, even if they include you.

To find the signed-in user, the node reads it from Microsoft Graph. This needs the `User.Read` delegated permission:

* The default `User.Read.All` scope of the **Teams OAuth2** credential covers it. If the credential uses **Custom Scopes**, keep that scope in **Enabled Scopes** or add the permission there, then reconnect the credential.
* With the **Microsoft OAuth2 (Graph)** credential, add the permission to the **Scope** field and reconnect the credential.

The **Service Principal (App-Only)** credential has no signed-in user. If you turn on **Mentions Me** with this credential, publishing the workflow or listening for a test event fails with this error:

```text
Mentions Me needs a delegated credential
```

Remove the **Mentions Me** filter, or use the **Teams OAuth2** or **Microsoft OAuth2 (Graph)** credential.

### Microsoft Graph reads for filters

Microsoft Graph sends notifications in batches, called deliveries. One delivery can carry more than one notification. A notification contains only IDs, so with one or more filters on, the node reads each message from Microsoft Graph to apply the filters. With **Mentions Me** on, the node also reads the signed-in user once for each delivery. With all filters off, the node sends no extra requests.

The message read needs the same permission as the event, as listed in [Required scopes](#required-scopes).

### Filter errors and retries

If Microsoft Graph refuses a read with a 403 error, the node reports one of these errors:

* `Microsoft Teams Trigger could not read the message`, when the node can't read a message.
* `Microsoft Teams Trigger could not read the signed-in user`, when **Mentions Me** can't read the signed-in user.

The error description names the permission to grant to the credential: `ChannelMessage.Read.All` for a channel message, `Chat.Read` for a chat message, or `User.Read` for the signed-in user. A rejected or revoked credential also gives an error, with its own error text.

The result depends on the other messages in the same delivery:

* If no message in the delivery passes the filters, the execution fails with the error. This is always the case when **Mentions Me** can't read the signed-in user.
* If one or more messages pass the filters, the workflow runs with those messages and the execution doesn't fail. The instance log shows the error as a warning.

If the message no longer exists when the node reads it, the node skips it.

If Microsoft Graph throttles a read, or the read fails with a server error (5xx), a timeout, or a network error, the node waits and tries the read once more. If the read still fails, the node skips the message. The instance log shows one of these warnings:

* `Microsoft Teams Trigger: failed to read message, notification skipped`
* `Microsoft Teams Trigger: Graph asked to wait, notifications skipped without a read`, when Microsoft Graph asks for a long wait. The node then also skips the next messages of the delivery without reading them.

If **Mentions Me** can't read the signed-in user for a reason other than a refused permission, the node skips all messages in the delivery. The instance log shows `Microsoft Teams Trigger: could not read the signed-in user, Mentions Me notifications skipped`.

Microsoft Graph doesn't send a skipped notification again, so a skipped message never starts the workflow.

## Output

{% hint style="info" %}
**Feature availability**

The `changeType`, `resource`, and parsed ID fields in the **Microsoft Teams Trigger** node are available from n8n 3.4.1. No n8n 2.x release includes them.
{% endhint %}

The **Microsoft Teams Trigger** node outputs one item for each change notification from Microsoft Graph. Each item has the fields of the notification's `resourceData`, plus these fields:

| Field | Description |
|---|---|
| `changeType` | The change that Microsoft Graph reports, for example `created`. |
| `resource` | The Microsoft Graph path of the resource that changed, for example `teams('<team-id>')/channels('<channel-id>')/messages('<message-id>')`. |
| ID fields | The IDs that the trigger reads from `resource`. The table in [IDs parsed from the resource path](#ids-parsed-from-the-resource-path) lists them. |

If `resourceData` already has a field with the same name as one of these fields, the item keeps the `resourceData` value.

### IDs parsed from the resource path

The **Microsoft Teams Trigger** node reads the IDs in the `resource` path of each notification and adds them to the item. The fields depend on the segments in the path. The table lists the segment names and leaves out the IDs. For example, `chats/messages` stands for `chats('<chat-id>')/messages('<message-id>')`.

| Segments in resource | Event | ID fields |
|---|---|---|
| `chats` | **New Chat** | `chatId` |
| `chats/messages` | **New Chat Message** | `chatId`, `messageId` |
| `teams/channels` | **New Channel** | `teamId`, `channelId` |
| `teams/channels/messages` | **New Channel Message** | `teamId`, `channelId`, `messageId` |
| `teams/channels/messages/replies` | **New Channel Message**, for a reply | `teamId`, `channelId`, `parentMessageId`, `messageId` |
| `teams/members` | **New Team Member** | `teamId` |

For a reply in a channel, `messageId` is the ID of the reply and `parentMessageId` is the ID of the message it replies to. For example, a reply gives an item like this:

```json
{
	"changeType": "created",
	"resource": "teams('<team-id>')/channels('<channel-id>')/messages('<parent-message-id>')/replies('<message-id>')",
	"teamId": "<team-id>",
	"channelId": "<channel-id>",
	"parentMessageId": "<parent-message-id>",
	"messageId": "<message-id>"
}
```

The item also has the fields of `resourceData`, which the example leaves out. If `resource` has another path, the item has no ID fields, but it still has `resource`.

### Read the message text

The item from **New Channel Message** or **New Chat Message** doesn't contain the text of the message. To read the message, add a [**Microsoft Teams**](../app-nodes/n8n-nodes-base.microsoftteams.md) node after the trigger and use the ID fields of the item. The ID fields are available from n8n 3.4.1. No n8n 2.x release includes them. For **Team**, **Channel**, and **Chat**, select **By ID** and enter an expression, for example `{{ $json.teamId }}`.

| Message | Resource and operation | Parameters |
|---|---|---|
| A message in a channel | **Channel Message** > **Get** | **Team**: `teamId`, **Channel**: `channelId`, **Message ID**: `messageId` |
| A message in a chat | **Chat Message** > **Get** | **Chat**: `chatId`, **Message ID**: `messageId` |
| A reply in a channel | **Channel Message** > **Get Many Replies** | **Team**: `teamId`, **Channel**: `channelId`, **Message ID**: `parentMessageId` |

The **Microsoft Teams** node outputs the message with its text in `body.content`. **Get Many Replies** outputs one item for each reply to the message. It returns 100 replies by default, so turn on **Return All** to make sure the output includes the reply. The reply that started the workflow is the item with the `id` that matches the `messageId` of the trigger item.

To answer in the same thread, use **Channel Message** > **Reply**. For a reply item, set **Message ID** to `parentMessageId`. For a message that isn't a reply, set **Message ID** to `messageId`. **Reply** needs an OAuth2 credential. It isn't available with the **Service Principal (App-Only)** credential.

### New output fields after an upgrade

From n8n 3.4.1, a published workflow with a **Microsoft Teams Trigger** node gets the `changeType`, `resource`, and parsed ID fields in each item, even if you published it before the upgrade. The node has no setting to turn them off. The new fields reach every node that reads all the fields of the item.

A **Postgres** node with the **Insert**, **Insert or Update**, or **Update** operation and **Mapping Column Mode** set to **Map Automatically** fails if the table has no `changeType` column. In node versions 2 and 2.1, the setting is **Data Mode** set to **Auto-Map Input Data to Columns**. The node shows this error:

```
Column 'changeType' does not exist in selected table
```

To fix the error, set **Mapping Column Mode** to **Map Each Column Manually**, or remove the new fields before the **Postgres** node.

A **Google Sheets** node with the **Append Row**, **Append or Update Row**, or **Update Row** operation and **Mapping Column Mode** set to **Map Automatically** doesn't fail. With the default **Handling extra fields in input** option, **Insert in New Column(s)**, it adds the new fields to the sheet as new columns. To keep the columns of the sheet as they are, select **Add option** > **Handling extra fields in input** and set it to **Ignore Them**, or remove the new fields before the **Google Sheets** node.

To remove the new fields, add an [**Edit Fields (Set)**](../core-nodes/n8n-nodes-base.set.md) node before the node that reads them:

1. Turn on **Include Other Input Fields**.
2. Set **Input Fields to Include** to **All Except**.
3. In **Fields to Exclude**, enter the fields to remove as a comma-separated list. To remove all the new fields, enter `changeType, resource, chatId, teamId, channelId, parentMessageId, messageId`.

## Subscription renewal

{% hint style="info" %}
**Feature availability**

Automatic subscription renewal in the Microsoft Teams Trigger node is available from n8n 2.45.1.
{% endhint %}

When you publish a workflow, the Microsoft Teams Trigger node creates a Microsoft Graph change notification subscription for each resource it watches. Microsoft Graph expires Teams subscriptions after three days. The trigger renews a subscription when Microsoft Graph sends a lifecycle notification for it, so a published workflow keeps receiving events with no action from you.

Before n8n 2.45.1, the trigger doesn't renew its subscriptions, so it stops receiving events about three days after you publish the workflow. On those versions, [unpublish the workflow](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/understand-workflows/save-and-publish-workflows#how-to-unpublish-a-workflow) and publish it again. The trigger then receives new events for about three more days.

After you upgrade, the trigger also renews subscriptions that earlier n8n versions created, as long as they haven't expired. If the workflow stopped receiving events before the upgrade, unpublish it and publish it again. If you built a scheduled workflow that renews the subscriptions or republishes the trigger workflow, unpublish the trigger workflow and publish it again after you upgrade. Then you can unpublish that scheduled workflow.

From n8n 2.45.1, lifecycle notifications (`reauthorizationRequired` and `subscriptionRemoved`) no longer reach the workflow as items. Before n8n 2.45.1, every lifecycle notification starts an execution. If your workflow filters them out with an [If](../core-nodes/n8n-nodes-base.if.md) node on `lifecycleEvent`, you can remove that branch after you upgrade.

Renewal works only while your n8n instance is reachable. If a subscription expires while n8n is down or unreachable, the trigger stops receiving events. Unpublish the workflow and publish it again to re-create the subscription.

The trigger doesn't renew subscriptions for a workflow that has no stored subscription secret, for example after a loss of its static data or a workflow import. The subscriptions expire and the trigger stops receiving events. The instance log shows `Microsoft Teams Trigger: skipped lifecycle notifications: no stored secret, republish the workflow`. To fix it, unpublish the workflow and publish it again.

Renewal can also fail for other reasons, for example a Microsoft Graph rate limit, an expired refresh token, or revoked consent. The trigger doesn't retry, and the workflow shows no failed execution. The instance log shows one of these lines:

* `Microsoft Teams Trigger: failed to renew subscription`
* `Microsoft Teams Trigger: failed to re-create subscription` (from n8n 2.47.0 and n8n 3.1.0, `Microsoft Teams Trigger: failed to create subscription`)
* `Microsoft Teams Trigger: failed to list subscriptions or resolve resources, skipped re-create`

If no renewal succeeds before the subscription expires, the trigger stops receiving events. If the trigger fails to re-create a subscription, it has already stopped receiving events for that resource.

For an expired refresh token, reconnect the credential. For revoked consent, a Microsoft Entra administrator must grant consent again before you reconnect an OAuth2 credential. If you connected the credential before n8n 2.45.0, the reconnect also requests `TeamMember.Read.All`, which needs admin consent, as described in [Required scopes](#required-scopes). Then unpublish the workflow and publish it again to re-create the subscription.

With the default log settings, these log lines don't include the workflow ID or the error message. If you self-host n8n, set `N8N_LOG_FORMAT` to `json` to include them. Refer to [Logs environment variables](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/basic-configuration/use-environment-variables/logs) for more information.

If the trigger stops receiving events and you can't find one of these log lines, unpublish the workflow and publish it again.

### One subscription for each watched resource

{% hint style="info" %}
**Feature availability**

Subscription cleanup in the Microsoft Teams Trigger node is available from n8n 2.47.0 and n8n 3.1.0. n8n 3.0.x doesn't include it.
{% endhint %}

From n8n 2.47.0 and n8n 3.1.0, the Microsoft Teams Trigger node keeps one Microsoft Graph subscription for each resource it watches, for example a team or a channel. It also removes the subscriptions it doesn't need:

* When you publish the workflow, the trigger keeps or creates one subscription for each resource. It removes every other subscription it left behind for the workflow, for example leftovers of a failed publish or duplicates.
* When you unpublish the workflow, the trigger removes all its subscriptions.
* When a renewal finds a problem, the trigger cleans up its subscriptions too. A problem is a subscription that Microsoft Graph removed, a subscription that the trigger doesn't know, or a failed renewal.

Before n8n 2.47.0, and in n8n 3.0.x, unpublishing the workflow can leave subscriptions behind. A leftover subscription can cause the [Microsoft Graph subscription limit error](#microsoft-graph-subscription-limit-error).

With **Watch All Teams** or **Watch All Channels** turned on, the trigger subscribes to teams and channels created after you publish the workflow only when it cleans up its subscriptions. A renewal that finds no problem doesn't add new teams or channels. To make sure the trigger watches a new team or channel, unpublish the workflow and publish it again.

### Microsoft Graph subscription limit error

Microsoft Graph limits some kinds of subscription to one for each Microsoft account. For example, it allows one **New Channel** subscription for each team. With the **Service Principal (App-Only)** credential, the limit applies to each app registration instead.

Microsoft's quota table gives this limit for each app and team. Microsoft Graph applies it to the signed-in account for a subscription made with an OAuth2 credential, and its error message names that account.

From n8n 2.47.0 and n8n 3.1.0, a publish or a test listen that goes over this limit fails with one of these errors:

* With an OAuth2 credential: `Microsoft Graph allows only one subscription of this kind per Microsoft account`
* With the **Service Principal (App-Only)** credential: `Microsoft Graph allows only one subscription of this kind per app registration`

The cause is another workflow or n8n instance that watches the same team, channel, or chat with the same Microsoft account or app registration. A subscription left behind, for example by a deleted workflow, also counts. When you listen for a test event, the published version of the same workflow counts too.

To fix the error, do one of these, then try again:

* Unpublish the other workflow that watches the same team, channel, or chat with the same Microsoft account or app registration. If the error appears when you listen for a test event, unpublish the same workflow.
* If no published workflow uses the old subscription, wait up to three days for it to expire. A published workflow renews its subscription, so waiting doesn't help while one still watches the team.
* Use a separate credential connected with a different Microsoft account. With the **Service Principal (App-Only)** credential, use a separate credential with a different app registration.

Before n8n 2.47.0, and in n8n 3.0.x, the publish fails with the Microsoft Graph error text, which contains `has reached its limit of '1'`. With the **Service Principal (App-Only)** credential, it fails with a missing permission message instead.

### When to unpublish and publish the workflow again

From n8n 2.47.0 and n8n 3.1.0, the Microsoft Teams Trigger node cleans up its own subscriptions. You still need to [unpublish the workflow](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/understand-workflows/save-and-publish-workflows#how-to-unpublish-a-workflow) and publish it again once in cases such as these:

**The trigger receives no events after you upgrade.** A workflow that you published before n8n 2.47.0, or in n8n 3.0.x, can keep a subscription that the trigger can't use. The trigger doesn't replace that subscription by itself. When the subscription expires, the trigger still receives no events. To fix it, unpublish the workflow and publish it again. From n8n 2.50.0 and n8n 3.4.0, if you self-host n8n and set `N8N_USE_WORKFLOW_PUBLICATION_SERVICE` to `false`, restarting n8n replaces the subscription instead. n8n 3.0.x to 3.3.x don't include this behavior. The publication service is on by default.

**You reconnected the credential with a different Microsoft account.** If you reconnect the credential with a different Microsoft account and don't change the trigger node, the workflow keeps receiving events from the previous account's subscriptions until they expire, up to three days later. After you unpublish the workflow and publish it again, the trigger ignores events from those subscriptions.

## Related resources <a href="#related-resources" id="related-resources"></a>

n8n provides an app node for Microsoft Teams. Refer to the [Microsoft Teams node documentation](../app-nodes/n8n-nodes-base.microsoftteams.md) for more information.


View [example workflows and related content](https://n8n.io/integrations/microsoft-teams-trigger/) on n8n's website.


Refer to the [Microsoft Teams documentation](https://learn.microsoft.com/en-us/graph/api/resources/teams-api-overview?view=graph-rest-1.0) for details about their API.

## Common issues

Here are some common errors and issues with the Microsoft Teams Trigger node and steps to resolve or troubleshoot them.

### Some messages don't start the workflow in a busy channel or chat

In a busy channel or chat, Microsoft Graph can send the notifications for several messages in one request. Before n8n 2.48.5, and in n8n 3.0.x to 3.2.x, only the first of these messages starts the workflow.

The fix is available from n8n 2.48.5, n8n 2.49.0, and n8n 3.3.0. To fix the issue, upgrade n8n.

### Other issues with subscriptions

If publishing the workflow fails because of a Microsoft Graph subscription limit, refer to [Microsoft Graph subscription limit error](#microsoft-graph-subscription-limit-error).

If the trigger receives no events, refer to [When to unpublish and publish the workflow again](#when-to-unpublish-and-publish-the-workflow-again).
