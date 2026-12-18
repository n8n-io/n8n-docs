---
description: Show the n8n editor to your canvas-only users in their own language by supplying translation files and setting each user's language through the public API.
layout:
  description:
    visible: false
status: preview
tags:
  - tag: preview
    primary: true
---

# Translate the canvas-only editor

You can show the n8n editor to your canvas-only users in their own language: you supply the translation files, and you set each user's language through the public API.

{% hint style="info" %}
**Preview status**

Translations for the canvas-only editor are a Preview feature for OEM customers. The scripts, the file formats, and the API route can change without a major version bump, so pin your n8n version and retest your translations after each upgrade. Refer to [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#feature-maturity-preview-ga-deprecated-and-removed) for what Preview means.
{% endhint %}

{% hint style="info" %}
**Feature availability**

Translations for the canvas-only editor are available from n8n 3.8.0 on self-hosted instances that run under an [OEM agreement](../../deploy-as-an-oem-integration/README.md) in [canvas-only mode](../deploy-n8n-in-canvas-only-mode.md). They aren't available on n8n Cloud.
{% endhint %}

This guide is for operators who embed self-hosted n8n instances in their own product with `N8N_CANVAS_ONLY=true`. n8n ships English strings only. You own the translations.

## How canvas-only translations work

1. You put your translation files into one folder, the **locales folder**. Each language has its own nested folder.
2. You mount the locales folder into the n8n container and set `N8N_LOCALES_DIR` to its path.
3. At startup, n8n reads the locales folder and prepares the translated strings.
4. Each user sees the language you set for them through the public API. A user without a language sees the instance's default language.
5. Any string you don't translate shows in English.

The locales folder has a fixed layout:

```text
locales/
├── es/                                   one folder per language
│   ├── ui.json                           editor interface strings
│   ├── nodes/
│   │   ├── n8n-nodes-base.gmail.json     strings of one node
│   │   ├── n8n-nodes-base.gmailTrigger.json
│   │   └── @n8n/
│   │       └── n8n-nodes-langchain.agent.json   a scoped node type
│   └── credentials/
│       └── gmailOAuth2.json              strings of one credential type
└── pt-BR/
    └── ui.json
```

Every part is optional. A language folder with only `ui.json` works.

### Language folder names

Each language folder's name is its language code. It must be a valid language tag, for example `de`, `es`, `fr`, `pt-BR`, or `zh-Hans`.

| Folder name | Result |
| --- | --- |
| `es`, `pt-BR` | Accepted. |
| `pt-br` | Accepted as `pt-BR`. n8n logs a warning. |
| `pt_BR` | Skipped. n8n logs a warning with the correct form, `pt-BR`. |
| `en` | Ignored. n8n includes English. |

## Translate the editor interface

The editor has more than 14,000 strings. Canvas-only users only see about 3,300 of them. A script in the n8n repository extracts that subset, so you only translate what your users can see.

### Extract the canvas-only strings

You need Node.js 24 or later and Git. You don't need to install n8n's dependencies.

1. Clone the n8n source code at the version your instance runs:

	```sh
	git clone --depth 1 --branch n8n@<n8n-version> https://github.com/n8n-io/n8n.git
	cd n8n
	```

2. Run the `extract-canvas-only-keys` script on the English catalog of that version:

	```sh
	node scripts/i18n/extract-canvas-only-keys/extract-canvas-only-keys.mjs \
		packages/frontend/@n8n/i18n/src/locales/en.json > ui.en.json
	```

	The script prints the number of strings in its output and its input. Add `--warnings` to also print the places in the source code it can't follow.

`ui.en.json` is a flat JSON file with the English text of every string a canvas-only user can see:

```json
{
	"generic.cancel": "Cancel",
	"generic.save": "Save",
	"nodeCreator.searchBar.searchNodes": "Search nodes..."
}
```

Where the script can't be sure whether a string is visible, it includes it. You may translate a few strings your users never see.

A string can also be missing from the output when the editor builds its key at runtime. Your users then see that string in English. To translate it, copy its key from `en.json` into your `ui.json`. `ui.json` accepts any key from `en.json`.

For details, refer to the [extract-canvas-only-keys README](https://github.com/n8n-io/n8n/blob/master/scripts/i18n/extract-canvas-only-keys/README.md).

### Translate ui.json

1. Copy `ui.en.json` to `locales/<language-code>/ui.json`.
2. Translate the values. Don't change the keys.

Follow these rules for the values in `ui.json`:

- **Keep placeholders.** A string can contain a placeholder in braces, for example `"Delete {count} items"`. Keep the placeholder with the same name: `"Eliminar {count} elementos"`.
- **Keep plural forms.** A string with ` | ` has one form per count, for example `"{count} item | {count} items"`. Translate each form and keep the ` | `.
- **Keep links.** A value can link to another string, for example `"@:_reusableBaseText.cancel"`. Leave the link unchanged. To change its text, translate the key it links to.
- **Escape special characters.** `{`, `}`, `@`, and `|` have a special meaning. To show one as text, write it as `{'@'}`, for example `"info{'@'}example.com"`.
- **Don't leave a value empty.** To keep a string in English, remove its line.

## Translate a node that n8n maintains

Each node's strings live in their own file: the node name, its actions, its parameters, and its options. Only translate the nodes your users work with. A node without a file shows in English. The examples in this section use the Gmail node.

### Extract a node's English strings

The `extract-node-translations` script writes the English file for each node you select. It needs your instance's node list as input.

1. Get the input files from your running instance. Sign in to n8n in a browser as any user. In the same browser, open these two addresses and copy each page's full text into a new file, `nodes.json` and `credentials.json`:

	```text
	https://<your-n8n-host>/types/nodes.json
	https://<your-n8n-host>/types/credentials.json
	```

	These addresses need a signed-in session, so downloading them without signing in doesn't work. Don't save them as web pages. Each file must contain only the JSON text. If your instance sets `N8N_PATH`, add that path before `/types/`.

2. From the n8n source code you cloned for the editor strings, run the script. Select each node with `--node`:

	```sh
	node scripts/i18n/extract-node-translations/extract-node-translations.mjs \
		--nodes ./nodes.json \
		--includeCredentials --credentials ./credentials.json \
		--node n8n-nodes-base.gmail \
		--node n8n-nodes-base.gmailTrigger \
		--output ./translations-output
	```

	The script writes:

	```text
	translations-output/nodes/n8n-nodes-base.gmail.json
	translations-output/nodes/n8n-nodes-base.gmailTrigger.json
	translations-output/credentials/gmailOAuth2.json
	translations-output/credentials/googleApi.json
	translations-output/credentials/googleOAuth2Api.json
	translations-output/credentials/oAuth2Api.json
	```

Keep these points in mind when you select nodes:

- **The value of `--node` is the node type.** You can find it in a workflow's JSON, in the `type` field of a node.
- **A trigger node is a separate node.** The Gmail node and the Gmail Trigger node each have their own file. If you select a node but not its trigger node, the script prints the trigger node's type. Translate both, or the nodes panel shows the trigger's description in English.
- **Credential files are optional.** The script writes them only with `--includeCredentials` and `--credentials`. It writes one file per credential type the selected nodes use, plus one per parent type, because the credential form shows the parent types' fields.
- **Some nodes let users pick a credential type from a list,** for example the HTTP Request node. With `--includeCredentials`, the script writes a file for every credential type in that list. For the HTTP Request node, that's about 300 files.
- **Scoped node types get a nested folder.** For example, `@n8n/n8n-nodes-langchain.agent` gets `nodes/@n8n/n8n-nodes-langchain.agent.json`.
- **Without `--node`, the script writes a file for every node on your instance,** except tool variants of nodes.

For details, refer to the [extract-node-translations README](https://github.com/n8n-io/n8n/blob/master/scripts/i18n/extract-node-translations/README.md).

### Translate the node and credential files

1. Copy the `nodes` and `credentials` folders from the output folder to `locales/<language-code>/`, keeping the folder structure. Don't put an `en` folder into the locales folder you mount. n8n ignores it.
2. Translate the values. Don't change the keys.

A node file has a `header` section and a `nodeView` section:

```json
{
	"header": {
		"displayName": "Gmail",
		"description": "Consume the Gmail API"
	},
	"nodeView": {
		"resource.displayName": "Resource",
		"resource.options.message.displayName": "Message",
		"subject.displayName": "Subject",
		"subject.placeholder": "Hello World!",
		"messageId.displayName": "Message ID",
		"messageId.resource.draft.displayName": "Draft ID",
		"operation.resource.message.options.get.action": "Get a message",
		"operation.resource.draft.options.get.action": "Get a draft"
	}
}
```

The same file translated to Spanish:

```json
{
	"header": {
		"displayName": "Gmail",
		"description": "Usa la API de Gmail"
	},
	"nodeView": {
		"resource.displayName": "Recurso",
		"resource.options.message.displayName": "Mensaje",
		"subject.displayName": "Asunto",
		"subject.placeholder": "¡Hola mundo!",
		"messageId.displayName": "ID del mensaje",
		"messageId.resource.draft.displayName": "ID del borrador",
		"operation.resource.message.options.get.action": "Obtener un mensaje",
		"operation.resource.draft.options.get.action": "Obtener un borrador"
	}
}
```

A credential file has no sections, only the parameter keys:

```json
{
	"secret.displayName": "Secreto",
	"secret.description": "Valor que se envía en cada solicitud"
}
```

Follow these rules for the values in node and credential files:

- **Each value is plain text.** No character needs escaping, unlike in `ui.json`.
- **A key can target a resource or an operation.** A node can have several parameters with the same name, each for a different resource or operation. The `resource` or `operation` part after the parameter name makes the key specific, for example `messageId.resource.draft.displayName`. That string only shows for that resource or operation. The key without it, `messageId.displayName`, covers all other cases.
- **Keep expressions and HTML tags.** Don't change expressions such as `{{ $json.id }}`. Don't change HTML tags or their attributes, such as `<a href="..." target="_blank">`. Translate the text between an opening and a closing tag.
- **One file covers all versions of a node.** When a key's text differs between node versions and no resource or operation separates them, the script leaves the key out and prints it. To translate it, add the key by hand. Your translation then applies to every version.
- **`header.defaultName` is the name of a new node on the canvas.** The file only has this key when the default name differs from the node name.
- **Removed or empty values fall back to English,** with one exception: if you remove a key that targets a resource or an operation, n8n uses the translation of the general key instead. To keep the English text for such a key, set its value to an empty string.

When you translate a node, your users see:

- The translated name, description, and actions in the nodes panel.
- Translated labels, tooltips, placeholders, hints, options, and buttons in the node settings.
- The translated action as the name of a new node on the canvas, for example "Enviar un mensaje". A node without actions gets the translated default name. The node keeps that name, including for users with a different language.

## Translate a custom node you built

If you build your own nodes, ship their translations inside the node package. Every instance that installs the package then gets the translations, and you don't need to copy files for that node into the locales folder.

n8n reads a package's translations from the `translations` folder inside the package's `dist` folder. It has the same layout as a language folder in the locales folder, with one difference: a node file takes the node name without the package name.

```text
dist/
├── nodes/Example/Example.node.js
├── credentials/MyCustomCredentialApi.credentials.js
└── translations/
    └── es/                                     one folder per language
        ├── nodes/
        │   └── example.json                    the node's `name`
        └── credentials/
            └── myCustomCredentialApi.json      the credential type's `name`
```

`package.json` doesn't need an entry for the translations.

1. Get the English files. Install the package on an instance and run the `extract-node-translations` script with that instance's node list, as described in [Extract a node's English strings](#extract-a-nodes-english-strings). Select your node by its node type on that instance, for example `CUSTOM.example` for a package in the custom folder:

	```sh
	node scripts/i18n/extract-node-translations/extract-node-translations.mjs \
		--nodes ./nodes.json \
		--includeCredentials --credentials ./credentials.json \
		--node CUSTOM.example \
		--output ./translations-output
	```

2. In your node package, create a `translations` folder next to the `nodes` folder. Copy each English file into your language's folder and translate the values. Remove the package name from node file names: `CUSTOM.example.json` becomes `example.json`. The format and rules are the same as for [nodes that n8n maintains](#translate-the-node-and-credential-files).

	```text
	translations/es/nodes/example.json
	translations/es/credentials/myCustomCredentialApi.json
	```

3. Make the build copy the files to `dist/translations`. The n8n node CLI build (`n8n-node build`) doesn't copy them by default. If you use the TypeScript configuration that the CLI generates, add the folder to `include` in `tsconfig.json`, and make sure `resolveJsonModule` is `true`:

	```json
	"include": ["credentials/**/*", "nodes/**/*", "nodes/**/*.json", "translations/**/*.json", "package.json"]
	```

4. Build the package and check that the files are in `dist/translations`:

	```sh
	npx n8n-node build
	```

5. Install the package on your instance as usual.

Package translations follow these rules:

- **The language needs a folder in the locales folder.** n8n only loads a package's Spanish strings if your locales folder has an `es` folder. The folder can be empty, and it can also hold `ui.json`.
- **Use the same language code.** The language folder name in the package must match the language code on the instance, including letter case, for example `pt-BR`.
- **Files in the locales folder take priority.** If the locales folder has a file for the same node and language, n8n uses its translations. The package's strings only show for keys that file doesn't translate.
- **The files must be in the package's `dist` folder.** n8n finds the `translations` folder relative to the node file. A node file outside a `dist` folder, such as a `.node.js` file copied straight into the custom folder, gets no package translations.
- **Update translations when your node changes.** Extract the English files again and update your language files.

If you can't change a custom node's package, translate it with a file in the locales folder instead, as for [nodes that n8n maintains](#translate-a-node-that-n8n-maintains). Use the node type on your instance as the file name, for example `locales/es/nodes/CUSTOM.example.json`.

## Update translations when you upgrade n8n

English strings change between n8n versions. Before each upgrade, find the canvas-only strings that n8n added, changed, and removed, and update your `ui.json` files. A string you haven't updated shows in English or with its old translation. It doesn't break the editor.

To find the changes, extract the canvas-only strings of both versions, then compare the two lists with the `compare-translation-catalogs` script. You need Node.js 24 or later and Git.

1. Clone the old version, the new version, and the latest n8n source code into three folders next to each other. You need the latest source code because older releases don't include the comparison script:

	```sh
	git clone --depth 1 --branch n8n@<old-n8n-version> https://github.com/n8n-io/n8n.git n8n-old
	git clone --depth 1 --branch n8n@<new-n8n-version> https://github.com/n8n-io/n8n.git n8n-new
	git clone --depth 1 https://github.com/n8n-io/n8n.git n8n
	```

2. Extract the canvas-only strings of the old version:

	```sh
	cd n8n-old
	node scripts/i18n/extract-canvas-only-keys/extract-canvas-only-keys.mjs \
		packages/frontend/@n8n/i18n/src/locales/en.json > ../ui.en.old.json
	```

3. Extract the canvas-only strings of the new version:

	```sh
	cd ../n8n-new
	node scripts/i18n/extract-canvas-only-keys/extract-canvas-only-keys.mjs \
		packages/frontend/@n8n/i18n/src/locales/en.json > ../ui.en.new.json
	```

4. From the `n8n` folder, compare the two lists:

	```sh
	cd ../n8n
	node scripts/i18n/compare-translation-catalogs/compare-translation-catalogs.mjs \
		../ui.en.old.json ../ui.en.new.json > ../changes.json
	```

`changes.json` has three parts:

```json
{
	"added": { "<key>": "<new-text>" },
	"changed": { "<key>": { "old": "<old-text>", "new": "<new-text>" } },
	"removed": { "<key>": "<old-text>" }
}
```

- **`added`:** translate these strings and add them to your `ui.json`. A key can appear here even if the old version has it, when the string becomes visible in canvas-only mode.
- **`changed`:** update the translations of these strings. `old` is the English text your current translation matches.
- **`removed`:** canvas-only mode no longer shows these strings. You can remove them from your `ui.json`.

Both versions must be n8n 3.7.0 or later, because earlier versions don't include the `extract-canvas-only-keys` script. For an earlier version, compare the full English catalogs instead: run the script from the `n8n` folder with the two versions in place of the two files, and it downloads the catalogs from GitHub:

```sh
node scripts/i18n/compare-translation-catalogs/compare-translation-catalogs.mjs \
	<old-n8n-version> <new-n8n-version> > changes.json
```

For details, refer to the [compare-translation-catalogs README](https://github.com/n8n-io/n8n/blob/master/scripts/i18n/compare-translation-catalogs/README.md).

For node files, run `extract-node-translations` again with the new version's node list, and compare the output with the English files of the old version.

## Configure your deployment for translations

Set these environment variables on every n8n main instance, the containers that serve the editor and the API. Setting them on worker and webhook instances does no harm.

| Variable | Value | Description |
| --- | --- | --- |
| `N8N_CANVAS_ONLY` | `true` | Required. Without it, n8n ignores the locales folder and logs a warning. |
| `N8N_LOCALES_DIR` | For example, `/files/locales` | The path of the locales folder inside the container. |
| `N8N_DEFAULT_LOCALE` | For example, `es` | The language for users who have no language set. Defaults to `en`. If the locales folder doesn't have this language, n8n shows English and logs a warning. |

n8n doesn't watch the locales folder. Restart n8n after you change a file. n8n only needs read access to the folder.

### Mount the locales folder with Docker

Mount the locales folder as a read-only volume:

```sh
docker run -d --name n8n \
	-p 5678:5678 \
	-e N8N_CANVAS_ONLY=true \
	-e N8N_LOCALES_DIR=/files/locales \
	-e N8N_DEFAULT_LOCALE=es \
	-v n8n_data:/home/node/.n8n \
	-v "$(pwd)/locales:/files/locales:ro" \
	docker.n8n.io/n8nio/n8n
```

With Docker Compose:

```yaml
services:
  n8n:
    image: docker.n8n.io/n8nio/n8n
    environment:
      N8N_CANVAS_ONLY: 'true'
      N8N_LOCALES_DIR: /files/locales
      N8N_DEFAULT_LOCALE: es
    volumes:
      - n8n_data:/home/node/.n8n
      - ./locales:/files/locales:ro
```

### Provide the locales folder on Kubernetes

The locales folder has nested folders and can hold hundreds of files. Two approaches work well:

- **Build your own image.** Build an image from the n8n image and copy the locales folder into it. Every pod then has the same files, and each new version of your translations is a new image tag.

	```dockerfile
	FROM docker.n8n.io/n8nio/n8n:<n8n-version>
	COPY --chown=node:node locales /files/locales
	```

- **Use a volume.** Put the folder on a volume that every n8n pod mounts read-only, or fill an `emptyDir` volume from an init container that downloads your translations.

Set the variables and the mount on the container:

```yaml
env:
  - name: N8N_CANVAS_ONLY
    value: 'true'
  - name: N8N_LOCALES_DIR
    value: /files/locales
  - name: N8N_DEFAULT_LOCALE
    value: es
volumeMounts:
  - name: locales
    mountPath: /files/locales
    readOnly: true
```

Use the same files and variables on every pod. n8n doesn't support pods with different files: if they differ, a user can see different strings after each page load.

To apply changed files, restart all pods, for example with a rolling restart. While pods restart one after another, users can see old or English strings.

### Check that translations load

1. Read the n8n log after startup. n8n logs a warning for each folder name that isn't a language code and for each file it can't use, for example a file that isn't valid JSON. For each language, n8n also logs one `info` line that lists the node and credential files matching no installed type, and counts the keys matching no parameter.
2. Open the sign-in page. With `N8N_DEFAULT_LOCALE` set to your language, the page shows your translation.
3. Sign in, open a workflow, and add a node you translated.

A problem in a translation file never stops n8n. The affected strings show in English.

## Set each user's language with the public API

Canvas-only users have no settings page in n8n, so your product sets each user's language through n8n's public API. Do this when you create the user in n8n, and whenever the user changes their language in your product.

The locale API route is in Preview. It isn't listed in the n8n API reference, and it only exists on instances with `N8N_CANVAS_ONLY=true`.

### Get an access token with token exchange

Your product gets an access token for the public API through [token exchange](../../deploy-as-an-oem-integration/set-up-token-exchange.md#delegated-api-access-flow).

1. Mint a token with token exchange for a user with the admin role. The token gets its scopes from the user's role, so an admin token has both scopes the locale calls need:
	- `user:read`, to find a user by email.
	- `user:changeLocale`, to set a user's language.
2. Send the token in the `Authorization` header of each call: `Authorization: Bearer <access-token>`.

### Set a user's language by email

The call that sets the language needs the user's n8n ID. If your product only knows the user's email, make two calls.

1. Find the user by email. URL-encode the email (`@` becomes `%40`):

	```sh
	curl -s "https://<your-n8n-host>/api/v1/users/jay%40example.com" \
		-H "Authorization: Bearer $N8N_ACCESS_TOKEN"
	```

	The response contains the user's ID:

	```json
	{
		"id": "123e4567-e89b-12d3-a456-426614174000",
		"email": "jay@example.com"
	}
	```

2. Set the language with that ID:

	```sh
	curl -s -X PATCH \
		"https://<your-n8n-host>/api/v1/users/123e4567-e89b-12d3-a456-426614174000/locale" \
		-H "Authorization: Bearer $N8N_ACCESS_TOKEN" \
		-H "Content-Type: application/json" \
		-d '{ "locale": "es" }'
	```

	A successful response has no body.

Both calls in one shell script:

```sh
EMAIL="jay@example.com"
LOCALE="es"
BASE="https://<your-n8n-host>/api/v1"

# Look up the user's n8n ID by email
USER_ID=$(curl -sf -G "$BASE/users/$(jq -rn --arg e "$EMAIL" '$e|@uri')" \
	-H "Authorization: Bearer $N8N_ACCESS_TOKEN" | jq -r '.id')

# Set the user's language
curl -sf -X PATCH "$BASE/users/$USER_ID/locale" \
	-H "Authorization: Bearer $N8N_ACCESS_TOKEN" \
	-H "Content-Type: application/json" \
	-d "{ \"locale\": \"$LOCALE\" }"
```

A user's ID doesn't change. If your product stores it with the user, you only need the second call after that.

### Locale values and errors

| Request | Result |
| --- | --- |
| `{ "locale": "es" }`, and the locales folder has an `es` folder | The user sees Spanish. |
| `{ "locale": "pt-br" }`, and the locales folder has a `pt-BR` folder | n8n stores `pt-BR`. The user sees Portuguese. |
| `{ "locale": "en" }` | The user sees English. |
| `{ "locale": null }` | n8n removes the user's language. The user sees the default language. |
| A language without a folder | `400 Bad Request`. The user's language doesn't change. |
| An ID that no user has | `404 Not Found`. |
| An instance without `N8N_CANVAS_ONLY=true` | `404 Not Found`. |
| A token without the `user:changeLocale` scope | `403 Forbidden`. |

The user sees the new language the next time the editor page loads. If your product changes the language while the editor is open in an iframe, reload the iframe.

## What stays in English

These parts of the canvas-only editor stay in English, even with translations:

- Any string your files don't contain.
- Nodes without a translation file, and nodes that aren't installed, such as community node previews.
- Text a node loads from its service at runtime, for example the names of labels or folders.
- The subtitle under a node on the canvas, for example "send: message".
- Error messages and execution data.

## Things to know about canvas-only translations

- **Workflows don't depend on the language.** A workflow saved in one language opens and runs in every other language. Node names stay in the language a user created them in.
- **Editor strings are public.** n8n serves the contents of `ui.json` without sign-in, because the sign-in page needs them. Don't put confidential text in `ui.json`. Node and credential strings need a signed-in user.
- **n8n doesn't ship translation files.** You own your translations. Keep them in version control, next to the n8n version they match.
- **Search uses translated names.** Users find a node by the name the nodes panel shows. Searching for the English name doesn't find a translated node.
- **Old node versions can show mixed languages.** One file holds the keys of all versions of a node, so a string that only an old version has can stay in English.

## Related resources

* [Deploy n8n in canvas-only mode](../deploy-n8n-in-canvas-only-mode.md)
* [Deploy as an OEM integration](../../deploy-as-an-oem-integration/README.md)
* [Set up token exchange](../../deploy-as-an-oem-integration/set-up-token-exchange.md)
* [Timezone and localization environment variables](../basic-configuration/use-environment-variables/timezone-and-localization.md)
