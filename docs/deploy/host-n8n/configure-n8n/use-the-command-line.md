---
contentType: reference
nodeTitle: Use the command line
originalFilePath: hosting/cli-commands.md
originalUrl: https://docs.n8n.io/hosting/cli-commands
url: https://docs.n8n.io/deploy/host-n8n/configure-n8n/use-the-command-line
description: Commands available in the Server CLI, the built-in n8n command-line interface.
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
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

# Use the command line

The **Server CLI** is a built-in command-line interface that runs on the same machine as your n8n installation. It provides direct database access for administrative tasks and can execute most commands even when n8n isn't running.

{% hint style="info" %}
**n8n CLI**

Looking to interact with n8n programmatically from a remote machine or integrate with AI agents? Check out the [n8n CLI](https://app.gitbook.com/o/gkeAaBEvbwHB2NmepVHG/s/r7wKI4I1BgdBCuq5Cvcx/).
{% endhint %}

## When to use Server CLI vs n8n CLI <a href="#when-to-use-server-cli-vs-n8n-cli" id="when-to-use-server-cli-vs-n8n-cli"></a>

| Feature                  | Server CLI                                                    | n8n CLI                                                  |
| ------------------------ | ------------------------------------------------------------- | -------------------------------------------------------- |
| **Where it runs**        | Same machine as n8n                                           | Any machine with network access                          |
| **Authentication**       | Direct database access                                        | API key                                                  |
| **Requires running n8n** | No (most commands)                                            | Yes                                                      |
| **Best for**             | Instance operators, backups, migrations                       | Programmers, AI agents, remote management                |
| **Security model**       | Bypasses access controls                                      | Respects user permissions and API key scope              |
| **Use case examples**    | Backup/restore, license management, emergency password resets | Workflow automation, credentials management through code |

## Running CLI commands <a href="#running-cli-commands" id="running-cli-commands"></a>

You can use CLI commands with self-hosted n8n. Depending on how you choose to install n8n, there are differences in how to run the commands:

* npm: the `n8n` command is directly available. The documentation uses this in the examples below.
*   Docker: the `n8n` command is available within your Docker container:

    ```sh
    docker exec -u node -it <n8n-container-name> <n8n-cli-command>
    ```

## Start a workflow <a href="#start-a-workflow" id="start-a-workflow"></a>

You can start workflows directly using the CLI.

Execute a saved workflow by its ID:

```bash
n8n execute --id <ID>
```

The workflow needs an enabled **Manual Trigger** or **Execute Sub-workflow Trigger** node. If it has both, n8n starts from the **Execute Sub-workflow Trigger**. A workflow that only has other triggers, such as a **Schedule Trigger**, fails with `Missing node to start execution`.

{% hint style="info" %}
**Running `execute` next to a running instance**

`n8n execute` starts its own task broker, which listens on port 5679 by default. If you run the command inside the container of a running n8n instance, that port is already in use and the command fails with `n8n Task Broker's port 5679 is already in use`. Give the command a free port with [`N8N_RUNNERS_BROKER_PORT`](basic-configuration/use-environment-variables/task-runners.md):

```sh
docker exec -u node -e N8N_RUNNERS_BROKER_PORT=5690 -it <n8n-container-name> n8n execute --id <ID>
```

If a workflow with a Code node then fails with `Task request timed out`, see [Run workflows with a separate runners container](#run-workflows-with-a-separate-runners-container).
{% endhint %}

### Run workflows with a separate runners container <a href="#run-workflows-with-a-separate-runners-container" id="run-workflows-with-a-separate-runners-container"></a>

If n8n has `N8N_RUNNERS_MODE=external` set ([external mode](set-up-task-runners.md#external-mode)), your runners container stays connected to the running instance. Before you run `n8n execute`, start a temporary runner for the new port. With Docker Compose, replace `task-runners` with the name of your runners service:

```sh
docker compose run --rm -d --name n8n-execute-runner \
  -e N8N_RUNNERS_TASK_BROKER_URI=http://<n8n-container-name>:5690 \
  task-runners
```

When the command finishes, stop the runner with `docker stop n8n-execute-runner`.

## Publish or unpublish a workflow <a href="#publish-or-unpublish-a-workflow" id="publish-or-unpublish-a-workflow"></a>

You can publish or unpublish a workflow using the CLI. In n8n 2.0, the [previous active/inactive toggle](https://app.gitbook.com/s/hhM8Cox90Piiv0u0EgHM/v20-breaking-changes) was replaced by a publish/unpublish model. Use `publish:workflow` and `unpublish:workflow` to change a workflow's published state from the CLI.

{% hint style="info" %}
**When changes take effect**

These commands change your n8n database. When a running n8n applies the change depends on your setup:

- If `N8N_USE_WORKFLOW_PUBLICATION_SERVICE` is on (the default), the running instance applies the change without a restart. It checks for changes every 15 seconds by default. If n8n isn't running, it applies the change when it starts.
- Otherwise, restart n8n to apply the change.
{% endhint %}

### Publish a workflow <a href="#publish-a-workflow" id="publish-a-workflow"></a>

Use `publish:workflow` to publish a workflow by its ID. You can optionally publish a specific historical version by passing its `versionId`.

`publish:workflow` runs the same checks as publishing from the editor, such as node validation and webhook path conflicts. If the workflow fails a check, the command doesn't publish it and prints the reason.

{% hint style="warning" %}
**Republishing a published workflow**

If `N8N_USE_WORKFLOW_PUBLICATION_SERVICE` is `false`, `publish:workflow` refuses to publish a workflow that's already published. Unpublish the workflow first, publish it again, and then restart n8n.
{% endhint %}

Command flags:

| Flag        | Description                                                                 |
| ----------- | --------------------------------------------------------------------------- |
| --help      | Help prompt.                                                                |
| --id        | The ID of the workflow to publish. Required.                                |
| --versionId | Optional version ID to publish. If omitted, the current draft is published. |

{% hint style="info" %}
**No `--all` flag**

Unlike the deprecated `update:workflow` command, `publish:workflow` doesn't support `--all`. This is intentional: it prevents accidental bulk publishing of workflows in production environments. Publish workflows individually by ID.
{% endhint %}

Publish the current draft of a workflow by ID:

```bash
n8n publish:workflow --id=<ID>
```

Publish a specific historical version of a workflow:

```bash
n8n publish:workflow --id=<ID> --versionId=<VERSION_ID>
```

### Unpublish a workflow <a href="#unpublish-a-workflow" id="unpublish-a-workflow"></a>

Use `unpublish:workflow` to unpublish a workflow by its ID, or all workflows at once.

Command flags:

| Flag   | Description                                                      |
| ------ | ---------------------------------------------------------------- |
| --help | Help prompt.                                                     |
| --id   | The ID of the workflow to unpublish. Can't be used with `--all`. |
| --all  | Unpublish all workflows. Can't be used with `--id`.              |

Unpublish a workflow by its ID:

```bash
n8n unpublish:workflow --id=<ID>
```

Unpublish all workflows:

```bash
n8n unpublish:workflow --all
```

### update:workflow (deprecated) <a href="#updateworkflow-deprecated" id="updateworkflow-deprecated"></a>

{% hint style="warning" %}
**Feature availability**

The `update:workflow` command is deprecated from n8n 2.0 and will be removed. Use [`publish:workflow`](use-the-command-line.md#publish-a-workflow) and [`unpublish:workflow`](use-the-command-line.md#unpublish-a-workflow) instead. See the [n8n 2.0 breaking changes](https://app.gitbook.com/s/hhM8Cox90Piiv0u0EgHM/v20-breaking-changes) for details.
{% endhint %}

Set the active status of a workflow by its ID to false:

```bash
n8n update:workflow --id=<ID> --active=false
```

Set the active status of a workflow by its ID to true:

```bash
n8n update:workflow --id=<ID> --active=true
```

This publishes the current version of the workflow, with the same checks and limits as [`publish:workflow`](#publish-a-workflow).

Set the active status to false for all the workflows:

```bash
n8n update:workflow --all --active=false
```

Set the active status to true for all the workflows:

```bash
n8n update:workflow --all --active=true
```

## Export entities <a href="#export-entities" id="export-entities"></a>

You can export your database entities from n8n using the CLI. This tooling allows you to export all entity types from one database type, such as SQLite, and import them into another database type, such as Postgres.

Command flags:

| Flag                                | Description                                                                                    |
| ----------------------------------- | ---------------------------------------------------------------------------------------------- |
| --help                              | Help prompt.                                                                                   |
| --outputDir                         | Output directory path                                                                          |
| --includeExecutionHistoryDataTables | Include execution history data tables, these are excluded by default as they can be very large |

```bash
n8n export:entities --outputDir=./outputs --includeExecutionHistoryDataTables=true
```

## Export workflows and credentials <a href="#export-workflows-and-credentials" id="export-workflows-and-credentials"></a>

You can export your workflows and credentials from n8n using the CLI.

{% hint style="info" %}
**Planning a full backup**

The `--backup` flag exports workflows and credentials only. For what a complete backup of a self-hosted instance includes, and how to restore it, see [Back up and restore](../keep-n8n-running/backup-and-restore.md).
{% endhint %}

Command flags:

| Flag         | Description                                                                                                                                                                                         |
| ------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| --help       | Help prompt.                                                                                                                                                                                        |
| --all        | Exports all workflows/credentials.                                                                                                                                                                  |
| --backup     | Sets --all --pretty --separate for backups. You can optionally set --output.                                                                                                                        |
| --id         | The ID of the workflow to export.                                                                                                                                                                   |
| --projectId  | Exports the workflows or credentials of the specified project, including items shared with it. Can't be used with `--all` or `--id`. Skips instance-scoped credentials.                        |
| --output, -o | Outputs file name or directory if using separate files.                                                                                                                                             |
| --pretty     | Formats the output in an easier to read fashion.                                                                                                                                                    |
| --separate   | Exports one file per workflow (useful for versioning). Must set a directory using --output.                                                                                                         |
| --decrypted  | Exports the credentials in a plain text format. (Credentials only.)                                                                                                                                 |
| --version    | The version ID of a specific historical version to export. (Workflows only, can't be used with `--all` or `--published`.)                                                                           |
| --published  | Exports the published/active version of the workflow instead of the current draft. When combined with `--all`, unpublished workflows are skipped. (Workflows only, can't be used with `--version`.) |

### Workflows <a href="#workflows" id="workflows"></a>

Export all your workflows to the standard output (terminal):

```bash
n8n export:workflow --all
```

Export a workflow by its ID and specify the output file name:

```bash
n8n export:workflow --id=<ID> --output=file.json
```

Export all workflows to a specific directory in a single file:

```bash
n8n export:workflow --all --output=backups/latest/file.json
```

Export all the workflows to a specific directory using the `--backup` flag (details above):

```bash
n8n export:workflow --backup --output=backups/latest/
```

#### Export a specific workflow version <a href="#export-a-specific-workflow-version" id="export-a-specific-workflow-version"></a>

You can export a specific historical version of a workflow by passing its `versionId` with `--version`:

```bash
n8n export:workflow --id=<ID> --version=<VERSION_ID> --output=workflow-v1.json
```

#### Export the published version of a workflow <a href="#export-the-published-version-of-a-workflow" id="export-the-published-version-of-a-workflow"></a>

Use `--published` to export the currently published/active version of a workflow rather than the current draft:

```bash
n8n export:workflow --id=<ID> --published --output=published.json
```

You can combine `--published` with `--all` to export every workflow's published version. Workflows that don't have a published version are skipped:

```bash
n8n export:workflow --all --published --output=workflows.json
```

{% hint style="info" %}
**Version metadata**

When exporting a workflow, n8n includes a `versionMetadata` property containing the workflow's historical name and description for that version. The import command preserves this data in the workflow history table on import. The current workflow's name and description aren't overridden.
{% endhint %}

### Credentials <a href="#credentials" id="credentials"></a>

Export all your credentials to the standard output (terminal):

```bash
n8n export:credentials --all
```

Export credentials by their ID and specify the output file name:

```bash
n8n export:credentials --id=<ID> --output=file.json
```

Export all credentials to a specific directory in a single file:

```bash
n8n export:credentials --all --output=backups/latest/file.json
```

Export all the credentials to a specific directory using the `--backup` flag (details above):

```bash
n8n export:credentials --backup --output=backups/latest/
```

Export all the credentials in plain text format. You can use this to migrate from one installation to another that has a different secret key in the configuration file.

{% hint style="warning" %}
**Sensitive information**

All sensitive information is visible in the files.
{% endhint %}

```bash
n8n export:credentials --all --decrypted --output=backups/decrypted.json
```

## Import entities <a href="#import-entities" id="import-entities"></a>

You can import entities from a previous `export:entities` command using this command, it allows importing of entities into a database type that differs from the exported database type. Current supported database types include: SQLite, Postgres.

The database is expected to be empty prior to import, this can be forced with the `--truncateTables` parameter.

Command flags:

| Flag             | Description                                        |
| ---------------- | -------------------------------------------------- |
| --help           | Help prompt.                                       |
| --inputDir       | Input directory that holds output files for import |
| --truncateTables | Truncate tables before import                      |

```bash
n8n import:entities --inputDir ./outputs --truncateTables true
```

## Import workflows and credentials <a href="#import-workflows-and-credentials" id="import-workflows-and-credentials"></a>

You can import your workflows and credentials from n8n using the CLI.

{% hint style="warning" %}
**Update the IDs**

When exporting workflows and credentials, n8n also exports their IDs. If you have workflows and credentials with the same IDs in your existing database, they will be overwritten. To avoid this, delete or change the IDs before importing.
{% endhint %}

Available flags:

| Flag                  | Description                                                                                                                                                                                             |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| --help                | Help prompt.                                                                                                                                                                                            |
| --input               | Input file name or directory if you use --separate.                                                                                                                                                     |
| --projectId           | Import the workflow or credential to the specified project. Can't be used with `--userId`.                                                                                                              |
| --separate            | Imports `*.json` files from directory provided by --input.                                                                                                                                              |
| --userId              | Import the workflow or credential to the specified user. Can't be used with `--projectId`.                                                                                                              |
| --skipMigrationChecks | Skip migration validation checks.                                                                                                                                                                       |
| --activeState         | Controls the active state of imported workflows. Accepts `false` (default, deactivates all imported workflows) or `fromJson` (uses the `active` field from each workflow's JSON; multi-main mode only). |

{% hint style="info" %}
**Migrating to SQLite**

n8n limits workflow and credential names to 128 characters, but SQLite doesn't enforce size limits.

This might result in errors like **Data too long for column name** during the import process.

In this case, you can edit the names from the n8n interface and export again, or edit the JSON file directly before importing.
{% endhint %}

### Workflows <a href="#workflows" id="workflows"></a>

{% hint style="warning" %}
**Known issue: cron triggers keep running after import**

The behaviour of importing a previously active workflow differs depending on the mode you are running. This is a known bug.

On multi-main and queue-mode instances the previously active workflow's cron triggers are deactivated on import.

On non multi-main instances the previously active workflows cron triggers will remain running until you restart the n8n instance.
{% endhint %}

Import workflows from a specific file:

```bash
n8n import:workflow --input=file.json
```

Import all the workflow files as JSON from the specified directory:

```bash
n8n import:workflow --separate --input=backups/latest/
```

{% hint style="info" %}
**Version metadata on import**

If the imported file includes a `versionMetadata` property (added by exports that target a specific version or the published version), n8n preserves that historical name and description in the workflow history table. The current workflow entity's name and description are kept as-is.
{% endhint %}

By default, `import:workflow` deactivates every imported workflow. To preserve the `active` field from each JSON file instead, pass `--activeState=fromJson` (only supported in multi-main & queue mode):

```bash
n8n import:workflow --separate --input=backups/latest/ --activeState=fromJson
```

### Credentials <a href="#credentials" id="credentials"></a>

Import credentials from a specific file:

```bash
n8n import:credentials --input=file.json
```

Import all the credentials files as JSON from the specified directory:

```bash
n8n import:credentials --separate --input=backups/latest/
```

## License <a href="#license" id="license"></a>

### Clear <a href="#clear" id="clear"></a>

Clear your existing license from n8n's database and reset n8n to default features:

```sh
n8n license:clear
```

If your license includes [floating entitlements](#user-content-fn-1)[^1], running this command will also attempt to release them back to the pool, making them available for other instances.

### Info <a href="#info" id="info"></a>

Display information about the existing license:

```sh
n8n license:info
```

## User management <a href="#user-management" id="user-management"></a>

You can reset user management using the n8n CLI. This returns user management to its pre-setup state, so the instance owner setup screen runs again.

The command:

- Deletes all user accounts except the instance owner, including pending invites. Service accounts are kept.
- Clears the owner's email, name, and password. The owner's MFA settings and API keys are kept.
- Keeps all workflows and credentials, and moves ownership of workflows and project credentials to the owner's personal project. Instance credentials stay instance-owned.

The command isn't transactional. If it fails partway, the ownership changes it already made stay in place. It fails if any other user has a linked SAML, OIDC, or LDAP identity. For LDAP, first run `n8n ldap:reset`, which deletes all LDAP users (see [Disable LDAP](#disable-ldap)). There's no CLI command to remove SAML or OIDC users. Restart n8n after the command finishes.

Use this if you forget your password, and don't have SMTP set up to do password resets by email.

```sh
n8n user-management:reset
```

### Disable MFA for a user <a href="#disable-mfa-for-a-user" id="disable-mfa-for-a-user"></a>

If a user loses their recovery codes you can disable MFA for a user with this command. The user will then be able to log back in to set up MFA again.

```sh
n8n mfa:disable --email=johndoe@example.com
```

### Disable LDAP <a href="#disable-ldap" id="disable-ldap"></a>

You can reset the LDAP settings using the command below.

```sh
n8n ldap:reset
```

## Uninstall community nodes and credentials <a href="#uninstall-community-nodes-and-credentials" id="uninstall-community-nodes-and-credentials"></a>

You can manage [community nodes](https://app.gitbook.com/s/BKcbOzIWja8NfqKDcqHc/community-nodes/installation-and-management) using the n8n CLI. For now, you can only uninstall community nodes and credentials, which is useful if a community node causes instability.

Command flags:

| Flag         | Description                                                                                                                |
| ------------ | -------------------------------------------------------------------------------------------------------------------------- |
| --help       | Show CLI help.                                                                                                             |
| --credential | The credential type. Get this value by visiting the node's `<NODE>.credential.ts` file and getting the value of `name`.    |
| --package    | Package name of the community node.                                                                                        |
| --uninstall  | Uninstalls the node.                                                                                                       |
| --userId     | The ID of the user who owns the credential. On self-hosted, query the database. On cloud, query the API with your API key. |

### Nodes <a href="#nodes" id="nodes"></a>

Uninstall a community node by package name:

```sh
n8n community-node --uninstall --package <COMMUNITY_NODE_NAME>
```

For example, to uninstall the [Evolution API community node](https://www.npmjs.com/package/n8n-nodes-evolution-api), type:

```sh
n8n community-node --uninstall --package n8n-nodes-evolution-api
```

### Credentials <a href="#credentials" id="credentials"></a>

Uninstall a community node credential:

```sh
n8n community-node --uninstall --credential <CREDENTIAL_TYPE> --userId <ID>
```

For example, to uninstall the [Evolution API community node credential](https://www.npmjs.com/package/n8n-nodes-evolution-api), visit the [repository](https://github.com/oriondesign2015/n8n-nodes-evolution-api) and open the `credentials/EvolutionApi.credentials.ts` file to find the `name`:

```sh
n8n community-node --uninstall --credential evolutionApi --userId 1234
```

## Replay parked execution ledger rows

{% hint style="info" %}
**Feature availability**

The `execution-ledger:replay` command is available from n8n 3.7.0.
{% endhint %}

Use `execution-ledger:replay` to update execution counts without rerunning workflows. For example, to replay rows parked for the `workflow_statistics` step:

```sh
n8n execution-ledger:replay --step workflow_statistics
```

You must specify a step with `--step`. For prerequisites and how to choose the step to replay, refer to [Replay parked execution ledger rows](../keep-n8n-running/troubleshoot-execution-counts.md#replay-parked-execution-ledger-rows).

## Security audit <a href="#security-audit" id="security-audit"></a>

You can run a [security audit](security/run-security-audits.md) on your n8n instance, to detect common security issues.

```sh
n8n audit
```

[^1]: In n8n, entitlements grant n8n instances access to plan-restricted features for a specific period of time.

## Related resources

* [Configure n8n](./)
