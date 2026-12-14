---
contentType: reference
nodeTitle: Verification guidelines
originalFilePath: integrations/creating-nodes/build/reference/verification-guidelines.md
originalUrl: >-
  https://docs.n8n.io/integrations/creating-nodes/build/reference/verification-guidelines
url: >-
  https://docs.n8n.io/connect/create-nodes/build-your-node/reference/verification-guidelines
layout:
  description:
    visible: false
---

# Community node verification guidelines <a href="#community-node-verification-guidelines" id="community-node-verification-guidelines"></a>

{% hint style="info" %}
**Do you want n8n to verify your node?**

Follow these guidelines while building your node if you want to submit it for verification by n8n. Any user with verified community nodes enabled can discover and install verified nodes from n8n's nodes panel across all deployment types (self-hosted and n8n Cloud).
{% endhint %}


{% hint style="info" %}
**Upcoming Changes**

From May 1st 2026 you must publish **ALL** community nodes using a GitHub action and include a [provenance statement](https://docs.npmjs.com/generating-provenance-statements)
{% endhint %}

## Use the n8n-node tool <a href="#use-the-n8n-node-tool" id="use-the-n8n-node-tool"></a>

All verified community node authors should use the [`n8n-node` tool](../using-the-n8n-node-tool.md) to create and check their package. This helps n8n ensure quality and consistency by:

* Generating the expected package file structure
* Adding the required metadata and configuration to the `package.json` file
* Making it easy to lint your code against n8n's standards
* Allowing you to load your node in a local n8n instance for testing

## Node Types <a href="#node-types" id="node-types"></a>

* The node **MUST** not be an existing node, If your node is an iteration on an existing node create a pull request instead.
* n8n isn't accepting Logic or Flow control nodes at the moment.
* Each package should integrate one third-party service. Most packages that wrap multiple unrelated APIs or act as a proxy layer for several services don't qualify for verification. Submit each service as its own separate package.
* You can include a trigger node for the same service alongside the main node. Build the trigger node in the programmatic style, because the [declarative style](../../plan-your-node/choose-a-node-building-style.md) doesn't support triggers. A package can mix styles, so a declarative-style action node and a programmatic-style trigger node can live in the same package.

## Package source verification <a href="#package-source-verification" id="package-source-verification"></a>

* Verify that your npm package repository URL matches the expected GitHub repository.
* Confirm that the package author / maintainer matches between npm and the repository.
* Confirm that the git link in npm works and that the repository is public.
* Make sure your package has proper documentation (README, usage examples, etc.).
* Make sure your package license is MIT.
* Packages should be published from a GitHub action and include [provenance](https://docs.npmjs.com/generating-provenance-statements)

## No external dependencies <a href="#no-external-dependencies" id="no-external-dependencies"></a>

* Ensure that your package does **not** include any external dependencies to keep it lightweight and easy to maintain.

## Proper documentation <a href="#proper-documentation" id="proper-documentation"></a>

* Provide clear documentation, whether it’s a **README** on GitHub or links to relevant **API documentation**.
* Include usage instructions, example workflows, and any necessary authentication details.

## No access to environment variables or file system <a href="#no-access-to-environment-variables-or-file-system" id="no-access-to-environment-variables-or-file-system"></a>

* The code **must not** interact with environment variables or attempt to read/write files.
* Pass all necessary data through node parameters.

## Follow n8n best practices <a href="#follow-n8n-best-practices" id="follow-n8n-best-practices"></a>

* Maintain a clear and consistent coding style.
* Use **TypeScript** and follow n8n's [**node development guidelines**](../../overview.md).
* Ensure proper error handling and validation.
* Make sure the linter passes (in other words, make sure running `npx @n8n/scan-community-package n8n-nodes-PACKAGE` passes).

## Use English language only <a href="#use-english-language-only" id="use-english-language-only"></a>

* Both the node interface and all documentation must be in **English** only.
* This includes parameter names, descriptions, help text, error messages and **README** content.

## Official nodes and integration pages

An official node is a community node built and published by the company that owns the service it integrates with. Once n8n approves an official node, it gets a page on [n8n.io/integrations](https://n8n.io/integrations). It also gets access to the Verified Node Marketing Hub, where you can apply to collaborate with n8n on marketing initiatives. n8n can still verify non-official nodes, but they don't get an integration page or Hub access.

To submit an official node, select the **I am an official representative of this integration** checkbox when you submit your package in the [n8n Creator Portal](https://creators.n8n.io/nodes). n8n then looks at the following evidence together to confirm that the node comes from the company behind the service:

* **Email domain:** an email address connected to the node uses the service's domain. This can be the email on your Creator Portal account, the package author's email, or an npm maintainer's email, and they don't need to belong to the same person. For example, `you@acme.com` for a service at `acme.com`. A personal address, such as a Gmail address, doesn't provide evidence of a connection to the service.
* **npm scope:** you publish your package under the service's official npm organization. For example, `@acme/n8n-nodes-acme`. Anyone can publish an unscoped package such as `n8n-nodes-acme`, so an unscoped name doesn't show who owns it.
* **GitHub organization:** the repository in your package's provenance statement belongs to the service's official GitHub organization. For example, `github.com/acme/n8n-nodes-acme`, not a personal account such as `github.com/<your-username>/n8n-nodes-acme`.
* **Listing by the service:** the service lists your node on its own website or in its documentation. For example, an integrations page on `acme.com` that links to your package.

You don't need to match every point, but each one you match makes it easier for n8n to confirm your node as official.

## Related resources

* [Node building reference](./)
