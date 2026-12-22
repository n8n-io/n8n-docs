---
title: Deploy n8n in canvas-only mode
description: How the N8N_CANVAS_ONLY environment variable hides n8n's navigation and workflow settings to show only the workflow canvas.
layout:
  description:
    visible: false
---

# Deploy n8n in canvas-only mode

In canvas-only mode, when you open a workflow you see only that workflow's canvas. n8n hides controls that let you navigate away from it, such as the command bar.


{% hint style="info" %}
**Feature availability**

Canvas-only mode is available from n8n 2.15.0.
{% endhint %}

## Turn on canvas-only mode

Set `N8N_CANVAS_ONLY` to `true`:

```bash
export N8N_CANVAS_ONLY=true
```

Canvas-only mode applies to the whole instance. You can't turn it on for individual workflows or users.

## What changes in canvas-only mode

On the workflow details route, canvas-only mode hides:

- **The Canvas header.** The workflow name, breadcrumbs, save controls, and tags no longer show.
- **The left menu.** n8n's main navigation isn't visible.
- **Overlay elements.** The command bar and "Ask AI assistant" button are no longer shown.
- **Keyboard shortcuts.** The following keyboard shortcuts are disabled in canvas-only mode: **Ctrl/Cmd** + **s** (save), **Ctrl/Cmd** + **Alt** + **n** (create new workflow), **Ctrl/Cmd** + **p** (publish), **Ctrl/Cmd** + **u** (unpublish), **Ctrl/Cmd** + **k** (command bar)

n8n keeps the following visible:

- **The workflow canvas and its nodes.** You can still pan, zoom, and edit the workflow.
- **The tab bar** for switching between the editor, executions, and evaluations. It floats near the top of the screen instead of sitting inside the header.
- **The logs panel** to display execution logs of individual nodes.
- **The node creator panel.** The "Add a node" panel still opens from the canvas, repositioned to the top of the screen instead of below the header.

## Restrict what users can create in their personal space

In canvas-only mode, set `N8N_CANVAS_ONLY_PERSONAL_SPACE_SCOPE_DENY_LIST` to a comma-separated list of permissions to remove from the personal space owner role. Restart n8n to apply the change. The list doesn't affect team projects or instance roles.

From n8n 3.8.0, you can remove `projectVariable:create` to prevent members from creating [custom variables](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/code-in-n8n/define-custom-variables) in their personal space.

```bash
export N8N_CANVAS_ONLY=true
export N8N_CANVAS_ONLY_PERSONAL_SPACE_SCOPE_DENY_LIST=projectVariable:create
```

{% hint style="warning" %}
If n8n doesn't recognize an entry, it ignores the entire list. Upgrade to n8n 3.8.0 before adding `projectVariable:create` to an existing list.
{% endhint %}

## Related resources

* [Configure n8n](./)
