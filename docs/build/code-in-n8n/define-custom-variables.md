---
title: Custom variables
description: Custom variables allow you to store and reuse values in n8n workflows.
contentType: howto
nodeTitle: Define custom variables
originalFilePath: code/variables.md
originalUrl: 'https://docs.n8n.io/code/variables'
url: 'https://docs.n8n.io/build/code-in-n8n/define-custom-variables'
layout:
  description:
    visible: false
---

# Custom variables <a href="#custom-variables" id="custom-variables"></a>

Use custom variables to store values once and reuse them across workflows.

{% hint style="info" %}
**Feature availability**

Custom variables are available on:

- **n8n Cloud:** Pro, Enterprise
- **Self-hosted:** Business, Enterprise

Project-scoped variables are available from n8n 1.118.0. Members can manage variables in their personal space from n8n 3.8.0.
{% endhint %}

## Variable scope and permissions

The scope determines who can create a variable and which workflows can use it.

| Scope | Who can create variables by default | Which workflows can use them |
| --- | --- | --- |
| **Global** | Instance owners and admins | All workflows on the instance |
| **Personal** | Instance owners, admins, and members in their own personal space | Workflows in that personal space |
| Team project | Project admins and editors | Workflows in that team project |

Personal and team project variables are project-scoped. All scopes share one variable limit per instance.

## Create variables <a href="#create-variables" id="create-variables"></a>

1. Open **Overview** > **Variables** and select **Create variable**.
2. Enter a **Key**, such as `REGION`. Use up to 50 letters (`A-Z`, `a-z`), numbers, or underscores. The key can't start with a number.
3. Enter a **Value** of up to 1,000 characters, such as `eu-west-1`.
4. For **Scope**, select **Global**, **Personal**, or the name of a team project. If you can't create global variables, n8n selects **Personal** by default.
5. Select **Save**.

You can also start from **Personal** > **Variables** or the **Variables** tab in a team project. n8n sets the scope to that project and hides the **Scope** field.

## Edit and delete variables <a href="#edit-and-delete-variables" id="edit-and-delete-variables"></a>

1. In **Overview** > **Variables**, check the **Scope** column to find the variable you want to change. To see only your personal variables, set the **Owner** filter to **Personal**.
2. Hover over the variable and select **Edit** or **Delete**. Your permissions for that scope determine which actions you can take.

## Use variables in workflows <a href="#use-variables-in-workflows" id="use-variables-in-workflows"></a>

Suppose you set `REGION` to `eu-west-1` in your personal space. In a workflow in that space, this expression[^1] returns `eu-west-1`.

```
{{ $vars.REGION }}
```

In the **Code** node, use [`$vars` in JavaScript](cookbook/built-in-methods-and-variables-examples/vars.md) to read the same value.

Variable values are strings. If a variable has no value, n8n returns `undefined`. Workflows don't automatically fail in this case.

{% hint style="info" %}
**Variable precedence**

If a project variable and a global variable share a key, `$vars` uses the project value in that project's workflows. For example, a personal `REGION` overrides the global `REGION` only in your personal space.
{% endhint %}

Workflows can read variables but can't change them. To change a value, edit it on the **Variables** tab. To store and update data within a workflow, use [workflow static data](cookbook/built-in-methods-and-variables-examples/getworkflowstaticdata.md).

[^1]: In n8n, expressions allow you to populate node parameters dynamically by executing JavaScript code. Instead of providing a static value, you can use the n8n expression syntax to define the value using data from previous nodes, other workflows, or your n8n environment.

## Related resources

* [Code in n8n](./)
* [Using the Code node](using-the-code-node.md)
* [Get coding help from AI](get-coding-help-from-ai.md)
* [Use built-in shortcuts](use-built-in-shortcuts.md)
* [Cookbook](cookbook/README.md)
