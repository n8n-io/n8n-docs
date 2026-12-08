---
title: HTTP Request node documentation
description: >-
  Learn how to use the HTTP Request node in n8n. Follow technical documentation
  to integrate the HTTP Request node into your workflows.
contentType:
  - integration
  - reference
priority: critical
nodeTitle: n8n-nodes-base.httprequest
originalFilePath: integrations/builtin/core-nodes/n8n-nodes-base.httprequest/index.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest'
url: 'https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest'
layout:
  description:
    visible: false
---

# HTTP Request node <a href="#http-request-node" id="http-request-node"></a>

The **HTTP Request** node calls any REST API, so you can query data from an app or service that doesn't have a dedicated n8n node.

You can use the **HTTP Request** node as a regular node or attached to an [**AI Agent**](../../cluster-nodes/root-nodes/n8n-nodes-langchain.agent/tools-agent.md) node to use as a [tool](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/integrate-ai/understand-ai-components/how-tools-work). When using this node, you're creating a REST API call. You need some understanding of basic API terminology and concepts.

You can create an HTTP request two ways: configure the [node parameters](#node-parameters) or [import a curl command](#import-curl-command).

{% hint style="info" %}
**Credentials**

Refer to [HTTP Request credentials](../../credentials/httprequest.md) for guidance on setting up authentication.
{% endhint %}

## Node versions

This page describes **node version 4.5**, the default for new **HTTP Request** nodes. Each node keeps the node version it was added with. You can find a node's version at the bottom of its **Settings** tab.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [4.5](version-history.md#node-version-4.5) | Default | n8n 2.33.0 | Output changed | With **On Error** set to continue, error items include the response body. |
| [4.4](version-history.md#node-version-4.4) | Supported | n8n 2.5.0 | Security, Default changed | Credentials aren't sent when a redirect goes to another domain. |
| [4.3](version-history.md#node-version-4.3) | Supported | n8n 1.117.0 | Behavior changed | A repeated query parameter, header, or form field name keeps every value. |
| [4.2](version-history.md#node-version-4.2) | Supported | n8n 1.37.0 | Behavior changed | Form-Data bodies keep fields that share a name. |
| [4.1](version-history.md#node-version-4.1) | Supported | n8n 0.228.0 | Behavior changed | With redirects turned off, non-GET requests don't follow redirects. |
| [4](version-history.md#node-version-4) | Supported | n8n 0.223.0 | Default changed, Behavior changed | The node follows redirects by default. JSON body field names support dot notation. |
| [3](version-history.md#node-version-3) | Supported | n8n 0.196.0 | Breaking, Added | Redesigned parameters. Adds cURL import. |
| [2](version-history.md#node-version-2) | Supported | n8n 0.178.0 | Breaking, Authentication changed | Reuse credentials from other n8n integrations. |
| [1](version-history.md#node-version-1) | Supported | n8n 0.2.0 | Initial | First node version. |

Status values:

* **Default**: new nodes get this version. Use it unless you have a reason not to.
* **Supported**: existing workflows run. You can't change the node version of an existing node in the editor. To use a newer node version, add a new node and set it up again.
* **Deprecated**: existing workflows run, but you can't add or edit a node on this version while your instance blocks deprecated nodes. Refer to [Deprecated and versioned nodes](../../deprecated-nodes.md).
* **Removed**: the node version no longer exists in current n8n releases.

### Choose a node version

* **New workflows**: use node version 4.5.
* **Existing workflows on node version 3 to 4.4**: to use node version 4.5, add a new **HTTP Request** node and set it up again. Node version 4.4 has a **Security** change: the node stops sending credentials when a redirect goes to another domain. Also check the **Behavior changed** entries between your node version and 4.5, because they can change the request the node sends.
* **Existing workflows on node version 1 or 2**: node version 3 has a **Breaking** change. It renames, moves, or removes most parameters, so add a new **HTTP Request** node and set it up again. If you paste the node JSON with node version 3, n8n drops renamed and moved settings without a warning. **Method** falls back to GET. Check every setting after the change. Refer to [Parameter changes in node version 3](version-history.md#parameter-changes-in-node-version-3).
* **Self-hosted instance on an older n8n release**: you can only use node versions available in your release. Compare your n8n version with the **Available from** column.

## Node parameters <a href="#node-parameters" id="node-parameters"></a>

These parameters apply to node version 4.5. Where a parameter or behavior only exists from a certain node version, its description says so.

### Method <a href="#method" id="method"></a>

Select the method to use for the request:

* DELETE
* GET
* HEAD
* OPTIONS
* PATCH
* POST
* PUT

To use WebDAV methods, select **Add Option**, then turn on [**Enable WebDAV Methods**](#enable-webdav-methods). It adds these methods to **Method**:

- COPY
- MKCOL
- MOVE
- PROPFIND
- REPORT
- SEARCH

{% hint style="info" %}
**Feature availability**

The SEARCH method is available from n8n 2.50.0 and n8n 3.4.0.
{% endhint %}

Node version 2 and earlier call this parameter **Request Method**.

### URL <a href="#url" id="url"></a>

Enter the endpoint you want to use.

### Authentication <a href="#authentication" id="authentication"></a>

n8n recommends using the **Predefined Credential Type** option when it's available. It offers an easier way to set up and manage credentials, compared to configuring generic credentials.

From node version 2, **Authentication** offers **Predefined Credential Type** and **Generic Credential Type**. Node version 1 lists each authentication method as its own option.

#### Predefined credentials <a href="#predefined-credentials" id="predefined-credentials"></a>

Credentials for integrations supported by n8n, including both built-in and community nodes. Use **Predefined Credential Type** for custom operations without extra setup. Refer to [Custom API operations](../../custom-api-actions-for-existing-nodes.md) for more information.

#### Generic credentials <a href="#generic-credentials" id="generic-credentials"></a>

Credentials for integrations not supported by n8n. You'll need to manually configure the authentication process, including specifying the required API endpoints, necessary parameters, and the authentication method.

You can select one of the following methods:

* Basic auth
* Custom auth
* Digest auth
* Header auth
* OAuth1 API
* OAuth2 API
* Query auth
* Simplified Custom Auth

Refer to [HTTP request credentials](../../credentials/httprequest.md) for more information on setting up each credential type.

### SSL Certificates

To send client SSL certificates with the request, turn on **SSL Certificates** in the node **Settings**. Then, on the **Parameters** tab, select or create an SSL Certificates credential in **Credential for SSL Certificates**.

### Send Query Parameters <a href="#send-query-parameters" id="send-query-parameters"></a>

Query parameters act as filters on HTTP requests. If the API you're interacting with supports them and the request you're making needs a filter, turn this option on.

**Specify your query parameters** using one of the available options:

* **Using Fields Below**: Enter **Name**/**Value** pairs of **Query Parameters**. To enter more query parameter name/value pairs, select **Add Parameter**. The name is the name of the field you're filtering on, and the value is the filter value.
* **Using JSON**: Enter **JSON** to define your query parameters.

From node version 4.3, if you enter the same name more than once in **Using Fields Below**, the node sends all the values as an array. Use the [**Array Format in Query Parameters**](#array-format-in-query-parameters) option to choose how the node writes the array in the URL.

Refer to your service's API documentation for detailed guidance.

### Send Headers <a href="#send-headers" id="send-headers"></a>

Use this parameter to send headers with your request. Headers contain metadata or context about your request.

**Specify Headers** using one of the available options:

* **Using Fields Below**: Enter **Name**/**Value** pairs of **Header Parameters**. To enter more header parameter name/value pairs, select **Add Parameter**. The name is the header you wish to set, and the value is the value you want to pass for that header.
* **Using JSON**: Enter **JSON** to define your header parameters.

From node version 4.3, if you enter the same header name more than once in **Using Fields Below**, the node keeps all the values.

Refer to your service's API documentation for detailed guidance.

### Send Body <a href="#send-body" id="send-body"></a>

If you need to send a body with your API request, turn this option on.

Then select the **Body Content Type** that best matches the format for the body content you wish to send.

#### Form URLencoded <a href="#form-urlencoded" id="form-urlencoded"></a>

Use this option to send your body as `application/x-www-form-urlencoded`.

**Specify Body** using one of the available options:

* **Using Fields Below**: Enter **Name**/**Value** pairs of **Body Parameters**. To enter more body parameter name/value pairs, select **Add Parameter**. The name should be the form field name, and the value is what you wish to set that field to.
* **Using Single Field**: Enter your name/value pairs in a single **Body** parameter with format `fieldname1=value1&fieldname2=value2`.

From node version 4.3, if you enter the same field name more than once in **Using Fields Below**, the node sends all the values.

Refer to your service's API documentation for detailed guidance.

#### Form-Data <a href="#form-data" id="form-data"></a>

Use this option to send your body as `multipart/form-data`.

Configure your **Body Parameters** by selecting the **Parameter Type**:

* Choose **Form Data** to enter **Name**/**Value** pairs.
* Choose **n8n Binary File** to pull the body from a file the node has access to.
    * **Name**: Enter the ID of the field to set.
    * **Input Data Field Name**: Enter the name of the incoming field containing the binary file data you want to process.

Select **Add Parameter** to enter more parameters.

From node version 4.2, the node sends every field, even when two fields share a name.

Refer to your service's API documentation for detailed guidance.

#### JSON <a href="#json" id="json"></a>

Use this option to send your body as JSON.

**Specify Body** using one of the available options:

* **Using Fields Below**: Enter **Name**/**Value** pairs of **Body Parameters**. To enter more body parameter name/value pairs, select **Add Parameter**.
* **Using JSON**: Enter **JSON** to define your body.

From node version 4, a field name with dots in **Using Fields Below** creates a nested object. For example, the name `user.name` with the value `Ana` sends `{"user": {"name": "Ana"}}`.

Refer to your service's API documentation for detailed guidance.

#### n8n Binary File <a href="#n8n-binary-file" id="n8n-binary-file"></a>

Use this option to send the contents of a file stored in n8n as the body.

Enter the name of the incoming field that contains the file as the **Input Data Field Name**.

Refer to your service's API documentation for detailed guidance on how to format the file.

#### Raw <a href="#raw" id="raw"></a>

Use this option to send raw data in the body.

* **Content Type**: Enter the `Content-Type` header to use for the raw body content. Refer to the IANA [Media types](https://www.iana.org/assignments/media-types/media-types.xhtml) documentation for a full list of MIME content types.
* **Body**: Enter the raw body content to send.

Refer to your service's API documentation for detailed guidance.

## Node options <a href="#node-options" id="node-options"></a>

Select **Add Option** to view and select these options. Options are available to all parameters unless otherwise noted.

### Array Format in Query Parameters <a href="#array-format-in-query-parameters" id="array-format-in-query-parameters"></a>

{% hint style="info" %}
**Option availability**

This option is only available when you turn on **Send Query Parameters**.
{% endhint %}

Use this option to control the format for arrays included in query parameters. Choose from these options:

* **No Brackets**: Arrays will format as the name=value for each item in the array, for example: `foo=bar&foo=qux`.
* **Brackets Only**: The node adds square brackets after each array name, for example: `foo[]=bar&foo[]=qux`.
* **Brackets with Indices**: The node adds square brackets with an index value after each array name, for example: `foo[0]=bar&foo[1]=qux`.

Refer to your service's API documentation for guidance on which option to use.

### Batching <a href="#batching" id="batching"></a>

Control how to batch large numbers of input items:

* **Items per Batch**: Enter the number of input items to include in each batch.
* **Batch Interval**: Enter the time to wait between each batch of requests in milliseconds. Enter 0 for no batch interval.

### Enable WebDAV methods

Use the **Enable WebDAV Methods** option to add the WebDAV request methods to **Method**. This option is off by default.

Turn this option on to add the WebDAV methods to **Method**.

### Ignore SSL Issues <a href="#ignore-ssl-issues" id="ignore-ssl-issues"></a>

By default, n8n only downloads the response if SSL certificate validation succeeds. If you'd like to download the response even if SSL certificate validation fails, turn this option on.

### Lowercase Headers <a href="#lowercase-headers" id="lowercase-headers"></a>

Choose whether to lowercase header names (turned on, default) or not (turned off).

### Redirects <a href="#redirects" id="redirects"></a>

Choose whether to follow redirects or not. If turned on, enter the maximum number of redirects the request should follow in **Max Redirects**.

From node version 4, the node follows redirects by default. From node version 4.1, requests that don't use GET don't follow redirects when you turn this option off.

### Send Credentials on Cross-Origin Redirect

Choose whether to send credentials, like the `Authorization` header, when a redirect points to a different domain.

From node version 4.4, the node doesn't send credentials to another domain unless you turn this option on.

### Response <a href="#response" id="response"></a>

Use this option to set some details about the expected API response, including:

* **Include Response Headers and Status**: By default, the node returns only the body. Turn this option on to return the full response (headers and response status code) as well as the body.
* **Never Error**: By default, the node returns success only when the response returns with a 2xx code. Turn this option on to return success regardless of the code returned.
* **Response Format**: Select the format in which the data gets returned. Choose from:
    * **Autodetect** (default): The node detects and formats the response based on the data returned.
    * **File**: Select this option to put the response into a file. Enter the field name where you want the file returned in **Put Output in Field**.
    * **JSON**: Select this option to format the response as JSON.
    * **Text**: Select this option to format the response as plain text. Enter the field name where you want the file returned in **Put Output in Field**.

### Pagination <a href="#pagination" id="pagination"></a>

Use this option to paginate results, useful for handling query results that are too big for the API to return in a single call.

{% hint style="info" %}
**Inspect the API data first**

Some options for pagination require knowledge of the data returned by the API you're using. Before setting up pagination, either check the API documentation, or do an API call without pagination, to see the data it returns.
{% endhint %}

<details>

<summary>Understand pagination</summary>

Pagination means splitting a large set of data into multiple pages. The amount of data on each page depends on the limit you set.

For example, you make an API call to an endpoint called `/users`. The API wants to send back information on 300 users, but this is too much data for the API to send in one response.

If the API supports pagination, you can incrementally fetch the data. To do this, you call `/users` with a pagination limit, and a page number or URL to tell the API which page to send. In this example, say you use a limit of 10, and start from page 0. The API sends the first 10 users in its response. You then call the API again, increasing the page number by 1, to get the next 10 results.

</details>

Configure the pagination settings:

* **Pagination Mode**:
    * **Off**: Turn off pagination.
    * **Update a Parameter in Each Request**: Use this when you need to dynamically set parameters for each request.
    * **Response Contains Next URL**: Use this when the API response includes the URL of the next page. Use an expression to set **Next URL**.

For example setups, refer to [HTTP Request node cookbook | Pagination](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/code-in-n8n/cookbook/http-request-node/pagination).

n8n provides built-in variables for working with HTTP node requests and responses when using pagination:

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/I3wrw8MpZtbjn2khruiw/" %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/91KTZVqkKv8rY72iELNl/" %}

### Proxy <a href="#proxy" id="proxy"></a>

Use this option if you need to specify an HTTP proxy.

Enter the **Proxy** the request should use. This takes precedence over global settings defined with the [`HTTP_PROXY`, `HTTPS_PROXY`, or `ALL_PROXY` environment variables](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/basic-configuration/use-environment-variables/deployment).

### Timeout <a href="#timeout" id="timeout"></a>

Use this option to set how long the node should wait for the server to send response headers (and start the response body). The node aborts requests that exceed this value for the initial response.

Enter the **Timeout** time to wait in milliseconds.

## Error output

When **On Error** in the node **Settings** is set to **Continue** or **Continue (using error output)**, the node returns an item for each failed request instead of stopping the workflow. The item has an `error` field.

From node version 4.5, the item also has a `details` object with the error `message`, the `httpCode`, and the response `body`. If the response body is JSON, `body` is an object, so you can read its fields in later nodes.

## Tool-only options <a href="#tool-only-options" id="tool-only-options"></a>

The following options are only available when attached to an [**AI Agent**](../../cluster-nodes/root-nodes/n8n-nodes-langchain.agent/tools-agent.md) node as a [tool](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/integrate-ai/understand-ai-components/how-tools-work). Node versions 3 to 4.5 work as a tool.

### Optimize Response <a href="#optimize-response" id="optimize-response"></a>

Whether to optimize the tool response to reduce the amount of data passed to the LLM. Optimizing the response can reduce costs and can help the LLM ignore unimportant details, often leading to better results.

When optimizing responses, you select an expected response type, which determines other options you can configure. The supported response types are:

#### JSON response

When expecting a **JSON** response, you can configure which parts of the JSON data to use as a response with the following choices:

* **Field Containing Data**: This field identifies a specific part of the JSON object that contains your relevant data. You can leave this blank to use the entire response.
* **Include Fields**: This is how you choose which fields you want in your response object. There are three choices:
	* **All**: Include all fields in the response object.
	* **Selected**: Include only the fields specified below.
		* **Fields**: A comma-separated list of fields to include in the response. You can use dot notation to specify nested fields. You can drag fields from the Input panel to add them to the field list.
	* **Exclude**: Include all fields *except* the fields specified below.
		* **Fields**: A comma-separated list of fields to exclude from the response. You can use dot notation to specify nested fields. You can drag fields from the Input panel to add them to the field list.

#### HTML response <a href="#html" id="html"></a>

When expecting **HTML**, you can identify the part of an HTML document relevant to the LLM and optimize the response with the following options:

* **Selector (CSS)**: A specific element or element type to include in the response HTML. Uses the `body` element by default.
* **Return Only Content**: Whether to strip HTML tags and attributes from the response, leaving only the actual content. This uses fewer tokens and may be easier for the model to understand.
	* **Elements To Omit**: A comma-separated list of CSS selectors to exclude when extracting content.
* **Truncate Response**: Whether to limit the response size to save tokens.
	* **Max Response Characters**: The maximum number of characters to include in the HTML response. The default value is 1000.

#### Text response <a href="#text" id="text"></a>

When expecting a generic **Text** response, you can optimize the results with the following options:

* **Truncate Response**: Whether to limit the response size to save tokens.
	* **Max Response Characters**: The maximum number of characters to include in the HTML response. The default value is 1000.

## Import curl command <a href="#import-curl-command" id="import-curl-command"></a>

[curl](https://curl.se/) is a command line tool and library for transferring data with URLs.

You can use curl to call REST APIs. If the API documentation of the service you want to use provides curl examples, you can copy them out of the documentation and into n8n to configure the HTTP Request node.

From node version 3, you can import a curl command:

{% hint style="info" %}
**Import format**

This option always imports any parameter values as strings. To keep numbers and booleans in their original types, switch **Using Fields Below** to **Using JSON** and paste your JSON object containing the parameters.
{% endhint %}

1. From the HTTP Request node's **Parameters** tab, select **Import cURL**. The **Import cURL command** modal opens.
2. Paste your curl command into the text box.
3. Select **Import**. n8n loads the request configuration into the node fields. This overwrites any existing configuration.

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>

[Browse HTTP Request integration templates](https://n8n.io/integrations/http-request) or [search all templates](https://n8n.io/workflows/).

## FAQ

### How do I call an API without writing code?

Use the HTTP Request node to query data from any app or service with a REST API. Set the [node parameters](#node-parameters) (method, URL, query parameters, headers, and body), or [import a curl command](#import-curl-command) from the service's API documentation and n8n fills the fields for you.

### How do I authenticate an API request?

Set this up in the [Authentication](#authentication) section. Use a **Predefined Credential Type** when n8n supports the service, since it's the easiest to set up. For other APIs, use generic credentials, which support Basic auth, Header auth, OAuth1, OAuth2, and more. Refer to [HTTP Request credentials](../../credentials/httprequest.md).

### How do I handle an API that returns results across many pages?

Turn on the [Pagination](#pagination) option. Set a **Pagination Mode** to update a parameter on each request, or to follow the next-page URL in the response, so n8n fetches every page instead of just the first.

## Common issues <a href="#common-issues" id="common-issues"></a>

For common questions or issues and suggested solutions, refer to [Common Issues](common-issues.md).

## Version history

The version history for each node version is on its own page: [HTTP Request node version history](version-history.md).
