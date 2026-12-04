---
title: Understand source control and environments
description: Understand how source control and environments work in n8n.
contentType: overview
hide:
  - toc
nodeTitle: Understand source control
originalFilePath: source-control-environments/understand/index.md
originalUrl: 'https://docs.n8n.io/source-control-environments/understand'
url: >-
  https://docs.n8n.io/administer/use-source-control-and-environments/understand-source-control
layout:
  description:
    visible: false
---

# Understand source control and environments <a href="#understand-source-control-and-environments" id="understand-source-control-and-environments"></a>

Environments (Classic) use Git-based source control to move work between n8n instances.

{% hint style="info" %}
**Feature availability**

Environments (Classic) are available on:

- **n8n Cloud:** Enterprise
- **Self-hosted:** Business, Enterprise

Environments (Classic) are available from n8n 1.1.0.

- You must be an n8n instance owner or instance admin to enable and configure source control.
- Instance owners and instance admins can push changes to and pull changes from the connected repository.
- Project admins can push changes to the connected repository. They can't pull changes from the repository.
{% endhint %}

{% hint style="info" %}
**New version available**

These pages cover Environments (Classic). For the new version, see [Environments](../environments/README.md). Environments are available on n8n Cloud Enterprise and self-hosted Enterprise. Environments are available from n8n 2.47.0. Environments are in Preview and may change in future releases. To compare the versions and upgrade an instance, see [Upgrade from Environments (Classic)](../environments/upgrade-from-environments-classic.md).
{% endhint %}

## Related resources

* [Use source control and environments](./)
* [Work with environments](work-with-environments.md)
* [Use Git in n8n](use-git-in-n8n.md)
* [Choose branching patterns](choose-branching-patterns.md)
* [Set up source control](set-up-source-control.md)
* [Push and pull changes](push-and-pull-changes.md)
* [Compare versions](compare-versions.md)
* [Move work between environments](move-work-between-environments.md)
* [Use environments programmatically with the public API](use-environments-via-api.md)
* [Tutorial: Create environments with source control](tutorial-create-environments-with-source-control.md)
