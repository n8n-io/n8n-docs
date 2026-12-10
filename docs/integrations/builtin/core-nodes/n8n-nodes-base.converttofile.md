---
title: Convert to File
description: >-
  Documentation for the Convert to File node in n8n, a workflow automation
  platform. Includes guidance on usage, and links to examples.
contentType:
  - integration
  - reference
priority: critical
nodeTitle: Convert to File
originalFilePath: integrations/builtin/core-nodes/n8n-nodes-base.converttofile.md
originalUrl: >-
  https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.converttofile
url: >-
  https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.converttofile
layout:
  description:
    visible: false
---

# Convert to File <a href="#convert-to-file" id="convert-to-file"></a>

Use the Convert to File node to take input data and output it as a file. This converts the input JSON data into a binary format.

{% hint style="info" %}
**Extract From File**

To extract data from a file and convert it to JSON, use the [Extract from File](n8n-nodes-base.extractfromfile.md) node.
{% endhint %}

## Node versions

This page describes **node version 1.2**, the default for new **Convert to File** nodes.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [1.2](#node-version-1.2) | Default | n8n 2.45.0 | Behavior changed | Rejects invalid Base64 input in **Move Base64 String to File** with an error. |
| 1.1 | Supported | n8n 1.29.0 | Not documented yet | Not documented yet |
| 1 | Supported | n8n 1.23.0 | Not documented yet | Not documented yet |

For what each status means and how to move to a newer node version, refer to [Node versions](../node-versions.md).

### Choose a node version

* **New workflows**: use node version 1.2.
* **Existing workflows on node version 1.1**: to use node version 1.2, add a new **Convert to File** node and set it up again. If the node uses **Move Base64 String to File**, check that **Base64 Input Field** receives valid Base64 data, a Base64 data URI, a `Buffer`, or an array of integers from 0 to 255. There are no **Security** or **Breaking** entries.
* **Existing workflows on node version 1**: to use node version 1.2, add a new **Convert to File** node and set it up again. Check the node version 1.2 validation rules for **Move Base64 String to File**, and review your other node settings because earlier node versions aren't documented in **Version history**.

## Operations <a href="#operations" id="operations"></a>

* [**Convert to CSV**](#convert-to-csv)
* [**Convert to HTML**](#convert-to-html)
* [**Convert to ICS**](#convert-to-ics)
* [**Convert to JSON**](#convert-to-json)
* [**Convert to ODS**](#convert-to-ods)
* [**Convert to RTF**](#convert-to-rtf)
* [**Convert to Text File**](#convert-to-text-file)
* [**Convert to XLS**](#convert-to-xls)
* [**Convert to XLSX**](#convert-to-xlsx)
* [**Move Base64 String to File**](#move-base64-string-to-file)

Node parameters and options depend on the operation you select.

### Convert to CSV <a href="#convert-to-csv" id="convert-to-csv"></a>

Configure the node for this operation with the **Put Output File in Field** parameter. Enter the name of the field in the output data to contain the file.

#### Convert to CSV options <a href="#convert-to-csv-options" id="convert-to-csv-options"></a>

You can also configure this operation with these **Options**:

* **File Name**: Enter the file name for the generated output file.
* If the first row of the file contains header names, turn on the **Header Row** option.

### Convert to HTML <a href="#convert-to-html" id="convert-to-html"></a>

Configure the node for this operation with the **Put Output File in Field** parameter. Enter the name of the field in the output data to contain the file.

#### Convert to HTML options <a href="#convert-to-html-options" id="convert-to-html-options"></a>

You can also configure this operation with these **Options**:

* **File Name**: Enter the file name for the generated output file.
* If the first row of the file contains header names, turn on the **Header Row** option.

### Convert to ICS <a href="#convert-to-ics" id="convert-to-ics"></a>

* **Put Output File in Field**. Enter the name of the field in the output data to contain the file.
* **Event Title**: Enter the title for the event.
* **Start**: Enter the date and time the event will start. All-day events ignore the time.
* **End**: Enter the date and time the event will end. All-day events ignore the time. If unset, the node uses the start date.
* **All Day**: Select whether the event is an all day event (turned on) or not (turned off).

#### Convert to ICS options <a href="#convert-to-ics-options" id="convert-to-ics-options"></a>

You can also configure this operation with these **Options**:

* **File Name**: Enter the file name for the generated output file.
* **Attendees**: Use this option to add attendees to the event. For each attendee, add:
	* **Name**
	* **Email**
	* **RSVP**: Select whether the attendee needs to confirm attendance (turned on) or doesn't (turned off).
* **Busy Status**: Use this option to set the busy status for Microsoft applications like Outlook. Choose from:
	* **Busy**
	* **Tentative**
* **Calendar Name**: For Apple and Microsoft calendars, enter the [calendar name](https://learn.microsoft.com/en-us/openspecs/exchange_server_protocols/ms-oxcical/1da58449-b97e-46bd-b018-a1ce576f3e6d) for the event.
*  **Description**: Enter an event description.
* **Geolocation**: Enter the **Latitude** and **Longitude** for the event's location.
* **Location**: Enter the event's intended venue/location.
* **Recurrence Rule**: Enter a rule to define the repeat pattern of the event (RRULE). Generate rules using the [iCalendar.org RRULE Tool](https://icalendar.org/rrule-tool.html).
* **Organizer**: Enter the organizer's **Name** and **Email**.
* **Sequence**: If you're sending an update for an event with the same universally unique ID (UID), enter the revision sequence number.
* **Status**: Set the status of the event. Choose from:
	* **Confirmed**
	* **Cancelled**
	* **Tentative**
* **UID**: Enter a universally unique ID (UID) for the event. The UID should be globally unique. The node automatically generates a UID if you don't enter one.
* **URL**: Enter a URL associated with the event.
* **Use Workflow Timezone**: Whether to use UTC time zone (turned off) or the workflow's timezone (turned on). Set the workflow's timezone in the [Workflow Settings](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/manage-workflows/configure-workflow-settings).

### Convert to JSON <a href="#convert-to-json" id="convert-to-json"></a>

Choose the best output **Mode** for your needs from these options:

* **All Items to One File**: Send all input items to a single file.
* **Each Item to Separate File**: Create a file for every input item.

#### Convert to JSON options <a href="#convert-to-json-options" id="convert-to-json-options"></a>

You can also configure this operation with these **Options**:

* **File Name**: Enter the file name for the generated output file.
* **Format**: Choose whether to format the JSON for easier reading (turned on) or not (turned off).
* **Encoding**: Choose the character set to use to encode the data. The default is **utf8**.

### Convert to ODS <a href="#convert-to-ods" id="convert-to-ods"></a>

Configure the node for this operation with the **Put Output File in Field** parameter. Enter the name of the field in the output data to contain the file.

#### Convert to ODS options <a href="#convert-to-ods-options" id="convert-to-ods-options"></a>

You can also configure this operation with these **Options**:

* **File Name**: Enter the file name for the generated output file.
* **Compression**: Choose whether to compress and reduce the file's output size.
* **Header Row**: Turn on if the first row of the file contains header names.
* **Sheet Name**: Enter the Sheet Name to create in the spreadsheet.

### Convert to RTF <a href="#convert-to-rtf" id="convert-to-rtf"></a>

Configure the node for this operation with the **Put Output File in Field** parameter. Enter the name of the field in the output data to contain the file.

#### Convert to RTF options <a href="#convert-to-rft-options" id="convert-to-rft-options"></a>

You can also configure this operation with these **Options**:

* **File Name**: Enter the file name for the generated output file.
* If the first row of the file contains header names, turn on the **Header Row** option.

### Convert to Text File <a href="#convert-to-text-file" id="convert-to-text-file"></a>

Enter the name of the **Text Input Field** that contains a string to convert to a file. Use dot-notation for deep fields, for example `level1.level2.currentKey`.

#### Convert to Text File options <a href="#convert-to-text-file-options" id="convert-to-text-file-options"></a>

You can also configure this operation with these **Options**:

* **File Name**: Enter the file name for the generated output file.
* **Encoding**: Choose the character set to use to encode the data. The default is **utf8**.

### Convert to XLS <a href="#convert-to-xls" id="convert-to-xls"></a>

Configure the node for this operation with the **Put Output File in Field** parameter. Enter the name of the field in the output data to contain the file.

#### Convert to XLS options <a href="#convert-to-xls-options" id="convert-to-xls-options"></a>

You can also configure this operation with these **Options**:

* **File Name**: Enter the file name for the generated output file.
* **Header Row**: Turn on if the first row of the file contains header names.
* **Sheet Name**: Enter the Sheet Name to create in the spreadsheet.

### Convert to XLSX <a href="#convert-to-xlsx" id="convert-to-xlsx"></a>

Configure the node for this operation with the **Put Output File in Field** parameter. Enter the name of the field in the output data to contain the file.

#### Convert to XLSX options <a href="#convert-to-xlsx-options" id="convert-to-xlsx-options"></a>

You can also configure this operation with these **Options**:

* **File Name**: Enter the file name for the generated output file.
* **Compression**: Choose whether to compress and reduce the file's output size.
* **Header Row**: Turn on if the first row of the file contains header names.
* **Sheet Name**: Enter the Sheet Name to create in the spreadsheet.

### Move Base64 String to File <a href="#move-base64-string-to-file" id="move-base64-string-to-file"></a>

Enter the name of the **Base64 Input Field** that contains the Base64 string to convert to a file. Use dot-notation for deep fields, for example `level1.level2.currentKey`.

#### Move Base64 String to File options <a href="#move-base64-string-to-file-options" id="move-base64-string-to-file-options"></a>

You can also configure this operation with these **Options**:

* **File Name**: Enter the file name for the generated output file.
* **MIME Type**: Enter the MIME type of the output file. Refer to [Common MIME types](https://developer.mozilla.org/en-US/docs/Web/HTTP/Basics_of_HTTP/MIME_types/Common_types) for a list of common MIME types and the file extensions they relate to.

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>


[Browse Convert to File integration templates](https://n8n.io/integrations/convert-to-file) or [search all templates](https://n8n.io/workflows/)

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. Each **Upgrade from** note says what to check in the new node when you [move to a newer node version](../node-versions.md#move-to-a-newer-node-version).

Earlier node versions (1 and 1.1) aren't documented yet.

### Node version 1.2

Available from n8n 2.45.0. Default for new nodes.

* **Behavior changed**: with **Operation** set to **Move Base64 String to File**, the node validates **Base64 Input Field** strings before decoding. It stops with the error `The value in "<field-name>" is not valid Base64 data` (and the note `Use Convert to Text File to write plain text to a file.`) on invalid Base64 characters, incomplete groups, misplaced padding, or non-Base64 `data:` URIs. Standard, URL-safe, whitespace-wrapped, and empty Base64 strings still work, including strings without `=` padding. Node version 1.1 decodes invalid strings without raising an error.
* **Behavior changed**: with **Operation** set to **Move Base64 String to File**, arrays and serialized `Buffer` objects must contain only integers from 0 to 255, or the node stops with the same error. Node version 1.1 converts out-of-range or non-numeric array elements into bytes without raising an error.

**Upgrade from node version 1.1**: if the node uses **Move Base64 String to File**, check that **Base64 Input Field** contains valid Base64 data, a Base64 data URI, a `Buffer`, or an array of integers from 0 to 255. If the field contains plain text, switch **Operation** to **Convert to Text File** instead.

### Changes without a new node version

* **Behavior changed** from n8n 2.45.0: with **Operation** set to **Move Base64 String to File**, the node removes the `data:` prefix from Base64 data URIs before decoding and uses the data URI's MIME type when **MIME Type** is empty. Applies to node versions 1 to 1.2 (in node version 1, when **Data Is Base64** is on).
* **Behavior changed** from n8n 2.45.0: with **Operation** set to **Move Base64 String to File**, the node accepts serialized `Buffer` objects in **Base64 Input Field** and stops with an invalid Base64 error for other non-string values. Applies to node versions 1 to 1.2 (in node version 1, when **Data Is Base64** is on).
