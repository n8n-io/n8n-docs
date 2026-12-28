---
title: External secrets
description: Use an external secrets vault with n8n.
contentType: howto
nodeTitle: Use external secret stores
originalFilePath: external-secrets.md
originalUrl: 'https://docs.n8n.io/external-secrets'
url: 'https://docs.n8n.io/administer/manage-credentials/use-external-secret-stores'
layout:
  description:
    visible: false
---

# External secrets <a href="#external-secrets" id="external-secrets"></a>

{% hint style="info" %}
**Feature availability**

External secrets are available on:

- **n8n Cloud:** Enterprise
- **Self-hosted:** Enterprise
{% endhint %}

n8n supports the following secret providers: 1Password (using [Connect Server](https://developer.1password.com/docs/connect/get-started/)), AWS Secrets Manager, Azure Key Vault, GCP Secrets Manager, HashiCorp Vault, and Infisical. n8n doesn't support [HashiCorp Vault Secrets](https://developer.hashicorp.com/hcp/docs/vault-secrets).

* From n8n 2.10.0 you can connect multiple vaults per secret provider. Older versions only support one vault per provider.
* From n8n 2.13.0, if enabled, project editors can use external secrets within their projects, and project admins can also manage project vaults.

Credentials stored in an external secrets store only resolve in credential fields, not in any other fields supporting expressions.

You can use an external secrets store to manage credentials[^1] for n8n.

n8n stores all credentials encrypted in its database, and restricts access to them by default. With the external secrets feature, you can store sensitive credential information in an external vault, and have n8n load it in when required. This provides an extra layer of security and allows you to manage credentials used across multiple [n8n environments](../use-source-control-and-environments/README.md) in one central place.

## Global vaults <a href="#global-vaults" id="global-vaults"></a>

By default, a secrets vault is **global**: users across the instance can use credentials that reference secrets from that vault.

In personal projects, only instance owners and admins can use secrets from global vaults in credentials.

## Project vaults <a href="#project-vaults" id="project-vaults"></a>

Instance admins can share a vault with a specific [project](../manage-users-and-access/organize-work-in-projects/README.md). Once you assign a vault to a project, only that project’s credentials can reference its secrets. You can choose to tie a vault to a single project or keep it global.

To change the vault scope:

1. In n8n, go to **Instance settings** > **External secrets**.
1. Find the vault you want to configure and select **Edit**.
1. Under **Share**, choose one of the following:
    - **Global**: Share this vault across your entire n8n instance. This allows credentials across the instance to reference these secrets.
    - **Project**: Restrict this vault to a specific project. Choosing a project limits secret access to only that project's credentials.
1. **Save** your configuration.

## Connect n8n to your secrets store <a href="#connect-n8n-to-your-secrets-store" id="connect-n8n-to-your-secrets-store"></a>

{% hint style="info" %}
**Secret values**

n8n only supports plaintext values for secrets, not JSON objects.
{% endhint %}

1. In n8n, go to **Instance settings** > **External secrets**.
1. Click **Add secrets vault**.
1. Enter a unique name for your vault. This will be the first segment when referencing this vault in a `{{ $secrets.<vault-name>... }}` expression in a credential.
1. Select one of the supported secret providers.
1. Enter the credentials for your provider. Refer to the provider-specific sections below for details.
1. **Save** your configuration.

As long as you keep this store connected, you can reference its secrets in credentials.

### 1Password <a href="#1password" id="1password"></a>

{% hint style="info" %}
**1Password Connect Server required**

n8n integrates with [1Password Connect Server](https://developer.1password.com/docs/connect/get-started/), a self-hosted API for machine access to 1Password. This isn't the same as a personal or team 1Password account. You must deploy and run a Connect Server to use this provider.
{% endhint %}

Provide your **Connect Server URL** and **Access Token**. The Connect Server URL is the address where your server is accessible (for example, `http://localhost:8080`). The Access Token is the token you created for the Connect Server integration.

n8n reads all vaults and items accessible to the token. Each 1Password item becomes a secret, with the item's fields accessible as properties. Use `{{ $secrets.<vault-name>.<item-title>.<field-label> }}` to access a specific field value.

### AWS Secrets Manager <a href="#aws-secrets-manager" id="aws-secrets-manager"></a>

Choose an authentication method:
* **IAM User:** Provide the **access key ID**, **secret access key**, and **region** for an IAM user.
* **Auto Detect:** n8n uses the AWS SDK default credential provider chain to find credentials automatically from the environment n8n is running in (for example, environment variables, a shared credentials file, or an EC2/ECS/EKS instance role). Use this if n8n already runs somewhere with AWS credentials available, so you don't have to manage a long-lived access key.

Whichever method you choose, the underlying IAM identity must have the `secretsmanager:ListSecrets`, `secretsmanager:BatchGetSecretValue`, and `secretsmanager:GetSecretValue` permissions.

{% hint style="warning"%}
**Auto Detect and secret scoping with Auto Detect**

n8n doesn't take any credentials input for that vault; it resolves whatever identity is available in its runtime environment. That means every vault you configure with Auto Detect on the same n8n instance shares one IAM identity and one set of permissions. You can't assign different IAM scopes (for example, restricting one vault to a project's secrets and another vault to a different project's secrets) to separate Auto Detect vaults.

If you need to scope secret access per vault, per project, or per team, use IAM User instead: create a separate IAM user and access key per vault, and attach an ARN-scoped policy to each one (see the restrictive ARN-scoped policy example in the section below). Auto Detect is best suited to a single global vault, or to setups where every project sharing that vault should have the same AWS access.
{% endhint %}

To give n8n access to all secrets in your AWS Secrets Manager, you can attach the following policy to the IAM user:

```json
{
	"Version": "2012-10-17",
	"Statement": [
		{
			"Sid": "AccessAllSecrets",
			"Effect": "Allow",
			"Action": [
				"secretsmanager:ListSecrets",
				"secretsmanager:BatchGetSecretValue",
				"secretsmanager:GetResourcePolicy",
				"secretsmanager:GetSecretValue",
				"secretsmanager:DescribeSecret",
				"secretsmanager:ListSecretVersionIds"
			],
			"Resource": "*"
		}
	]
}
```

You can also be more restrictive and give n8n access to select specific AWS Secret Manager secrets. You still need to allow the `secretsmanager:ListSecrets` and `secretsmanager:BatchGetSecretValue` permissions to access all resources. These permissions allow n8n to retrieve ARN-scoped secrets, but don't provide access to the secret values.

Next, you need set the scope for the `secretsmanager:GetSecretValue` permission to the specific Amazon Resource Names (ARNs) for the secrets you wish to share with n8n. Ensure you use the correct region and account ID in each resource ARNs. You can find the ARN details in the AWS dashboard for your secrets.

For example, the following IAM policy only allows access to secrets with a name starting with `n8n` in your specified AWS account and region:

```json
{
	"Version": "2012-10-17",
	"Statement": [
		{
			"Sid": "ListingSecrets",
			"Effect": "Allow",
			"Action": [
				"secretsmanager:ListSecrets",
				"secretsmanager:BatchGetSecretValue"
			],
			"Resource": "*"
		},
		{
			"Sid": "RetrievingSecrets",
			"Effect": "Allow",
			"Action": [
				"secretsmanager:GetSecretValue",
				"secretsmanager:DescribeSecret"
			],
			"Resource": [
				"arn:aws:secretsmanager:us-west-2:123456789000:secret:n8n*"
			]
		}
	]
}
```

For more IAM permission policy examples, consult the [AWS documentation](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access_iam-policies.html#auth-and-access_examples_batch).

### Azure Key Vault <a href="#azure-key-vault" id="azure-key-vault"></a>

{% hint style="info" %}
**Feature availability**

The **Azure Cloud** setting is available from n8n 2.35.0. Earlier versions connect to Azure Public Cloud only. Existing configurations continue to use Azure Public Cloud without changes.
{% endhint %}

Provide your **tenant ID**, **client ID**, and **client secret**. Refer to the Azure documentation to [register a Microsoft Entra ID app and create a service principal](https://learn.microsoft.com/en-us/entra/identity-platform/howto-create-service-principal-portal). n8n supports only single-line values for secrets.

Select the **Azure Cloud** environment that hosts your Key Vault. This sets the vault URL and the Microsoft Entra authority host:

| Azure Cloud | Vault URL suffix | Entra authority host |
|-------------|------------------|----------------------|
| **Azure Public Cloud** (default) | `vault.azure.net` | `https://login.microsoftonline.com` |
| **Azure US Government** | `vault.usgovcloudapi.net` | `https://login.microsoftonline.us` |
| **Azure China** | `vault.azure.cn` | `https://login.partner.microsoftonline.cn` |
| **Custom** | You provide the full URL | You provide the host |

For **Azure Public Cloud**, **Azure US Government**, and **Azure China**, provide your **Vault Name**. n8n builds the vault URL from the name and the selected cloud's suffix.

For **Custom**, provide the full **Vault URL** (for example, `https://my-vault.vault.usgovcloudapi.net`) instead of a vault name. You can also set an optional **Authority Host** (for example, `https://login.microsoftonline.us`) to authenticate against a different Microsoft Entra authority. Leave **Authority Host** empty to use the default (`https://login.microsoftonline.com`). Use **Custom** for setups such as Azure Stack or proxied environments.

### GCP Secrets Manager <a href="#gcp-secrets-manager" id="gcp-secrets-manager"></a>

Provide a **Service Account Key** (JSON) for a service account that has at least these roles: `Secret Manager Secret Accessor` and `Secret Manager Secret Viewer`. Refer to Google's [service account documentation](https://cloud.google.com/iam/docs/service-account-overview) for more information.

### HashiCorp Vault <a href="#hashicorp-vault" id="hashicorp-vault"></a>

Provide the **Vault URL** for your vault instance, and select your **Authentication Method**. Enter your authentication details. Optionally provide a namespace.

- Refer to the HashiCorp documentation for your authentication method:
	- [Token auth method](https://developer.hashicorp.com/vault/docs/auth/token)
	- [AppRole auth method](https://developer.hashicorp.com/vault/docs/auth/approle)
	- [Userpass auth method](https://developer.hashicorp.com/vault/docs/auth/userpass)
- If you use vault namespaces, you can enter the namespace n8n should connect to. Refer to [Vault Enterprise namespaces](https://developer.hashicorp.com/vault/docs/enterprise/namespaces) for more information on HashiCorp Vault namespaces.

#### Manual KV mount configuration <a href="#manual-kv-mount-configuration" id="manual-kv-mount-configuration"></a>

By default, n8n autodiscovers KV secret engines by reading `sys/mounts`. If your Vault token doesn't have access to `sys/mounts`, you can manually specify the KV engine mount path and version instead:

- **KV Mount Path**: The mount path of your KV secret engine (for example, `secret/`). When set, n8n skips `sys/mounts` autodiscovery and uses this path directly. Leave blank to use autodiscovery.
- **KV Version**: The KV engine version (`v1` or `v2`). Defaults to `v2`. Only applies when you specify a **KV Mount Path**.

Your Vault token still needs read and list access to the KV path itself. The following example shows a minimal Vault policy for a KV v2 mount at `secret/`:

```hcl
# Read and list secrets at the "secret/" KV v2 mount <a href="#read-and-list-secrets-at-the-secret-kv-v2-mount" id="read-and-list-secrets-at-the-secret-kv-v2-mount"></a>
path "secret/data/*" {
  capabilities = ["read"]
}
path "secret/metadata/*" {
  capabilities = ["read", "list"]
}
```

For KV v1, you only need a single policy path:

```hcl
# Read and list secrets at the "kv/" KV v1 mount <a href="#read-and-list-secrets-at-the-kv-kv-v1-mount" id="read-and-list-secrets-at-the-kv-kv-v1-mount"></a>
path "kv/*" {
  capabilities = ["read", "list"]
}
```

### Infisical <a href="#infisical" id="infisical"></a>

{% hint style="info" %}
**Feature availability**

Infisical secrets management support is available from n8n 2.26.0.
{% endhint %}


To connect Infisical, provide the following:

- **Site URL**: the base URL of your Infisical instance. Defaults to `https://app.infisical.com`. Change it only if you're self-hosting Infisical.
- **Project ID**: the ID of the Infisical project to read secrets from.
- **Environment**: the environment slug, for example `dev`, `staging`, or `prod`.
- **Secret Path**: the path within the project to read secrets from. Defaults to `/`.
- **Authentication Method**: choose **Universal Auth** (recommended) or **Access Token**.

n8n recommends Universal Auth, which uses an Infisical [Machine Identity](https://infisical.com/docs/documentation/platform/identities/machine-identities). Tokens refresh automatically before they expire.

In Infisical, grant the Machine Identity a role with permission to read secrets in the target project. The built-in **Viewer** role works, or you can create a custom role that grants the `secrets` permissions **Read Value** and **Describe Secret** on the target environment and secret path. See Infisical's [project role docs](https://infisical.com/docs/documentation/platform/access-controls/role-based-access-controls).

{% tabs %}
{% tab title="Universal Auth" %}
Provide:

- **Client ID**: the machine identity's Client ID.
- **Client Secret**: the machine identity's Client Secret.

In Infisical, create a machine identity, attach it to the project with the role described above, then copy the Client ID and Client Secret. See Infisical's [Universal Auth docs](https://infisical.com/docs/documentation/platform/identities/universal-auth).
{% endtab %}

{% tab title="Access Token" %}
Provide:

- **Access Token**: the token issued inside the machine identity.

In Infisical, create a machine identity, attach it to the project with the role described above, then click on `Add Auth Method` and select `Token Auth`. See Infisical's [Token auth docs](https://infisical.com/docs/documentation/platform/identities/token-auth).
{% endtab %}
{% endtabs %}

## Connect n8n to your secrets store from a config file

<!--
TODO before merging: add a "Feature availability" hint here once this ships,
following the style guide's version convention:

{% hint style="info" %}
**Feature availability**

Configuring external secrets vaults from a config file is available from n8n X.Y.Z.
{% endhint %}

Fill in the real n8n version number the feature ships in. Don't merge this
page with the placeholder still in place.
-->

Instead of adding a vault through **Settings** > **External Secrets**, you can declare one or more vaults in a JSON file. On startup, n8n creates, updates, or removes them automatically. This is useful for infrastructure-as-code deployments, where you want your vault configuration to live alongside the rest of your n8n deployment config instead of being a manual setup step.

Set [`N8N_EXTERNAL_SECRETS_CONFIG_FILE`](../../deploy/host-n8n/configure-n8n/basic-configuration/use-environment-variables/external-secrets.md) to the path of a JSON file. On startup, n8n reads the file and applies it:

```json
{
  "connections": [
    {
      "key": "vault-prod",
      "type": "vault",
      "isEnabled": true,
      "projectIds": [],
      "settings": {
        "url": "https://vault.example.com",
        "authMethod": "appRole",
        "roleId": "59d6d1ca-47bb-4e7e-a40b-8be3bc5a0ba8",
        "secretId": { "fromEnv": "VAULT_PROD_SECRET_ID" }
      }
    }
  ]
}
```

Each entry in `connections` has:

- **`key`**: A unique name for the vault. This is the same name you'd otherwise enter when adding a vault through the UI, and it's the first segment in a `{{ $secrets.<vault-name>... }}` expression.
- **`type`**: One of `awsSecretsManager`, `azureKeyVault`, `gcpSecretsManager`, `vault`, `infisical`, or `onePassword`.
- **`isEnabled`** (optional, defaults to `true`): Whether n8n should connect to this vault.
- **`projectIds`** (optional, defaults to `[]`): A list of [project](../manage-users-and-access/set-permissions-and-roles-rbac/organize-work-in-projects.md) IDs to share this vault with. Leave empty to keep the vault global.
- **`settings`**: The provider-specific fields, using the same field names as the API. See the provider sections above ([1Password](#1password), [AWS Secrets Manager](#aws-secrets-manager), [Azure Key Vault](#azure-key-vault), [GCP Secrets Manager](#gcp-secrets-manager), [HashiCorp Vault](#hashicorp-vault), [Infisical](#infisical)) for the exact fields each provider needs.

Any `settings` value can be a literal string, or an object that tells n8n where to read the value from instead of storing it directly in the file:

- **`{ "fromEnv": "VARIABLE_NAME" }`**: Read the value from an environment variable at startup.
- **`{ "fromFile": "/path/to/file" }`**: Read the value from a file at startup. n8n trims leading and trailing whitespace from the file's contents.

Use `fromEnv` or `fromFile` for any secret value, for example a Vault AppRole `secretId`, or an AWS `secretAccessKey`. This keeps the raw secret out of the config file, so you can safely check the file into version control.

### Vaults created from a config file are read-only

A vault that n8n creates from a config file shows a **Managed by config file** badge in **Settings** > **External Secrets**. You can't edit, delete, activate, or share it from the UI or the internal API. To change it, edit the config file and restart n8n.

You can still test the connection or manually reload its secrets from the UI. Neither of those actions changes the vault's configuration.

If you remove an entry from the config file and restart n8n, n8n deletes that vault. If you edit an entry, n8n updates the vault to match on the next restart. n8n only ever creates, updates, or deletes vaults that came from the config file. It never touches a vault you created through the UI or the internal API, even if that vault shares the same name as an entry in your file. If a config file entry's `key` matches an existing UI-created vault's name, n8n refuses to start and reports the conflict, rather than overwriting it.

If the config file is invalid, for example an unknown `type`, or a `projectIds` entry that doesn't exist, n8n refuses to start. The startup error lists every problem in the file, not just the first one it finds.

### Multi-main deployments

In a [multi-main setup](../../deploy/host-n8n/configure-n8n/scaling/enable-queue-mode.md#multi-main-setup), every `main` instance applies the config file at startup, not only the leader. n8n uses a database lock so that only one instance applies it at a time, and every instance still refuses to start if the config file is invalid.

### Verify a config file vault through the Public API

You can use the [Public API](../../connect/n8n-api/README.md) to list vaults, get a vault's details, test a vault's connection, or trigger a secrets reload. Refer to the [Endpoint reference](../../connect/n8n-api/api-reference.md) for the External Secrets resource.

The Public API doesn't support creating, updating, or deleting vaults. The config file is the only way to manage config-file vaults. The UI and internal API remain the way to manage vaults you create there.

## Use secrets in n8n credentials <a href="#use-secrets-in-n8n-credentials" id="use-secrets-in-n8n-credentials"></a>

To use a secret from your store in an n8n credential:

1. Create a new credential, or open an existing one.
1. On the field where you want to use a secret:
	1. Hover over the field.
	1. Select **Expression**.
1. In the field where you want to use a secret, enter an expression[^2] referencing the secret name:
	```js
	{{ $secrets.<vault-name>.<secret-name> }}
	```
	`<vault-name>` is the one you entered when you added the store. Replace `<secret-name>` with the name as it appears in your vault.

## Using external secrets with n8n environments <a href="#using-external-secrets-with-n8n-environments" id="using-external-secrets-with-n8n-environments"></a>

n8n's [Source control and environments](../use-source-control-and-environments/README.md) feature allows you to create different n8n environments, backed by Git. The feature doesn't support using different credentials in different instances. You can use an external secrets vault to provide different credentials for different environments by connecting each n8n instance to a different vault or project environment.

For example, you have two n8n instances, one for development and one for production. In your secrets provider, create a project with two environments, development and production. Generate a token for each environment of your secrets provider. Use the token for the development environment to connect your development n8n instance, and the token for your production environment to connect your production n8n instance.

## Using external secrets in projects <a href="#using-external-secrets-in-projects" id="using-external-secrets-in-projects"></a>

You can share a vault with a project so that only that project's credentials can reference its secrets. Refer to [Project vaults](#project-vaults) for setup steps. Project-scoped vaults are available from n8n 2.11.0.

### Name secrets for each team or customer

When each team or customer has its own value for the same service, such as a separate Salesforce API key, give the secrets a consistent naming pattern. The pattern makes it clear which project a secret belongs to:

```
customer_a_salesforce_api_key
customer_b_salesforce_api_key
```

Reference the secret in the credential for that team's or customer's project:

```js
{{ $secrets.<vault-name>.customer_a_salesforce_api_key }}
```

For stricter separation, give each project its own [project vault](#project-vaults) instead of sharing one global vault. Credentials in one project then can't reference another project's secrets.

### Access for project roles <a href="#access-for-project-roles" id="access-for-project-roles"></a>

{% hint style="info" %}
**Feature availability**

Granting project editors and project admins access to external secrets is available from n8n 2.13.0. Before n8n 2.13.0, using external secrets in an [RBAC project](../manage-users-and-access/set-permissions-and-roles-rbac/README.md) required an [instance owner or instance admin](../manage-users-and-access/set-permissions-and-roles-rbac/understand-instance-roles.md) as a member of the project.
{% endhint %}

From n8n 2.13.0, instance owners and admins can grant [project editors](../manage-users-and-access/set-permissions-and-roles-rbac/understand-project-roles.md#project-editor) and [project admins](../manage-users-and-access/set-permissions-and-roles-rbac/understand-project-roles.md#project-admin) access to external secrets.

To enable this:

1. Go to **Instance settings** > **External secrets**.
1. Turn on **Enable external secrets for project roles**.

When enabled, **Project Editors** can:

-   View available external secret vaults shared with the project (in **Project** > **Settings**).
-   Use secrets from the project's vaults in credentials.

**Project Admins** get the same access, plus they can:

-   Create new vaults for the project (in **Project** > **Settings**).
-   Update and delete vaults assigned to the project.

{% hint style="info" %}
**Global vault access**

Global vaults created in **Instance settings** > **External secrets** are visible in **Project** > **Settings** but are read-only for project roles. Only instance admins can modify or delete global vaults.
{% endhint %}

### Custom roles <a href="#custom-roles" id="custom-roles"></a>

For more fine-grained access control, instance owners and admins can create a [custom project role](../manage-users-and-access/set-permissions-and-roles-rbac/create-custom-project-roles.md). Go to **Instance settings** > **Roles** > **Project roles** > **Create role**. In the list of permissions, configure:

- **Secrets vaults**: Controls vault management (view, create, edit, delete, and sync vaults).
- **Secrets**: Controls whether the role can use secrets in credential expressions.

Both permissions are independent. For example, a role may need only the **Secrets** permission to use secrets in credentials without managing vaults. Refer to [Secret vault scopes](../manage-users-and-access/set-permissions-and-roles-rbac/create-custom-project-roles.md#secret-vault-scopes) for the full list of available scopes.

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

### Secrets don't resolve in production <a href="#secrets-dont-resolve-in-production" id="secrets-dont-resolve-in-production"></a>

{% hint style="info" %}
**Feature availability**

Using external secrets in your own credentials, as a project editor or admin with [secrets access enabled](#access-for-project-roles), is available from n8n 2.13.0. The restriction below applies only to older versions or when the opt-in toggle is off.
{% endhint %}

In versions before n8n 2.13.0 (or when **Enable external secrets for project roles** is off), only instance owners and admins can resolve secrets at runtime. If an owner or admin updates another user's credential with a secrets expression, it may appear to work in preview but fail in production.

In this case, only use external secrets in credentials owned by an instance owner or admin.

See [Manage credentials](README.md) for other ways to secure and share credentials.

If you deploy n8n on AWS using the [terraform-aws-n8n](https://github.com/n8n-io/terraform-aws-n8n) module, see [Configure Enterprise features on AWS](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/install-options/use-a-cloud-provider/deploy-to-aws-with-terraform/use-enterprise-features-on-aws#external-secrets) for how to grant keyless access to AWS Secrets Manager.

[^1]: In n8n, credentials store authentication information to connect with specific apps and services. After creating credentials with your authentication information (username and password, API key, OAuth secrets, etc.), you can use the associated app node to interact with the service.
[^2]: In n8n, expressions allow you to populate node parameters dynamically by executing JavaScript code. Instead of providing a static value, you can use the n8n expression syntax to define the value using data from previous nodes, other workflows, or your n8n environment.

## Related resources

* [Manage credentials](./)
* [Share credentials securely](share-credentials-securely.md)
* [End-user credentials](end-user-credentials.md)
* [Credential overwrites](credential-overwrites.md)
* [Automatic OAuth client registration](automatic-oauth-client-registration.md)
