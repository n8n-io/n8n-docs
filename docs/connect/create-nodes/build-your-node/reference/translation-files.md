---
description: Ship translations of your node's names, parameters, options, and credential fields inside your node package.
status: preview
layout:
  description:
    visible: false
---

# Translation files

Translation files let your node package ship its own translations of node names, descriptions, parameters, options, and credential fields. You write one JSON file for each node and each credential type, in one folder for each language.

{% hint style="info" %}
**Preview status**

Translation files in node packages are a Preview feature. The file format and the `n8n-node translations extract` command can change without a major version bump, so retest your translations after each n8n upgrade. Refer to [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

{% hint style="info" %}
**Feature availability**

Translation files in node packages are available from n8n 3.8.0 on self-hosted instances that run under an [OEM agreement](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/deploy-as-an-oem-integration) in [canvas-only mode](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/deploy-n8n-in-canvas-only-mode). They aren't available on n8n Cloud.
{% endhint %}

An instance shows your translations only when both of these are true:

* The instance runs in canvas-only mode (`N8N_CANVAS_ONLY=true`).
* The instance's locales folder (`N8N_LOCALES_DIR`) has a folder for the same language.

Every other instance, including n8n Cloud and a standard self-hosted instance, shows your node in English. The translation files do no harm there, so one package works on every instance.

## Where translation files go in your package

Put a `translations` folder in the root of your package. It has one folder for each language. Each language folder has a `nodes` folder and a `credentials` folder:

```text
n8n-nodes-github-issues/
├── credentials/
├── nodes/
├── package.json
└── translations/
	├── en/
	│	├── credentials/
	│	│	├── githubIssuesApi.json
	│	│	└── githubIssuesOAuth2Api.json
	│	└── nodes/
	│		└── githubIssues.json
	└── es/
		├── credentials/
		│	├── githubIssuesApi.json
		│	└── githubIssuesOAuth2Api.json
		└── nodes/
			└── githubIssues.json
```

The examples on this page use the GitHub Issues node that `n8n-node new` creates from the `declarative/github-issues` template.

| Part | Rule |
| ---- | ---- |
| Language folder | A language tag in its standard form, for example `es`, `de`, or `pt-BR`. Refer to [Choose your language folders](#choose-your-language-folders). |
| `en` folder | The English text of your node. The `n8n-node translations extract` command writes it. Don't edit it by hand. |
| Node file | `nodes/<node-name>.json`, where `<node-name>` is the `name` in your node's description, without the package name. For example, `githubIssues.json`, not `n8n-nodes-github-issues.githubIssues.json`. |
| Credential file | `credentials/<credential-name>.json`, where `<credential-name>` is the `name` of the credential type. For example, `githubIssuesApi.json`. |

These rules also apply:

* One file covers all versions of a node. If a version doesn't have a key, n8n ignores that key for that version.
* A trigger node is a separate node, so it needs its own file. For example, `githubIssuesTrigger.json`.
* You don't need an entry for the translations in `package.json`. The folders that exist decide which languages your package supports.

## Node translation file format

A node file has two sections:

* `header`: the node's name and description in the nodes panel.
* `nodeView`: the text of the node's parameters and options.

Each value is a string. Each key in `nodeView` is one flat string with dots. n8n doesn't read nested objects.

This is part of `translations/es/nodes/githubIssues.json`:

{% code title="translations/es/nodes/githubIssues.json" %}
```json
{
	"header": {
		"description": "Consulta incidencias de la API de GitHub",
		"displayName": "Incidencias de GitHub"
	},
	"nodeView": {
		"authentication.displayName": "Autenticación",
		"authentication.options.accessToken.displayName": "Token de acceso",
		"filters.displayName": "Filtros",
		"filters.options.state.displayName": "Estado",
		"filters.options.state.options.open.description": "Devuelve las incidencias con el estado \"open\"",
		"filters.options.state.options.open.displayName": "Abierta",
		"operation.displayName": "Operación",
		"operation.options.getAll.action": "Obtener varios comentarios de incidencias",
		"operation.options.getAll.displayName": "Obtener varios",
		"operation.resource.issue.options.getAll.action": "Obtener varias incidencias de un repositorio",
		"title.description": "El título de la incidencia",
		"title.displayName": "Título"
	}
}
```
{% endcode %}

A nested object does nothing. n8n skips a value that isn't a string:

```json
{
	"nodeView": {
		"title": {
			"displayName": "Título"
		}
	}
}
```

Write the key as one string:

```json
{
	"nodeView": {
		"title.displayName": "Título"
	}
}
```

### Header keys

| Key | Text |
| --- | ---- |
| `displayName` | The node's name in the nodes panel. n8n also uses it as the default name of a new node on the canvas, when the English default name is the same as the English node name. |
| `description` | The node's description in the nodes panel. |
| `defaultName` | The default name of a new node on the canvas. The file has this key only if your node's `defaults.name` differs from its `displayName`. |

### Parameter and option keys

Each key starts with the `name` of a parameter, not its display name.

| Key | Text |
| --- | ---- |
| `<parameter>.displayName` | The parameter's label. |
| `<parameter>.description` | The parameter's description. |
| `<parameter>.placeholder` | The parameter's placeholder. For a collection, this is the text on the button that adds a field. |
| `<parameter>.hint` | The hint below the parameter. |
| `<parameter>.multipleValueButtonText` | The text on the button that adds another value. |
| `<parameter>.addOptionalFieldButtonText` | The text on the button that adds an optional field. |
| `<parameter>.options.<value>.displayName` | The name of a dropdown option. `<value>` is the option's `value`. |
| `<parameter>.options.<value>.description` | The description of a dropdown option. |
| `<parameter>.options.<value>.action` | The action text of an operation in the nodes panel. |
| `<parameter>.options.<field>.displayName` | A field inside a collection. The field takes the same keys as a parameter, for example `filters.options.state.options.open.displayName`. |
| `<parameter>.options.<group>.displayName` | The name of a group in a fixed collection. |
| `<parameter>.options.<group>.values.<field>.displayName` | A field inside a group of a fixed collection. The field takes the same keys as a parameter. |

### Keys for a resource or an operation

A node can have more than one parameter with the same name. The GitHub Issues node has two parameters named `operation`: one for the **Issue** resource and one for the **Issue Comment** resource. Both have an option with the value `getAll`, but the English action text differs.

To translate each one, add the resource or the operation after the parameter name:

| Key | Applies to |
| --- | ---------- |
| `<parameter>.resource.<resource>.operation.<operation>.<rest>` | The parameter that shows for this resource and this operation. |
| `<parameter>.resource.<resource>.<rest>` | The parameter that shows for this resource. |
| `<parameter>.operation.<operation>.<rest>` | The parameter that shows for this operation. |
| `<parameter>.<rest>` | Every other case. |

n8n uses the first key in this order that has a value. In the example file:

* `operation.resource.issue.options.getAll.action` translates "Get many issues in a repository" for the **Issue** resource.
* `operation.options.getAll.action` translates "Get many issue comments" for every other resource.

The `n8n-node translations extract` command writes these keys for you where the English text differs.

## Credential translation file format

A credential file is one flat object with no sections. It uses the same keys as `nodeView`, without resource or operation keys.

{% code title="translations/es/credentials/githubIssuesApi.json" %}
```json
{
	"accessToken.displayName": "Token de acceso",
	"allowedDomains.description": "Lista de dominios permitidos separados por comas (admite comodines con *)",
	"allowedDomains.displayName": "Dominios permitidos",
	"allowedDomains.placeholder": "example.com, *.subdomain.com",
	"allowedHttpRequestDomains.description": "Controla con qué dominios se puede usar esta credencial en los nodos HTTP Request o GraphQL",
	"allowedHttpRequestDomains.displayName": "Dominios permitidos para HTTP Request",
	"allowedHttpRequestDomains.options.all.description": "Permite todas las solicitudes cuando se usa en el nodo HTTP Request o GraphQL",
	"allowedHttpRequestDomains.options.all.displayName": "Todos",
	"allowedHttpRequestDomains.options.domains.description": "Restringe las solicitudes a dominios específicos",
	"allowedHttpRequestDomains.options.domains.displayName": "Dominios específicos",
	"allowedHttpRequestDomains.options.none.description": "Bloquea todas las solicitudes cuando se usa en el nodo HTTP Request o GraphQL",
	"allowedHttpRequestDomains.options.none.displayName": "Ninguno"
}
```
{% endcode %}

The `allowedHttpRequestDomains` and `allowedDomains` keys belong to two fields that n8n adds to most credential types. They aren't in your credentials file, but users see them in your credential, so each credential file has its own copy of these keys.

The name of the credential type itself, for example "GitHub Issues API", stays in English.

## Write the English files with n8n-node

The `n8n-node translations extract` command writes the `en` folder for you. Run it in the root of your package:

```shell
npx n8n-node translations extract
```

The command compiles your package, reads each node and credential type that your `package.json` lists in `n8n.nodes` and `n8n.credentials`, and writes:

* `translations/en/nodes/<node-name>.json` for each node
* `translations/en/credentials/<credential-name>.json` for each credential type that has text

Each value is the English text. The keys are sorted, so the difference between two runs is small.

A node file also has the keys of parameters and options that n8n adds to your node, for example `requestOptions` and the **Custom API Call** option of a declarative-style node. Users see this text in your node, so translate these keys too.

If your node uses a credential type from another package, the command can't tell whether n8n adds **Custom API Call** to your node. It prints a message and leaves out the keys of this option. To translate the option, add these keys to your language file by hand:

* `resource.options.__CUSTOM_API_CALL__.displayName`
* `operation.options.__CUSTOM_API_CALL__.displayName`

Run the command again after each change to your node's text. The command:

* Rewrites the `en` folder, and deletes the English file of a node or a credential type that you removed.
* Never changes the files of other languages.
* Prints what your other languages need. Refer to [Messages from the extract command](#messages-from-the-extract-command).

### Messages from the extract command

| Message | What to do |
| ------- | ---------- |
| `<file> does not have these keys: <keys>` | The file of another language doesn't have these keys yet. Add them and translate the values. |
| `<file> does not exist. The type shows English text in this language.` | A language folder has no file for this node or credential type. Copy the file from `en` and translate it. |
| `<file> matches no node and no credential type of the package.` | The file name doesn't match a node or a credential type. Fix the name or delete the file. |
| `The node "<node>" uses the credential type "<credential>" of another package.` | The English file can be missing the keys of the **Custom API Call** option. Add the two keys that the message names to your language file and translate them. |
| `Keys with texts that the files cannot keep apart` | Parameters with the same name have different English text, and no resource or operation separates them. The command lists each key and its English texts and leaves the key out of the file, so the text stays in English. To translate it, add the key to your language file by hand. All parameters with that key then show the same translation. |

## Translate the files

1. Copy `translations/en` to a new language folder, for example `translations/es`.
2. Translate the values. Don't change the keys.
3. Keep each expression in `{{ }}` and each HTML tag with its attributes as it is. Translate all other text, including the text between an opening tag and its closing tag.

The GitHub Issues node has no value with a link. This example shows a hint with a link from another node:

```json
{
	"repository.hint": "Select a repository from the list, or <a href=\"https://docs.github.com\">enter its name</a>"
}
```

Translate only the text:

```json
{
	"repository.hint": "Selecciona un repositorio de la lista o <a href=\"https://docs.github.com\">escribe su nombre</a>"
}
```

Missing and empty values fall back like this:

* An empty value shows the English text.
* A key that you remove shows the English text.
* There's one exception. If you remove a key with a resource or an operation, n8n uses the next key in the order from [Keys for a resource or an operation](#keys-for-a-resource-or-an-operation) that has a value. For example, if you remove a key with a resource and an operation, n8n can show the translation of the key with only the resource. To keep the English text for that case, keep the key and set its value to an empty string.

## Build your package with translations

`n8n-node build` copies each language folder, apart from `en`, to `dist/translations`. It doesn't change the content of a file. n8n reads the files from there:

```text
dist/translations/es/nodes/githubIssues.json
dist/translations/es/credentials/githubIssuesApi.json
dist/translations/es/credentials/githubIssuesOAuth2Api.json
```

The `en` folder stays out of `dist`, because the English text is already in your node.

The build stops with an error in these cases:

| Error | Fix |
| ----- | --- |
| `The folder "translations/pt_BR" is not a language tag.` | Rename the folder to a language tag, for example `pt-BR`. |
| `Rename the folder "translations/es-mx" to "translations/es-MX".` | Use the standard letter case of the language tag. n8n reads only this form. |
| `<file> is not valid JSON` | Fix the JSON syntax of the file. |
| `<file> is not a JSON object.` | Wrap the content of the file in `{ }`. |

`n8n-node dev` copies a translation file each time you change it, without these checks.

The package template has `"files": ["dist"]` in `package.json`, so `dist/translations` is part of the package that you publish to npm.

## Choose your language folders

The name of your language folder must be the same as the name of the folder in the instance's locales folder, including letter case. n8n doesn't fall back from a regional language to its base language:

| Your package has | The instance has | Result |
| ---------------- | ---------------- | ------ |
| `es` | `es` | Spanish |
| `es` | `es-MX` | English |
| `es-MX` | `es` | English |
| `pt-BR` | `pt-BR` | Portuguese |

You can't know which folders an instance has. n8n recommends that you start with the base language tag, for example `es`, `de`, or `fr`. To also support a regional language such as `es-MX`, add a second folder with a full copy of the files.

## How instance operators can change your text

The operator of an instance can put their own file for your node into the instance's locales folder. For each key, the operator's text has priority over the text of your package. A key that only your file has still shows your text.

For example, an operator file with only `header.displayName` changes the name of your node. The parameters keep the translations of your package.

Operators can find the steps in [Translate the canvas-only editor](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/deploy-n8n-in-canvas-only-mode/translate-the-canvas-only-editor).

## Test your translations locally

The container that `n8n-node dev` starts by default doesn't run in canvas-only mode, so it shows your node in English. To see your translations, start your own n8n container in canvas-only mode and point `n8n-node dev` at it. You need Docker or Podman.

1. Create a locales folder with one folder for your language. The language folder can be empty:

	```shell
	mkdir -p "$HOME/n8n-locales/es"
	```

2. In the root of your package, start n8n in canvas-only mode with that locales folder and your package, and set the default language. Replace `<package-name>` with the `name` in your `package.json`:

	```shell
	docker run --rm -p 5678:5678 \
		-e N8N_DEV_RELOAD=true \
		-e N8N_CANVAS_ONLY=true \
		-e N8N_LOCALES_DIR=/locales \
		-e N8N_DEFAULT_LOCALE=es \
		-v "$HOME/n8n-locales:/locales" \
		-v "$PWD:/home/node/.n8n/custom/node_modules/<package-name>" \
		docker.n8n.io/n8nio/n8n:3.8.0
	```

	The image needs a version tag of n8n 3.8.0 or a newer version. The `latest` tag can point to an older version, which shows your node in English.

	Keep your package and the locales folder in your home folder. Docker Desktop and Colima share only some folders with containers by default, and a folder that they don't share shows up empty in the container.

3. In the root of your package, in a second terminal, run:

	```shell
	npx n8n-node dev --external-n8n
	```

4. Open `http://localhost:5678`, create the owner account, and open a new workflow. Search the nodes panel for the translated name of your node, then add the node. The nodes panel, the list of actions, and the node's parameters show your translations.

When the instance starts, the log has a line that starts with `Applied the node translations of the locale "es"`. The line ends with the number of keys in your package's files that match no parameter. This number is 0 when all your keys are correct.

When you change a translation file, `n8n-node dev` copies it and reloads your node. When you change the locales folder, restart n8n, because n8n reads that folder only at startup.

### When your node stays in English

| Check | Detail |
| ----- | ------ |
| Canvas-only mode | n8n ignores `N8N_LOCALES_DIR` unless `N8N_CANVAS_ONLY` is `true`. The log then has the line `Ignored N8N_LOCALES_DIR, because it has an effect only when N8N_CANVAS_ONLY is true.` |
| Language folder | The locales folder needs a folder with the same name as your language folder, including letter case. |
| User language | The user's language, or `N8N_DEFAULT_LOCALE`, must be that language. |
| File location | The files must be in `dist/translations` of your package. Run `n8n-node build`, or keep `n8n-node dev` running. |
| File name | The file name must be the node's `name` or the credential type's `name`. |
| File content | If a file isn't valid JSON, isn't a JSON object, or is larger than 10 MB, n8n skips it. The log then has a line that starts with `Skipped the translation file "<file>" of a node package`. |
| Keys | A key that matches no parameter has no effect. Run `n8n-node translations extract` and compare your file with the `en` file. |

## What stays in English

n8n doesn't translate these parts of a node:

* The subtitle below the node on the canvas, for example "getAll: issue".
* Options that your node loads at run time, for example with a `loadOptionsMethod` or a `listSearch` method.
* The modes of a resource locator parameter, with their names and placeholders.
* The name of a credential type.
* The activation message and the event description of a trigger node.
* The tool variant of your node that AI agents use.
* Error messages and execution data.
* Parameter names and option values. Workflows store them, so they never change.

## Related resources

* [Node building reference](./)
* [Using the n8n-node tool](../using-the-n8n-node-tool.md)
* [Credentials files](credentials-files.md)
* [Node UI elements](node-ui-elements.md)
* [Translate the canvas-only editor](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/deploy-n8n-in-canvas-only-mode/translate-the-canvas-only-editor)
