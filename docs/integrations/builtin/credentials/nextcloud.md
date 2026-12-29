---
title: Nextcloud credentials
description: >-
  Documentation for Nextcloud credentials. Use these credentials to authenticate
  Nextcloud in n8n, a workflow automation platform.
contentType:
  - integration
  - reference
priority: medium
nodeTitle: Nextcloud credentials
originalFilePath: integrations/builtin/credentials/nextcloud.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/credentials/nextcloud'
url: 'https://docs.n8n.io/integrations/builtin/credentials/nextcloud'
layout:
  description:
    visible: false
---

# Nextcloud credentials <a href="#nextcloud-credentials" id="nextcloud-credentials"></a>

You can use these credentials to authenticate the following nodes:

- [Nextcloud](../app-nodes/n8n-nodes-base.nextcloud.md)
- [Nextcloud Trigger](../trigger-nodes/n8n-nodes-base.nextcloudtrigger.md)

## Supported authentication methods <a href="#supported-authentication-methods" id="supported-authentication-methods"></a>

- Basic auth
- OAuth2

## Related resources <a href="#related-resources" id="related-resources"></a>

Refer to [Nextcloud's API documentation](https://nextcloud-server.netlify.app/) for more information about the service.

Refer to [Nextcloud's user manual](https://docs.nextcloud.com/server/stable/user_manual/en/contents.html) for more information on installing and configuring Nextcloud.

## Using basic auth <a href="#using-basic-auth" id="using-basic-auth"></a>

To configure this credential, you'll need a [Nextcloud](https://nextcloud.com/) account and:

- Your **Web DAV URL**
- Your **User** name
- Your **Password** or an app password

To set it up:

1. To create your **Web DAV URL**: If Nextcloud is in the root of your domain: Enter the URL you use to access Nextcloud and add `/remote.php/webdav/`. For example, if you access Nextcloud at `https://cloud.n8n.com`, your Web DAV URL is `https://cloud.n8n.com/remote.php/webdav`.
    - If you have Nextcloud installed in a subdirectory, enter the URL you use to access Nextcloud and add `/<subdirectory>/remote.php/webdav/`. Replace `<subdirectory>` with the subdirectory Nextcloud's installed in.
    - The URL can also end in `/remote.php/dav/files/<user>`. Refer to [Web DAV URL formats](#web-dav-url-formats).
    - Refer to Nextcloud's [Third-party WebDAV clients](https://docs.nextcloud.com/server/stable/user_manual/en/files/access_webdav.html#third-party-webdav-clients) documentation for more information on constructing your WebDAV URL.
2. Enter your **User** name.
3. For the **Password**, Nextcloud recommends using an app password rather than your user password. To create an app password:
    1. In the Nextcloud Web interface, select your avatar in the top right and select **Personal settings**.
    2. In the left menu, choose **Security**.
    3. Scroll to the bottom to the **App Password** section and create a new app password.
    4. Copy that app password and enter it in n8n as your **Password**.

## Using OAuth2 <a href="#using-oauth2" id="using-oauth2"></a>

To configure this credential, you'll need a [Nextcloud](https://nextcloud.com/) account and:

- An **Authorization URL** and **Access Token URL**: These depend on the URL you use to access Nextcloud.
- A **Client ID**: Generated once you add an OAuth2 client application in **Administrator Security Settings**.
- A **Client Secret**: Generated once you add an OAuth2 client application in **Administrator Security Settings**.
- A **Web DAV URL**: This depends on the URL you use to access Nextcloud.

To set it up:

1. In Nextcloud, open your **Administrator Security Settings**.
2. Find the **Add client** section under **OAuth 2.0 clients**.
3. Enter a **Name** for your client, like `n8n integration`.
4. Copy the **OAuth Redirect URL** from n8n and enter it as the **Redirection URI**.
5. Then select **Add** in Nextcloud.
6. In n8n, update the **Authorization URL** to replace `https://nextcloud.example.com` with the URL you use to access Nextcloud. For example, if you access Nextcloud at `https://cloud.n8n.com`, the Authorization URL is `https://cloud.n8n.com/apps/oauth2/authorize`.
7. In n8n, update the **Access Token URL** to replace `https://nextcloud.example.com` with the URL you use to access Nextcloud. For example, if you access Nextcloud at `https://cloud.n8n.com`, the Access Token URL is `https://cloud.n8n.com/apps/oauth2/api/v1/token`.<br>

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p><strong>Pretty URL configuration</strong></p><p>The <strong>Authorization URL</strong> and <strong>Access Token URL</strong> assume that you've configured Nextcloud to use <a href="https://docs.nextcloud.com/server/latest/admin_manual/installation/source_installation.html#pretty-urls">Pretty URLs</a>. If you haven't, you must add <code>/index.php/</code> between your Nextcloud URL and the <code>/apps/oauth2</code> part, for example: <code>https://cloud.n8n.com/index.php/apps/oauth2/api/v1/token</code>.</p></div>
    
8. Copy the Nextcloud **Client Identifier** for your OAuth2 client and enter it as the **Client ID** in n8n.
9. Copy the Nextcloud **Secret** and enter it as the **Client Secret** in n8n.
10. In n8n, to create your **Web DAV URL**: If Nextcloud is in the root of your domain, enter the URL you use to access Nextcloud and add `/remote.php/webdav/`. For example, if you access Nextcloud at `https://cloud.n8n.com`, your Web DAV URL is `https://cloud.n8n.com/remote.php/webdav`.
    - If you have Nextcloud installed in a subdirectory, enter the URL you use to access Nextcloud and add `/<subdirectory>/remote.php/webdav/`. Replace `<subdirectory>` with the subdirectory Nextcloud's installed in.
    - The URL can also end in `/remote.php/dav/files/<user>`. Refer to [Web DAV URL formats](#web-dav-url-formats).
    - Refer to Nextcloud's [Third-party WebDAV clients](https://docs.nextcloud.com/server/stable/user_manual/en/files/access_webdav.html#third-party-webdav-clients) documentation for more information on constructing your WebDAV URL.

Refer to the Nextcloud [OAuth2 Configuration documentation](https://docs.nextcloud.com/server/latest/admin_manual/configuration_server/oauth2.html) for more detailed instructions.

## Web DAV URL formats

The **Web DAV URL** can end in one of these two forms:

- `/remote.php/webdav`, for example `https://cloud.n8n.com/remote.php/webdav`.
- `/remote.php/dav/files/<user>`, for example `https://cloud.n8n.com/remote.php/dav/files/<user>`. Replace `<user>` with your Nextcloud user ID.

If you have Nextcloud installed in a subdirectory, keep the subdirectory before `/remote.php` in both forms, for example `https://cloud.n8n.com/<subdirectory>/remote.php/dav/files/<user>`.

From n8n 3.6.0, the credential test, the **User** operations, and the **Share** operations work with a **Web DAV URL** that ends in `/remote.php/dav/files/<user>`. The credential test also checks the login. No n8n 2.x release includes these changes.

The **User** operations, the **Share** operations, the **Folder** > **Search** operation, and the **File** > **Update** operation with **By ID** need a **Web DAV URL** that ends in one of these two forms, not in a folder below them.

## Credential test

The basic auth credential test sends a WebDAV `PROPFIND` request to your **Web DAV URL**. The request needs a login, so the test fails with a wrong password. The test also fails when the **Web DAV URL** is only the server address, like `https://cloud.n8n.com`, without `/remote.php/webdav` or `/remote.php/dav/files/<user>`. The credential test checks the login from n8n 3.6.0. No n8n 2.x release includes this change.

The OAuth2 credential has no credential test.

## Allowed HTTP Request Domains

{% hint style="info" %}
**Feature availability**

The redirect check for **Allowed HTTP Request Domains** in the **Nextcloud** node is available from n8n 3.7.0. No n8n 2.x release includes it.
{% endhint %}

The **Nextcloud** node checks redirects against the **Allowed HTTP Request Domains** setting of its credential. This is an exception to the general rule in [Allowed HTTP request domains](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/understand-workflows/create-and-edit-credentials#allowed-http-request-domains), where the setting has no effect in the credential's own node.

- **All**: the node follows redirects to any host.
- **Specific Domains**: the node always allows the host of your **Web DAV URL**, also when it isn't in **Allowed Domains**. A redirect to any other host that isn't in **Allowed Domains** fails.
- **None**: doesn't block the **Nextcloud** node, and the node doesn't check redirects.

Only GET requests follow redirects, for example **File** > **Download**. A redirect that the setting blocks fails with an error that contains this text:

```text
Domain not allowed: This credential is restricted from accessing <host>. Only the following domains are allowed: <allowed-domains>
```

In most setups, the error starts with `Redirected request failed:` before this text. `<host>` is the host that Nextcloud redirects to. It can include a port. `<allowed-domains>` is the list of domains the node allows. To allow the redirect, add the host name to **Allowed Domains**, without the port.

## SSRF protection

If your n8n instance has `N8N_SSRF_PROTECTION_ENABLED` set to `true` and your Nextcloud server is on a private address, add the server to `N8N_SSRF_ALLOWED_HOSTNAMES` or `N8N_SSRF_ALLOWED_IP_RANGES`. Refer to [Allow access to internal services](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/security/enable-ssrf-protection#allow-access-to-internal-services).

## Common issues

Here are some common errors and issues with the **Nextcloud** credentials and steps to resolve or troubleshoot them.

### OAuth2 connection from Chrome fails with `State token does not match`

When you connect the OAuth2 credential from Chrome, the connection fails with `State token does not match`. This is a Nextcloud bug: in Chrome, the Nextcloud page that grants access sends the form twice. Refer to [nextcloud/server issue 62327](https://github.com/nextcloud/server/issues/62327). To connect, open n8n in Safari or Firefox and connect the credential from there.
