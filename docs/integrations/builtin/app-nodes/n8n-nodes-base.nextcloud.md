---
title: Nextcloud node documentation
description: >-
  Learn how to use the Nextcloud node in n8n. Follow technical documentation to
  integrate Nextcloud node into your workflows.
contentType:
  - integration
  - reference
priority: medium
nodeTitle: Nextcloud node documentation
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-base.nextcloud.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.nextcloud'
url: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.nextcloud'
layout:
  description:
    visible: false
---

# Nextcloud node <a href="#nextcloud-node" id="nextcloud-node"></a>

Use the Nextcloud node to automate work in Nextcloud, and integrate Nextcloud with other applications. n8n has built-in support for a wide range of Nextcloud features, including creating, updating, deleting, and getting files, and folders as well as retrieving, and inviting users. 

On this page, you'll find a list of operations the Nextcloud node supports and links to more resources.

{% hint style="info" %}
**Credentials**

Refer to [Nextcloud credentials](../credentials/nextcloud.md) for guidance on setting up authentication.
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/6vuTxJwns2nA8U7V56ij/" %}

## Operations <a href="#operations" id="operations"></a>

* File
    * Copy a file
    * Create a file from text
    * Delete a file
    * Download a file
    * Move a file
    * Share a file
    * Update a file: replace its content, rename it, or both
    * Upload a file
* Folder
    * Copy a folder
    * Create a folder
    * Delete a folder
    * Return the contents of a given folder
    * Move a folder
    * Search for files and folders by name, type, and date
    * Share a folder
* User
    * Invite a user to a Nextcloud organization
    * Delete a user.
    * Retrieve information about a single user.
    * Retrieve a list of users.
    * Edit attributes related to a user.

The **Folder** > **Search**, **File** > **Update**, and **File** > **Create From Text** operations of the **Nextcloud** node are available from n8n 3.6.0. No n8n 2.x release includes them.

## Search for files and folders

{% hint style="info" %}
**Feature availability**

The **Folder** > **Search** operation of the **Nextcloud** node is available from n8n 3.6.0. No n8n 2.x release includes it.
{% endhint %}

**Folder** > **Search** finds files and folders by name, type, and date. Set these parameters:

| Parameter | Description |
|---|---|
| **Search Query** | Text that the name contains. Leave it empty to match every name. |
| **Folder** | The path of the folder to search in. The default is `/`. |
| **Return All** | Turn on to return all results, up to 10,000. |
| **Limit** | The maximum number of results when **Return All** is off. The default is 100. |

To narrow the search, select **Add Filter** and choose one or more filters:

| Filter | Description |
|---|---|
| **MIME Type** | Return only files of this type, for example `application/pdf`. To match all the types of a group, enter only the group, like `image` or `image/*`. |
| **Modified After** | Return only items modified after this date. |
| **Modified Before** | Return only items modified before this date. |
| **Uploaded After** | Return only items uploaded after this date. This filter needs Nextcloud 32 from 32.0.7, Nextcloud 33 from 33.0.1, or Nextcloud 34 and higher. The node doesn't check the server version. |
| **What to Search** | **Files and Folders** (default), **Files**, or **Folders**. |

To match the whole name instead of a part of it, select **Add option** > **Exact Name** and turn it on.

The search works like this:

* The search always includes all the subfolders of **Folder**.
* The name match ignores case. The characters `%` and `_` in **Search Query** match only themselves. They aren't wildcards.
* Results come newest first, by the date of the last change.
* With **Return All** on, the search stops at 10,000 results and the node shows a hint in the output panel. To get the rest, narrow the search with a filter or a smaller **Folder**.
* The node runs one search for each input item and outputs one item for each result. Refer to [Output of Search, Update, and Create From Text](#output-of-search-update-and-create-from-text) for the fields.

The **User** operations, the **Share** operations, the **Folder** > **Search** operation, and the **File** > **Update** operation with **By ID** need a **Web DAV URL** in the credential that ends at the WebDAV root, `/remote.php/webdav` or `/remote.php/dav/files/<user>`, not at a folder below it. For **Folder** > **Search**, enter the folder in **Folder** instead.

## Update a file

{% hint style="info" %}
**Feature availability**

The **File** > **Update** operation of the **Nextcloud** node is available from n8n 3.6.0. No n8n 2.x release includes it.
{% endhint %}

**File** > **Update** replaces the content of a file, renames the file in its folder, or both. Set these parameters:

| Parameter | Description |
|---|---|
| **File to Update** | The file to update. Select **By Path** and enter the path of the file, or select **By ID** and enter the file ID. A file ID is the `fileId` field of the output of **Folder** > **Search**, **File** > **Create From Text**, or **File** > **Update**. From n8n 3.7.0, **Folder** > **List** on node version 1.2 also outputs it. No n8n 2.x release includes it. |
| **New Content** | **Keep Current Content** (default) keeps the content. **From Binary Field** replaces the content with the file in **Input Binary Field**, default `data`. **From Text** replaces the content with the text in **File Content**. |
| **New File Name** | The new name of the file, in the same folder. Leave it empty to keep the name. To put the file in another folder, use **File** > **Move**. |

To update the file only if nobody changed it since an earlier **Nextcloud** node read it, select **Add option** > **Only If ETag Matches**. Enter the `eTag` field from the output of that node.

The update works like this:

* A rename never replaces another file. If the folder already has a file or folder with the new name, the node stops and changes nothing.
* If the file changed after the earlier node read it, **Only If ETag Matches** stops the node and changes nothing.
* Nextcloud can keep the same `eTag` value when a file changes twice in the same second. The option can't detect the second change.
* **File** > **Update** only changes a file that exists. To create a file, use **File** > **Upload** or **File** > **Create From Text**.
* With **Keep Current Content** and an empty **New File Name**, the node changes nothing and outputs the details of the file.
* The node outputs one item for each input item, with the details of the file after the update. Refer to [Output of Search, Update, and Create From Text](#output-of-search-update-and-create-from-text) for the fields.

**By ID** needs a **Web DAV URL** in the credential that ends at the WebDAV root, `/remote.php/webdav` or `/remote.php/dav/files/<user>`, not at a folder below it. The **User** operations, the **Share** operations, and the **Folder** > **Search** operation need the same. **By Path** uses the **Web DAV URL** as you entered it.

## Create a file from text

{% hint style="info" %}
**Feature availability**

The **File** > **Create From Text** operation of the **Nextcloud** node is available from n8n 3.6.0. No n8n 2.x release includes it.
{% endhint %}

**File** > **Create From Text** creates a file with the text you enter. Set these parameters:

| Parameter | Description |
|---|---|
| **File Content** | The text to write to the file. To create an empty file, leave it empty. If an expression in this field returns null or undefined, the node stops with an error. |
| **File Name** | The name of the new file, with its extension, for example `notes.txt`. The name can't contain `/`. |
| **Parent Folder** | The path of the folder to create the file in. The default is `/`. The folder must exist. |
| **If File Exists** | What to do when the folder already has a file with this name. **Fail** (default) stops with an error and keeps the existing file. **Add Suffix** keeps the existing file and saves the new one with the current UTC time before the extension, like `notes 2026-11-24T10-15-30.123Z.txt`. **Overwrite** replaces the existing file. |

The node outputs one item for each input item, with the details of the new file. Refer to [Output of Search, Update, and Create From Text](#output-of-search-update-and-create-from-text) for the fields.

## Output of Search, Update, and Create From Text

The **Folder** > **Search**, **File** > **Update**, and **File** > **Create From Text** operations output one item for each file or folder, with these fields:

| Field | Description |
|---|---|
| `path` | The path of the file or folder, with a leading `/` and no trailing `/`. |
| `fileId` | The Nextcloud file ID. Use it in **File** > **Update** with **By ID**. |
| `lastModified` | The date and time of the last change. |
| `contentLength` | The size in bytes. |
| `contentType` | The MIME type. |
| `uploadTime` | The date and time of the upload, in the same format as `lastModified`. The field is only in the output when Nextcloud has a value for it. |
| `type` | `file` or `folder`. |
| `eTag` | The entity tag of the file or folder. Use it in the **Only If ETag Matches** option of **File** > **Update**. |

The node leaves out `fileId`, `lastModified`, `contentLength`, or `contentType` when Nextcloud returns no value for it.

When you set **On Error** to continue, the node outputs an item with an `error` field for each input item that fails, and goes on with the next input item.

## Folder list paths by node version

**Folder** > **List** outputs one item for each file and folder in the folder. The format of the `path` field depends on the node version:

| Node version | Format of `path` |
|---|---|
| 1.2 | Decoded, with a leading `/` and no trailing `/`. |
| 1.1 | Decoded, with no leading `/`. Folder paths end in `/`. |
| 1 | URL-encoded, with no leading `/`. Folder paths end in `/`. The path is only correct when the **Web DAV URL** ends in `/remote.php/webdav` and Nextcloud is at the root of the domain. |

**Nextcloud** node version 1.2 is available from n8n 3.6.0. No n8n 2.x release includes it. New **Nextcloud** nodes use node version 1.2.

The `fileId` and `uploadTime` fields of **Folder > List** in the **Nextcloud** node are available from n8n 3.7.0, on node version 1.2 and higher. No n8n 2.x release includes them. On node version 1.2, **Folder** > **List** outputs the same fields as **Folder** > **Search**. Refer to [Output of Search, Update, and Create From Text](#output-of-search-update-and-create-from-text). Node versions 1 and 1.1 output `path`, `lastModified`, `contentLength`, `contentType`, `type`, and `eTag`.

### New output fields after an upgrade

From n8n 3.7.0, a **Nextcloud** node with **Folder** > **List** on node version 1.2 outputs `fileId` in each item, and `uploadTime` when Nextcloud has a value for it. No n8n 2.x release includes them. This also applies to a node you added on n8n 3.6.x, before the upgrade. The node has no setting to turn the fields off. The new fields reach every node that reads all the fields of the item.

A **Postgres** node with the **Insert**, **Insert or Update**, or **Update** operation and **Mapping Column Mode** set to **Map Automatically** fails when an item has a `fileId` or `uploadTime` field and the table has no column with that name. In node versions 2 and 2.1, the setting is **Data Mode** set to **Auto-Map Input Data to Columns**. The node shows this error, with the name of the missing column:

```text
Column 'fileId' does not exist in selected table
```

To fix the error, set **Mapping Column Mode** to **Map Each Column Manually**, or remove the new fields before the [**Postgres**](n8n-nodes-base.postgres/README.md) node.

A **Google Sheets** node with the **Append Row**, **Append or Update Row**, or **Update Row** operation and **Mapping Column Mode** set to **Map Automatically** doesn't fail. With the default **Handling extra fields in input** option, **Insert in New Column(s)**, it adds the new fields to the sheet as new columns. To keep the columns of the sheet as they are, select **Add option** > **Handling extra fields in input** and set it to **Ignore Them**, or remove the new fields before the [**Google Sheets**](n8n-nodes-base.googlesheets/README.md) node.

To remove the new fields, add an [**Edit Fields (Set)**](../core-nodes/n8n-nodes-base.set.md) node before the node that reads them:

1. Turn on **Include Other Input Fields**.
2. Set **Input Fields to Include** to **All Except**.
3. In **Fields to Exclude**, enter `fileId, uploadTime`.

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>


[Browse Nextcloud node documentation integration templates](https://n8n.io/integrations/nextcloud) or [search all templates](https://n8n.io/workflows/)

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/96ifDzfcUuwOyYrubZUt/" %}

## Common issues

Here are some common errors and issues with the **Nextcloud** node and steps to resolve or troubleshoot them.

### `The file "<path>" already exists`

**File** > **Create From Text** shows this error when **If File Exists** is **Fail** and the folder already has a file or folder with the name in **File Name**. `<path>` is the path of that file or folder. The node keeps the existing item. To keep both, set **If File Exists** to **Add Suffix**. To replace an existing file, set it to **Overwrite**. **Overwrite** can't replace a folder. If a folder has this name, enter another **File Name**.

### `The folder "<path>" does not exist`

**File** > **Create From Text** shows this error when **Parent Folder** doesn't exist or is a file. `<path>` is the path in **Parent Folder**. Check the path. To create the folder first, use **Folder** > **Create**.

With **If File Exists** set to **Overwrite**, the node also shows this error when the folder already has a folder with the name in **File Name**. Creating a folder doesn't fix this. Enter another **File Name**.

### `The file "<path>" does not exist`

**File** > **Update** with **By Path** shows this error when no file has the path in **File to Update**. **File** > **Update** only changes a file that exists. Check the path, or use **File** > **Upload** or **File** > **Create From Text** to create the file.

### `No file has the ID <id>`

**File** > **Update** with **By ID** shows this error when no file that the credential can see has this ID. Someone may have deleted the file, or the account in the credential has no access to it. A file that someone deletes and uploads again gets a new ID. Check the ID.

### `The folder already has a file or folder named "<name>"`

**File** > **Update** shows this error when the folder of the file already has a file or folder with the name in **New File Name**. A rename never replaces another file, so the node changes nothing. Enter another name.

### `The file was renamed to "<path>", but its content was not replaced`

**File** > **Update** shows this error when it renamed the file but couldn't replace the content. `<path>` is the new path of the file. The node doesn't undo the rename. To replace the content, run the node again. With **By Path**, enter the new path in **File to Update**.

### `The file "<path>" has changed: its ETag is no longer "<etag>"`

**File** > **Update** shows this error when the file changed after the node that gave the ETag in **Only If ETag Matches** ran. The node changes nothing. If you replace the content, don't retry with the same content and only a new `eTag`, because that replaces the other changes. First get the current `eTag`, for example with **Folder** > **Search**. Then get the current content with **File** > **Download**. The download keeps the `eTag` field of its input item. Make your change to that content, and retry with that `eTag`. If you only rename the file, retry with the current `eTag`.

### `"<path>" is a file, not a folder`

**Folder** > **Search** shows this error when **Folder** is the path of a file. Set **Folder** to the folder that holds the file.

### `"Search Query" contains a control character`

**Folder** > **Search** shows this error when **Search Query** contains a control character other than a tab or a line break. The same error with `"MIME Type"` refers to the **MIME Type** filter. Remove the control character from the value.

### Search or Update By ID fails with a Web DAV URL that ends in a folder

**Folder** > **Search** and **File** > **Update** with **By ID** need a **Web DAV URL** in the credential that ends at the WebDAV root, `/remote.php/webdav` or `/remote.php/dav/files/<user>`. To fix this, create a second [Nextcloud credential](../credentials/nextcloud.md) with a **Web DAV URL** that ends at the root, and select it in this node. Then enter the folder in **Folder**, or the full path in **File to Update** > **By Path**. If you change the existing credential instead, check every node that uses it. Their paths then start at the root, not at the old folder.
