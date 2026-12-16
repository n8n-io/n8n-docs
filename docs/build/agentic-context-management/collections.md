---
description: >-
  Create collections of files that the agents in a project can search, and add
  them to agents.
status: preview
layout:
  description:
    visible: false
tags:
  - tag: preview
    primary: true
---

# Collections

A collection is a set of files that you upload once and that the agents in a project can search and read. You manage collections in **Instance settings** > **Context** > **Collections**.

{% hint style="info" %}
**Feature availability**

Collections are available on:

* **n8n Cloud:** Starter, Pro
* **Self-hosted:** Community, Registered Community, Business

Collections aren't available on n8n Cloud Enterprise or self-hosted Enterprise yet.

Collections are available from n8n 3.7.0. n8n turns collections on step by step, so they aren't on every instance yet. On a self-hosted instance, collections need a configured sandbox. See [Turn on collections on a self-hosted instance](collections.md#turn-on-collections-on-a-self-hosted-instance).
{% endhint %}

{% hint style="info" %}
**Preview status**

Collections are in Preview and may change in future releases. Avoid relying on them in production.
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/KbKP88R2IFii1k97togq/" %}

## What collections are for

Use a collection for files that more than one agent needs, such as product documentation, policies, or price lists. When you change the contents of a collection, every agent that uses it gets the change.

Use an agent's own [knowledge base](../build-and-manage-agents/README.md#upload-knowledge) for files that only that agent needs.

Only agents use collections. n8n Assistant and MCP clients don't read them yet.

## How agents use collections

* An agent can use the collections of its own project. An agent in your personal project can use the collections in your personal project.
* An agent can use more than one collection, next to its own knowledge base.
* The agent gets the name and description of each collection when it looks through its knowledge, and uses them to pick the collection that a request needs.
* Agents search the files for matching text, not by meaning. Use the words your users use in file names and in the files.
* A change to a collection reaches every agent that uses it on the agent's next run, including published agents. You don't need to publish the agents again.
* Collections have no versions. You can't go back to an earlier state of a collection.

## Who can manage collections

A collection belongs to one project. Anyone who can edit the agents in that project can manage its collections.

| Role | What the role can do |
| ---- | -------------------- |
| Project admin, project editor | Create, edit, move, and delete the project's collections. Upload and delete files. Add collections to agents and remove them. |
| You, in your personal project | The same, for the collections in your personal project. |
| Project viewer | See the project's collections, read the files, and see which agents use each collection. |
| Instance owner, instance admin | Everything, for every collection on the instance. |

**Instance settings** > **Context** > **Collections** lists the collections of every project you can access.

## Create a collection

1. Select **Instance settings** > **Context** > **Collections**.
2. Select **Create collection**.
3. Enter a **Name** and a **Description**. Agents use the description to pick the collection that a request needs, so say what the files cover, for example `Customer support: refunds and pricing`.
4. In **Project**, choose the project whose agents need the collection. n8n preselects your personal project. To change the project later, [move the collection](collections.md#move-or-delete-a-collection).
5. Select **Create collection**. n8n opens the collection.
6. Under **Contents**, select **Upload file** and choose your files.

You can also create a collection from an agent. In the agent's **Knowledge** tab, select **Add collection**, then **Create collection**. n8n creates the collection in the agent's project, adds it to the agent, and opens it in a new browser tab, where you upload the files.

## Collection file types and limits

| Limit | Value |
| ----- | ----- |
| File types | CSV, Markdown (`.md` or `.markdown`), PDF, and TXT |
| Size of one file | 25 MB |
| Files in one upload | 10 |
| Total size of one collection | 1.5 GB |
| Collection name | 128 characters, unique in its project |
| Collection description | 512 characters, required |

The total size limit applies to each collection.

n8n stores a PDF as its text. Agents search that text, without the layout and the images of the PDF. n8n refuses a PDF that has no text to extract, such as a scan.

File names are unique in a collection. To replace a file, upload the new version on its own, then select **Replace file**. Every agent that uses the collection finds the new file. If you upload several files at once, n8n skips the files whose names are already in the collection.

## Add a collection to an agent

1. Open the [agent](../build-and-manage-agents/README.md), then select the **Knowledge** tab.
2. Select **Add collection**, or the **+** icon if the agent already uses a collection.
3. Find the collection in the list and select **Add collection**.

The change applies to the draft and to the published agent at once, from the agent's next run. You don't need to publish the agent. To remove a collection from an agent, open the same list and select **Remove**.

Each collection lists the agents that use it under **Used by**. Archived agents aren't listed.

Duplicating an agent or exporting it as JSON doesn't carry its collections along. Add them again to the new agent.

## Move or delete a collection

To move a collection to another project, open the collection's options menu and select **Move**. You need permission to edit agents in both projects.

* Every agent that uses the collection stops using it, because an agent can only use the collections of its own project. Before you confirm, n8n shows these agents, except archived ones.
* Moving the collection back doesn't automatically add it to those agents again.
* If the destination project has a collection with the same name, rename your collection first.

To delete a collection, open its options menu and select **Delete**. n8n deletes the collection and its files, and removes the collection from every agent that uses it. Deleting can't be undone.

{% hint style="danger" %}
**Collections don't transfer when you delete a project or a user**

Deleting a project deletes its collections. Deleting a user deletes the collections in that user's personal project, even when you transfer the user's workflows and credentials. To keep a collection, move it to another project first.
{% endhint %}

## Turn on collections on a self-hosted instance

n8n turns collections on step by step. To turn them on before n8n does, set this environment variable, then restart n8n:

```bash
N8N_KNOWLEDGE_COLLECTIONS_ENABLED=true
```

n8n can't turn collections on for an instance with telemetry turned off (`N8N_DIAGNOSTICS_ENABLED=false`), or for one that can't reach n8n's feature flag service. Such an instance needs this variable.

Collections also need:

* **A configured sandbox.** Agents search collection files in the sandbox. Without one, you can create collections, but you can't upload files or add collections to agents. Agents also can't search the collections they already use. n8n shows **Needs a code sandbox**. An instance owner or admin sets up the sandbox in **Instance settings** > **Agents**. See [Configure the shared sandbox](../build-and-manage-agents/README.md#configure-the-shared-sandbox).
* **The knowledge module.** It's on by default. If you turned it off with `N8N_DISABLED_MODULES`, collections are off too.

| Variable | Default | What it does |
| -------- | ------- | ------------ |
| `N8N_KNOWLEDGE_COLLECTIONS_ENABLED` | `false` | When `true`, turns on collections for the instance. When `false`, n8n decides when to turn collections on. |
| `N8N_KNOWLEDGE_MAX_FILE_SIZE_MB` | `25` | The largest file you can upload, in megabytes. |
| `N8N_KNOWLEDGE_MAX_FILES_PER_UPLOAD` | `10` | The most files you can select for one upload. |
| `N8N_KNOWLEDGE_MAX_TOTAL_SIZE_MB` | `1536` | The largest total size of one collection, in megabytes. |

The three limits also apply to the knowledge base of each agent.

## Troubleshoot collections

### Collections doesn't appear in Context settings

Collections are available from n8n 3.7.0. Check the version of your instance. n8n also turns collections on step by step, so your instance might not have them yet. On a self-hosted instance, see [Turn on collections on a self-hosted instance](collections.md#turn-on-collections-on-a-self-hosted-instance).

If **Collections** shows **Disabled** and **Turn on agents to use collections**, agents are turned off on your instance. An instance owner or admin turns on **Enable Agents** in **Instance settings** > **Agents**. See [Enable or disable agents](../build-and-manage-agents/README.md#enable-or-disable-agents).

### n8n shows Needs a code sandbox

Your instance has no configured sandbox. Until an instance owner or admin sets one up, you can't upload files or add collections to agents, and agents can't search collections. See [Turn on collections on a self-hosted instance](collections.md#turn-on-collections-on-a-self-hosted-instance).

### n8n refuses a file

* **Wrong file type:** n8n accepts CSV, Markdown, PDF, and TXT files.
* **Too large or too many:** by default, one file can be up to 25 MB, one upload can hold up to 10 files, and one collection can hold up to 1.5 GB. See [Collection file types and limits](collections.md#collection-file-types-and-limits).
* **Same name:** a file with that name is already in the collection. To replace it, upload the new file on its own and select **Replace file**. n8n stores a PDF as text, so a PDF and a TXT file with the same name count as one name.
* **PDF without text:** the PDF is a scan or an image. Upload a version that contains text.

### An agent doesn't use a collection

Check that you added the collection to the agent, and that the description says what the files cover. Then say in the agent's instructions when to search the collection, for example `Answer questions about refunds from the Customer support collection.`

## Related resources

* [Agentic context management](./)
* [Build and manage agents](../build-and-manage-agents/README.md)
* [Organize work in projects](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/manage-users-and-access/organize-work-in-projects)
* [Enable agents on self-hosted n8n](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/set-up-n8n-assistant#enable-agents)
* [Preferences](preferences.md)
* [Skills](skills.md)
