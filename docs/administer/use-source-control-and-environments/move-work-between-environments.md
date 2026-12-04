---
title: Copy work between environments
description: How to get changes from one environment into another.
contentType: howto
nodeTitle: Move work between environments
originalFilePath: source-control-environments/using/copy-work.md
originalUrl: 'https://docs.n8n.io/source-control-environments/using/copy-work'
url: >-
  https://docs.n8n.io/administer/use-source-control-and-environments/move-work-between-environments
layout:
  description:
    visible: false
---

# Copy work between environments <a href="#copy-work-between-environments" id="copy-work-between-environments"></a>

The steps to send work from one n8n instance to another are different depending on whether you use a single Git branch or multiple branches.

{% hint style="info" %}
**Feature availability**

Environments (Classic) are available on:

- **n8n Cloud:** Enterprise
- **Self-hosted:** Business, Enterprise

Environments (Classic) are available from n8n 1.1.0.
{% endhint %}

{% hint style="info" %}
**New version available**

These pages cover Environments (Classic). For the new version, see [Environments](../environments/README.md). Environments are available on n8n Cloud Enterprise and self-hosted Enterprise. Environments are available from n8n 2.47.0. Environments are in Preview and may change in future releases. To compare the versions and upgrade an instance, see [Upgrade from Environments (Classic)](../environments/upgrade-from-environments-classic.md).
{% endhint %}


## Single branch <a href="#single-branch" id="single-branch"></a>

If you have a single Git branch the steps to copy work are:

1. Push work from one instance to the Git branch.
1. Log in to the other instance to pull the work from Git. You can [automate pulls](#automatically-send-changes-to-n8n).

## Multiple branches <a href="#multiple-branches" id="multiple-branches"></a>

If you have more than one Git branch, you need to merge the branches in your Git provider to copy work between environments. You can't copy work directly between environments in n8n. 

A common pattern is:

1. Do work in your developments instance.
1. Push the work to the development branch in Git.
1. Merge your development branch into your production branch.	Refer to the documentation for your Git provider for guidance on doing this:  
	* [GitHub: Creating a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request)
	* [GitLab: Creating merge requests](https://docs.gitlab.com/ee/user/project/merge_requests/creating_merge_requests.html)
	* [Git: Basic branching and merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)
1. In your production n8n instance, pull the changes. You can [automate pulls](#automatically-send-changes-to-n8n).

## Automatically send changes to n8n <a href="#automatically-send-changes-to-n8n" id="automatically-send-changes-to-n8n"></a>

You can automate parts of the process of copying work, using the `/source-control/pull` API endpoint. Call the API after merging the changes:

```curl
curl --request POST \
	--location '<YOUR-INSTANCE-URL>/api/v1/source-control/pull' \
	--header 'Content-Type: application/json' \
	--header 'X-N8N-API-KEY: <YOUR-API-KEY>' \
	--data '{"force": true}'
```

This means you can use a GitHub Action or GitLab CI/CD to automatically pull changes to the production instance on merge.

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/niFQjDjbGJDJTKB57Z1s/" %}

## Related resources

* [Use source control and environments](./)
* [Understand source control](understand-source-control.md)
* [Work with environments](work-with-environments.md)
* [Use Git in n8n](use-git-in-n8n.md)
* [Choose branching patterns](choose-branching-patterns.md)
* [Set up source control](set-up-source-control.md)
* [Push and pull changes](push-and-pull-changes.md)
* [Compare versions](compare-versions.md)
* [Use environments programmatically with the public API](use-environments-via-api.md)
* [Tutorial: Create environments with source control](tutorial-create-environments-with-source-control.md)

