---
description: >-
  Choose between n8n Cloud and self-hosting, and learn about licenses and plans.
contentType: overview
nodeTitle: Choose how to use n8n
originalFilePath: choose-n8n.md
originalUrl: 'https://docs.n8n.io/choose-n8n'
url: 'https://docs.n8n.io/get-started/choose-how-to-use-n8n'
layout:
  description:
    visible: false
---

# Choose your n8n <a href="#choose-your-n8n" id="choose-your-n8n"></a>

n8n offers two primary deployment options: **n8n Cloud** (fully-managed) and **Self-hosted** (deploy on your own infrastructure). Choosing involves two decisions:

1. **Cloud or self-hosted?** Decide whether n8n manages the infrastructure or you do.
2. **Which plan or edition?** Within each option, pick the tier that has the features and limits you need.

This page helps with both.

<figure>
  <picture>
    <source
      srcset=".gitbook/assets/choose-your-n8n-diag-dark.png"
      media="(prefers-color-scheme: dark)"
    />
    <img
      src=".gitbook/assets/choose-your-n8n-diag-light.png"
      alt="Decision flowchart: n8n Cloud offers the Starter, Pro, and Enterprise plans; self-hosted offers the Community, Registered Community, Business, and Enterprise editions"
    />
  </picture>
  <figcaption>Choosing your n8n deployment option, plan, and edition</figcaption>
</figure>

{% hint style="info" %}
**Want to try n8n quickly?**

**Start with n8n Cloud** for instant access with no installation required.

[Start free trial](https://n8n.io/cloud/)
{% endhint %}

## Decision 1: Cloud or self-hosted <a href="#decision-1-cloud-or-self-hosted" id="decision-1-cloud-or-self-hosted"></a>

Use this guide to choose a deployment option:

| Your situation | Recommended option | Reason |
|----------------|-------------------|---------|
| Want to start right away | **n8n Cloud** | No installation needed |
| Don't have technical expertise | **n8n Cloud** | Fully managed, no setup or maintenance required |
| Need production-ready deployment | **Both options work** | Both n8n Cloud and self-hosted support production use |
| Don't want to manage infrastructure | **n8n Cloud** | n8n handles hosting, updates, and scaling |
| Need full control over deployment | **Self-hosted** | You control the environment and configuration |
| Have customized use cases | **Self-hosted** | Full control over deployment and configuration |
| Need enterprise features (SSO, environments, projects, etc.) | **Both options work** | Enterprise plans (paid) are available with both. See the [Enterprise Hub](enterprise-hub.md) |
| Have infrastructure and technical resources | **Self-hosted** | You can manage your own deployment |
| Want to run n8n for free | **Self-hosted (Community edition)** | Free with almost the complete feature set |

For specific feature availability across different plans, see the [pricing page](https://n8n.io/pricing/).

### Pros and cons comparison <a href="#pros-and-cons-comparison" id="pros-and-cons-comparison"></a>

| Aspect | n8n Cloud | Self-hosted |
|--------|-----------|-------------|
| **Setup & Deployment** |
| Installation | ✅ No installation needed | ❌ Requires setup (npm, Docker, or server) |
| Technical expertise | ✅ None required | ❌ Required for installation and configuration |
| **Infrastructure Management** |
| Hosting | ✅ Fully hosted by n8n | ❌ You must provide and manage infrastructure |
| Maintenance | ✅ Handled by n8n | ❌ Your responsibility |
| **Control & Customization** |
| Deployment control | ❌ Managed by n8n | ✅ Full control over deployment |
| Customization | ❌ Limited to available options | ✅ Recommended for customized use cases |
| **Cost** |
| Free option | ⚠️ Free trial available | ✅ Free Community edition with most features |
| Paid options | ✅ Range of paid plans | ✅ Paid Business and Enterprise options available |
| **Features** |
| Core features | ✅ Included | ✅ Included in free Community edition |
| Enterprise features | ❌ Requires paid plans | ❌ Requires a paid plan (free Community limited) |
| **Use Cases** |
| Quick start | ✅ Ideal for getting started | ⚠️ Takes longer to set up |
| Production use | ✅ Supported | ✅ Recommended for production |
| Custom requirements | ⚠️ Limited customization | ✅ Recommended for customized use cases |

**Legend**: ✅ Advantage | ❌ Disadvantage | ⚠️ Mixed/depends on needs

For specific feature availability across different plans, see the [pricing page](https://n8n.io/pricing/).

## Decision 2: Choose a plan or edition <a href="#decision-2-choose-a-plan-or-edition" id="decision-2-choose-a-plan-or-edition"></a>

Once you've chosen a deployment option, pick a plan or edition. The [pricing page](https://n8n.io/pricing/) lists the definitive features, usage limits, and prices.

### Pick a plan for n8n Cloud <a href="#if-you-chose-n8n-cloud-pick-a-plan" id="if-you-chose-n8n-cloud-pick-a-plan"></a>

Every plan runs on the same underlying product with different features, usage limits, and computing power.

| Plan | Designed for |
|------|--------------|
| **Free trial** | Trying n8n Cloud with Pro features for 14 days |
| **Starter** | Individuals and small projects getting started |
| **Pro** | Power users and small teams that need higher limits, admin accounts, and insights |
| **Enterprise** | Organizations that need advanced security, scaling, and dedicated support |

For how to start a trial and upgrade, see [Try free then choose a plan](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/use-n8n-cloud/start-your-free-trial). For what each plan includes, see the [pricing page](https://n8n.io/pricing/).

### Pick a plan or edition for self-hosted n8n <a href="#if-you-chose-self-hosted-pick-an-edition" id="if-you-chose-self-hosted-pick-an-edition"></a>

Every self-hosted installation runs on the same underlying product. You can stick with the free Community edition indefinitely, or register for free to unlock extra features. For paid features, subscribe to a plan to get a license key that unlocks them.

| Edition / Plan | Cost | Designed for |
|---------|------|--------------|
| **Community** | Free | Self-hosting with almost the complete feature set |
| **Registered Community** | Free | Community plus folders, debug in editor, and custom execution data. Unlock by registering your email |
| **Business** | Paid (license key when you subscribe to Business plan) | Teams needing paid features like SSO, environments, and projects |
| **Enterprise** | Paid (license key when you subscribe to Enterprise plan) | Organizations needing the most advanced security, scaling, and governance |

For the differences between editions and how to register or license an instance, see [Compare plans and editions](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/community-edition-features). For what each plan includes, see the [pricing page](https://n8n.io/pricing/).

To register a Community edition instance for the extra free features, go to **Instance settings > Plan & usage** and select **Unlock**.

## Which features need a paid plan or edition <a href="#which-features-need-a-paid-plan-or-edition" id="which-features-need-a-paid-plan-or-edition"></a>

Some features require certain paid plan subscriptions, including:

- Custom variables
- Environments
- External secrets
- External storage for binary data
- Log streaming (standard logging is included)
- Multi-main mode (queue mode is included)
- Projects
- SSO (SAML, LDAP)
- Workflow and credential sharing
- Version control using Git

Feature availability changes over time and differs by plan and edition. For exactly what each plan and edition includes, the [pricing page](https://n8n.io/pricing/) is the definitive source. See also [Compare plans and editions](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/community-edition-features) for how the self-hosted plans and editions differ. For how your plan, platform, and n8n version determine access, and how maturity status (Preview, GA, deprecated, or removed) affects whether you can rely on a feature, see [Understand feature availability](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability).

## Getting started <a href="#getting-started" id="getting-started"></a>

Ready to begin?

- **[Get started with n8n Cloud](https://n8n.io/cloud/)** — sign up for instant access, then [choose a plan](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/use-n8n-cloud/start-your-free-trial)
- **[Get started with self-hosted](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n)** — installation and deployment guides, then [choose a plan or edition](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/community-edition-features)

For the current plans, editions, licenses, and prices, always check the [pricing page](https://n8n.io/pricing/).

## Related resources

* [n8n Docs](./)
* [Build your first workflow](build-your-first-workflow.md)
* [Build your first agent](build-your-first-agent.md)
* [Learning paths](learning-paths.md)
* [Key concept glossary](key-concept-glossary.md)
