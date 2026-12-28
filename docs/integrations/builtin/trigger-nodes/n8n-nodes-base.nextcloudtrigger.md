---
description: >-
  Start n8n workflows when someone creates or updates a file in a Nextcloud
  folder, or updates one Nextcloud file.
layout:
  description:
    visible: false
---

# Nextcloud Trigger node

The Nextcloud Trigger node starts a workflow when someone creates or updates a file in a [Nextcloud](https://nextcloud.com/) folder, or updates one file you choose.

{% hint style="info" %}
**Feature availability**

The **Nextcloud Trigger** node is available from n8n 3.8.0. No n8n 2.x release includes it.
{% endhint %}

{% hint style="info" %}
**Credentials**

Refer to [Nextcloud credentials](../credentials/nextcloud.md) for guidance on setting up authentication. The node uses the same credentials as the [Nextcloud](../app-nodes/n8n-nodes-base.nextcloud.md) node.
{% endhint %}

## Set up the trigger

1. Add a **Nextcloud Trigger** node to a workflow.
2. Set **Authentication** to **Access Token** (the default) or **OAuth2**, then select the credential. **Access Token** uses a **NextCloud API** credential. **OAuth2** uses a **NextCloud OAuth2 API** credential. A folder watch and a file watch with **By ID** need a **Web DAV URL** in the credential that ends at the WebDAV root, `/remote.php/webdav` or `/remote.php/dav/files/<user>`, not at a folder below it. A file watch with **By Path** works with any **Web DAV URL**.
3. Set **Watch** to **Folder** (the default) to watch a folder and its subfolders, or to **File** to watch one file. Refer to [Watch a folder](#watch-a-folder) and [Watch a file](#watch-a-file).
4. Under **Poll Times**, select a poll **Mode** to set how often the trigger checks Nextcloud. The default is **Every Minute**. The shortest interval is one minute. Refer to [How the trigger polls](#how-the-trigger-polls).
5. Select **Fetch Test Event** to check the setup. Refer to [Test the trigger](#test-the-trigger).
6. Publish the workflow.

## Watch a folder

Set **Watch** to **Folder** to start the workflow when a file in a folder changes.

* **Watch For**: the only event is **File Created or Updated**. It covers a file that's uploaded, overwritten, or edited. Nextcloud doesn't tell a new file from a changed one, so the trigger can't either.
* **Folder**: the folder to watch. The default is `/`, the root of your Nextcloud files. The watch always includes all subfolders.

Only files start the workflow. A new or changed folder doesn't. A folder watch needs a recent Nextcloud version. Refer to [Nextcloud version for a folder watch](#nextcloud-version-for-a-folder-watch).

## Watch a file

Set **Watch** to **File** to start the workflow when one file changes.

* **Watch For**: the only event is **File Updated**. It covers a file that's overwritten or edited.
* **File**: the file to watch. Select one of these modes:
	* **By Path**: enter the path, for example `/invoices/2019/invoice_1.pdf`. A watch by path waits while no file is at the path, for example after a rename or a move. It starts again when a file is back at the path.
	* **By ID**: enter the file ID. A file ID is a number, like the `fileId` field in the output of this trigger. A watch by ID follows the file when it's renamed or moved.

Several updates between two polls start one execution with the current state of the file.

## Nextcloud version for a folder watch

A folder watch searches Nextcloud by upload time, and older Nextcloud versions can't do that search. A folder watch needs one of these Nextcloud versions:

* Nextcloud 32, from 32.0.7
* Nextcloud 33, from 33.0.1
* Nextcloud 34 and higher

The node shows a notice with these versions when **Watch** is **Folder**. On an older Nextcloud server, publishing the workflow fails with this error:

```text
Nextcloud rejected the search. This Nextcloud version may be too old for this trigger
```

**Fetch Test Event** doesn't search by upload time, so it can work on an older server even when publishing fails.

## How the trigger polls

The node checks Nextcloud on the schedule in **Poll Times**. After the watch has a start point, a change reaches the workflow on the next poll. When more files change than one poll can read, it can take several polls.

* The trigger reads the current time from the Nextcloud server, not from the n8n server. This keeps polls correct when the two clocks differ.
* Each poll that finds changes starts one execution. The execution has one item for each changed file, with the oldest change first. A poll that finds no changes doesn't start an execution.
* A file that changed more than once between two polls comes once, with its current state.
* If more files changed than one poll can read in its time limit, the trigger sends the rest on the next polls.

### Start point of a watch

The first time you publish the workflow, n8n runs one poll to check the setup. If the check fails, publishing fails and shows the error. The first scheduled poll after that sends nothing. It stores a start point, and the trigger never sends changes from before that point. Each later poll sends the changes since the previous poll.

When you change **Watch**, **Folder**, or **File**, the trigger starts a new watch with a new start point.

When you unpublish the workflow and publish it again with the same **Watch**, **Folder**, and **File**, the trigger keeps its start point. The poll on publish sends the changes since the last poll before you unpublished. A file watch sends the file if it changed in that time. If more files changed than one poll can read, the trigger sends them over several polls.

## Output

The trigger outputs JSON only. It doesn't download the file, so the items have no binary data. To get the file content, add a [Nextcloud](../app-nodes/n8n-nodes-base.nextcloud.md) node after the trigger.

Each item has these fields. Nextcloud returns the values as strings.

| Field | Value |
|-------|-------|
| `path` | The path of the file in your Nextcloud files, for example `/invoices/2019/invoice_1.pdf`. |
| `fileId` | The Nextcloud file ID. Use it in **File** with **By ID** to watch the file. |
| `lastModified` | The time Nextcloud last modified the file. |
| `contentLength` | The file size in bytes. |
| `contentType` | The MIME type, for example `application/pdf`. |
| `uploadTime` | The upload time of the file. Only present when Nextcloud has a value for it. |
| `type` | Always `file`. |
| `eTag` | The entity tag of the file. It changes when the file changes, but two changes in the same second can keep the same entity tag. |

A field that Nextcloud doesn't return is missing from the item.

## Test the trigger

Select **Fetch Test Event** to run the trigger once by hand:

* For a folder watch, the node returns the newest file in the folder and its subfolders, by modified time. If the folder has no files, the node shows `No files found in "<folder>"`, where `<folder>` is the path in **Folder**.
* For a file watch, the node returns the current state of the file.

A test doesn't change the stored start point or what the published workflow sends later.

## Limitations

* **Deletes and folders**: deleting a file doesn't start the workflow. Creating or changing a folder doesn't start the workflow.
* **Renamed, moved, copied, and restored files**: Nextcloud keeps the old times of a file when you rename it, or when you move, copy, or restore it into the watched folder from elsewhere in the same Nextcloud. These files don't start the workflow.
* **Restored versions**: when you restore an older version of a file, Nextcloud sets its modified time back to the time of that version. A folder watch doesn't start the workflow for it.
* **Large uploads on S3 primary storage**: on a Nextcloud server with S3 primary storage, a large upload in chunks doesn't start the workflow when the file keeps an old modified time.
* **Changes before the first scheduled poll**: for a new watch, the trigger doesn't send changes that happen between publishing the workflow and the first scheduled poll. For a new file watch, if the file is missing at the first scheduled poll, every poll fails until the file is back. With **By Path**, a rename, a move, or a delete makes the file missing. With **By ID**, a delete does.
* **More than 1,000 files in one second**: if more than 1,000 files change in the same second, the trigger skips the rest of that second. Only the n8n server log shows a warning.
* **Several poll times**: if you add several **Poll Times** that fire in the same second, the trigger can send the same files twice.
* **Workflows that write to the watched folder or file**: files that the workflow writes into the watched folder or its subfolders start the workflow again. When the workflow updates the watched file, the update starts it again. Write the output outside the watched folder and its subfolders. The default **Folder**, `/`, includes every folder, so set **Folder** to a specific folder, for example `/inbox`.

## Common issues

### The folder doesn't exist

```text
The folder "<folder>" does not exist
```

`<folder>` is the path in **Folder**. Check the **Folder** field. Someone may have renamed or deleted the folder, or the credential's user can't see it.

### The folder path is a file

```text
"<folder>" is a file, not a folder
```

`<folder>` is the path in **Folder**. Set **Folder** to the folder that holds the file, or set **Watch** to **File** to watch the file itself.

### Nextcloud sent no valid Date header

```text
Nextcloud sent no valid Date header
```

A folder watch reads the time from the `Date` header of the Nextcloud response. A proxy between n8n and Nextcloud may remove that header. Configure the proxy to keep it.

### The file isn't found

A file watch shows one of these errors when it can't find the file. This happens during **Fetch Test Event**, and on publish or on a scheduled poll while the watch has no start point:

```text
The file "<path>" does not exist
```

```text
No file has the ID <id>
```

`<path>` is the path in **File** with **By Path**, and `<id>` is the ID in **File** with **By ID**. Check the **File** field. With **By Path**, someone may have renamed, moved, or deleted the file. With **By ID**, someone may have deleted the file. In both cases, the credential's user may not be able to see the file. When this error shows on publish, the workflow doesn't publish. After the watch has a start point, a missing file shows no error. The watch waits and sends nothing until the file is back. With **By ID**, a file that someone deletes and uploads again gets a new ID, so enter the new ID in **File**. Refer to [Start point of a watch](#start-point-of-a-watch).

### The Nextcloud version is too old

```text
Nextcloud rejected the search. This Nextcloud version may be too old for this trigger
```

A folder watch needs Nextcloud 32 from 32.0.7, Nextcloud 33 from 33.0.1, or Nextcloud 34 and higher. Update Nextcloud, or set **Watch** to **File** to watch one file. Refer to [Nextcloud version for a folder watch](#nextcloud-version-for-a-folder-watch).

## Related resources

* [Nextcloud node](../app-nodes/n8n-nodes-base.nextcloud.md)
* [Nextcloud credentials](../credentials/nextcloud.md)
