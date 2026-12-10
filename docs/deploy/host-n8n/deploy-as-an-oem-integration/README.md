---
title: OEM deployment
description: >-
  Overview of OEM deployment - surfacing n8n's interface inside your own
  product's UI under an OEM agreement.
contentType: overview
nodeTitle: Deploy as an OEM integration
originalFilePath: hosting/oem-deployment/index.md
originalUrl: 'https://docs.n8n.io/hosting/oem-deployment'
url: 'https://docs.n8n.io/deploy/host-n8n/deploy-as-an-oem-integration'
layout:
  description:
    visible: false
---

# OEM deployment <a href="#oem-deployment" id="oem-deployment"></a>

OEM deployment lets you embed n8n's interface in your own product, so your users build and run workflows without leaving it. It requires a separate OEM agreement and n8n branding.

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/6kdIvlPPl0XWVn5z8UJh/" %}

n8n's OEM deployment option lets you embed and surface n8n's interface inside your own product's UI. This allows your users to build workflows, configure connections, and run workflow automation without leaving your product. n8n branding is required as part of an OEM integration.

This is distinct from [using n8n as a backend](../README.md), where workflows execute behind the scenes and end users never see n8n. In that model, your product calls n8n using a webhook or the [API](https://app.gitbook.com/s/r7wKI4I1BgdBCuq5Cvcx/n8n-api) to trigger workflows, and n8n behaves like any other self-hosted service in your infrastructure - your users never see any n8n UI. You can use n8n as a backend on all paid plans, and under the Community license, as long as only your backend communicates with n8n and end users don't access the n8n UI or configure workflows. No separate agreement is needed. OEM deployment is only necessary when you want your users to interact with the n8n editor directly.

## In this section

* [Prerequisites](prerequisites.md): guidance on CPU, memory, and database requirements for planning your deployment.
* [Managing workflows](manage-workflows.md): patterns for managing workflows across multiple users or organizations within an embedded deployment.
* [Token exchange](set-up-token-exchange.md): authenticate users from your own identity provider through iframe SSO and call n8n APIs on their behalf.

To configure a custom workflow template library for your users, see [Configure a custom workflow templates library](../configure-n8n/basic-configuration/configuration-examples/configure-a-custom-workflow-templates-library.md). To set OAuth credentials globally so your users can authenticate without seeing or entering client secrets, see [Credential overwrites](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/manage-credentials/credential-overwrites).

## Support <a href="#support" id="support"></a>

Contact [n8n support](mailto:support@n8n.io) using the email provided when you signed your OEM agreement. The [community forum](https://community.n8n.io/) is also available for general questions.

## Related resources

* [Host n8n](../)
* [Install options](../install-options/README.md)
* [Configure n8n](../configure-n8n/README.md)
* [Keep n8n running](../keep-n8n-running/README.md)
* [Understand the architecture](../understand-the-architecture/README.md)
* [Deploy with the AI starter kit](../deploy-with-the-ai-starter-kit.md)
* [Compare editions](../community-edition-features.md)
