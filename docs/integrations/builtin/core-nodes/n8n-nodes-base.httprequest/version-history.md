---
title: HTTP Request node version history
description: >-
  What changed in each node version of the HTTP Request node, and what to check
  when you move a workflow to a newer node version.
contentType:
  - integration
  - reference
layout:
  description:
    visible: false
---

# HTTP Request node version history

This page lists what changed in each node version of the [**HTTP Request**](./) node. Newest node version first. Each entry lists only what changed from the previous node version.

You can't change the node version of an existing node in the editor. To move to a newer node version, add a new **HTTP Request** node, set it up again, and connect it in place of the old node. Then delete the old node. Each **Upgrade from** note says what to check in the new node.

## Node version 4.5

Available from n8n 2.33.0. Default for new nodes.

* **Output changed**: when **On Error** is set to **Continue** or **Continue (using error output)**, each error item has a `details` object next to `error`. It holds the error message, the HTTP status code, and the response body of the failed request. A JSON response body arrives as an object.

**Upgrade from node version 4.4**: if a later node reads error items, check that the extra `details` field doesn't affect it, for example when it writes the whole item to a database.

## Node version 4.4

Available from n8n 2.5.0.

* **Security**: when a redirect goes to a different domain, the node no longer sends your credentials, like the `Authorization` header, to that domain.
* **Default changed**: **Send Credentials on Cross-Origin Redirect** is off unless you turn it on. Node versions 3 to 4.3 send credentials to the other domain when you don't set this option. Node versions 1 and 2 always send them.

**Upgrade from node version 4.3**: if an API redirects to another domain and needs your credentials there, add the **Send Credentials on Cross-Origin Redirect** option and turn it on.

## Node version 4.3

Available from n8n 1.117.0.

* **Behavior changed**: if you enter the same name more than once in **Using Fields Below**, the node keeps all the values. This applies to query parameters, headers, and **Form URLencoded** body fields. Earlier node versions send only the last value.

**Upgrade from node version 4.2**: if you repeat a name on purpose to override an earlier value, remove the extra entries.

## Node version 4.2

Available from n8n 1.37.0.

* **Behavior changed**: **Form-Data** bodies send every field, also when two fields share a name. Earlier node versions send only the last of those fields.

## Node version 4.1

Available from n8n 0.228.0.

* **Behavior changed**: when you turn off **Redirects** > **Follow Redirects**, requests that don't use GET, like POST, don't follow redirects. In node version 4, they could still follow redirects.

From n8n 1.30.1, node versions 3 and 4 don't follow these redirects either, so node versions 3, 4, and 4.1 behave the same. In n8n 1.30.0 and earlier, node versions 3 and 4 follow them.

## Node version 4

Available from n8n 0.223.0.

* **Default changed**: the node follows redirects by default. In node version 3, you have to turn on **Redirects** > **Follow Redirects**.
* **Behavior changed**: in a **JSON** body built with **Using Fields Below**, a field name with dots creates a nested object. For example, `user.name` sends `{"user": {"name": "..."}}`. Node version 3 sends a field with the literal name `user.name`.

**Upgrade from node version 3**: if an API answers with a redirect that you don't want to follow, add the **Redirects** option and turn off **Follow Redirects**. If a JSON field name must keep its dots, use **Using JSON** instead of **Using Fields Below**.

## Node version 3

Available from n8n 0.196.0.

* **Breaking**: n8n redesigned the node's parameters. Node version 3 renames most parameters from node version 2, moves them into **Options**, or removes them. If you paste the node JSON with node version 3, n8n drops renamed and moved settings without a warning. For example, a node with **Request Method** set to POST, body parameters, and a timeout keeps only **URL** and **Timeout**, and the method falls back to GET. Check every setting of the node after the change.
* **Added**: **Import cURL**, to fill in the node from a curl command.
* **Added**: **Send Query Parameters**, **Send Headers**, and **Send Body**, each with a choice between fields and JSON.
* **Added**: the **Batching**, **Array Format in Query Parameters**, **Redirects**, and **Response** options.
* **Removed**: **Split Into Items**. Node version 3 always splits a response that's a JSON array into one item per element, like node version 2 with **Split Into Items** turned on.

### Parameter changes in node version 3

| Node version 2 | Node version 3 and later |
| --- | --- |
| **Request Method** | **Method** |
| **Ignore SSL Issues (Insecure)** | **Options** > **Ignore SSL Issues (Insecure)** |
| **JSON/RAW Parameters** | **Specify Query Parameters**, **Specify Headers**, and **Specify Body**, each set to **Using JSON** |
| **Query Parameters** | **Send Query Parameters** |
| **Headers** | **Send Headers** |
| **Body Parameters** | **Send Body** |
| **Options** > **Body Content Type** | **Send Body** > **Body Content Type** |
| **Options** > **MIME Type** | **Body Content Type** set to **Raw**, then **Content Type** |
| **Send Binary File** and **Input Binary Field** | **Send Body** with **Body Content Type** set to **n8n Binary File**, and **Input Data Field Name** |
| **Response Format** | **Options** > **Response** > **Response Format** |
| **Property Name** or **Put Output File in Field** | **Options** > **Response** > **Put Output in Field** |
| **Options** > **Full Response** | **Options** > **Response** > **Include Response Headers and Status** |
| **Options** > **Ignore Response Code** | **Options** > **Response** > **Never Error** |
| **Options** > **Follow GET/HEAD Redirect** and **Follow All Redirects** | **Options** > **Redirects** |
| **Options** > **Batch Size** and **Batch Interval** | **Options** > **Batching** > **Items per Batch** and **Batch Interval (ms)** |
| **Options** > **Split Into Items** | Removed. The node always splits a JSON array response into one item per element. |

**Proxy** and **Timeout** stay in **Options** with the same names.

Two settings keep their names but give a different result:

* **Response Format**: **String** in node version 2 turns a JSON response into an object. **Text** in node version 3 keeps the response as a string.
* **Send Binary File**: node version 2 needs **Body Content Type** set to **RAW/Custom** or **Form-Data Multipart**, and doesn't send the file's MIME type as the `Content-Type` header. Node version 3 sends the file's MIME type.

## Node version 2

Available from n8n 0.178.0.

* **Breaking**: an **Authentication** value from node version 1, like **Basic Auth**, doesn't exist in node version 2. Select the authentication method again in the new node.
* **Authentication changed**: choose **Predefined Credential Type** to reuse a credential from another n8n integration, or **Generic Credential Type** for Basic auth, Digest auth, Header auth, OAuth1, OAuth2, or Query auth. Node version 1 lists each authentication method as its own option.

## Node version 1

Available from n8n 0.2.0.

* **Initial**: the first node version.

## Changes without a new node version

These changes apply to the listed node versions, because they didn't need a new node version:

* **Added** from n8n 2.50.0 and n8n 3.4.0: the SEARCH method in **Enable WebDAV Methods**. Node versions 3 to 4.5.
* **Added** from n8n 2.40.0: **Enable WebDAV Methods**, which adds COPY, MKCOL, MOVE, PROPFIND, and REPORT to **Method**. Node versions 3 to 4.5.
* **Added** from n8n 2.5.0: **Send Credentials on Cross-Origin Redirect**. Node versions 3 to 4.5. In node versions 3 to 4.3, credentials are still sent to another domain unless you turn this option off.
* **Added** from n8n 1.90.0: you can attach node versions 3 to 4.5 to an **AI Agent** node as a tool, with the tool-only **Optimize Response** options. This replaced the separate **HTTP Request Tool** node.
* **Added** from n8n 1.53.0: **Lowercase Headers**. Node versions 3 to 4.5.
* **Added** from n8n 1.40.0: **SSL Certificates**. Node versions 3 to 4.5.
* **Added** from n8n 1.15.1: **Pagination**. Node versions 3 to 4.5.
