---
description: Access your environment's custom variables.
contentType: reference
nodeTitle: vars
originalFilePath: code/cookbook/builtin/vars.md
originalUrl: 'https://docs.n8n.io/code/cookbook/builtin/vars'
url: >-
  https://docs.n8n.io/build/code-in-n8n/cookbook/built-in-methods-and-variables-examples/vars
layout:
  description:
    visible: false
---

# `vars` <a href="#vars" id="vars"></a>

`$vars` gives a workflow read-only access to global [custom variables](../../define-custom-variables.md) and variables in its own project. If both scopes have the same key, `$vars` uses the project's value.

{% hint style="info" %}
**Feature availability**

`$vars` is available on:

- **n8n Cloud:** Pro, Enterprise
- **Self-hosted:** Business, Enterprise

Members can create variables in their personal space from n8n 3.8.0.
{% endhint %}

For example, [create a variable](../../define-custom-variables.md#create-variables) named `REGION` under **Personal** > **Variables**. In a workflow in your personal space, read its value in an expression or a **Code** node.

{% tabs %}
{% tab title="Expression" %}
```
{{ $vars.REGION }}
```
{% endtab %}

{% tab title="JavaScript (Run Once for All Items)" %}
```js
// Return the region as a single output item.
return [{ json: { region: $vars.REGION } }];
```
{% endtab %}

{% endtabs %}

Native Python doesn't support `_vars`. To use the value in Python, set a field with the expression in an **Edit Fields (Set)** node before the **Code** node. Then read that field from the input item.

{% hint style="info" %}
**`$vars` and `$env`**

Use `$vars` for custom variables you create in n8n. `$env` refers to [configuration environment variables](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/basic-configuration/use-environment-variables) for your n8n instance.
{% endhint %}

## Related resources

* [Built-in methods and variables examples](./)
