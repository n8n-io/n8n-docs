---
description: Who can promote, apply, and approve changes with Environments, and the promotion scopes you can assign to project roles.
status: preview
layout:
  description:
    visible: false
---

# Promotion permissions

Environments control who can promote, apply, and approve changes through a set of promotion scopes. Instance owners and admins hold every promotion scope. Project admins and editors can promote, apply, and review changes in their own projects, and you can assign the same project-level scopes to custom project roles.

{% hint style="info" %}
**Feature availability**

Environments are available on:

- **n8n Cloud:** Enterprise
- **Self-hosted:** Enterprise

Environments are available from n8n 2.47.0. This page covers Environments, not [Environments (Classic)](../use-source-control-and-environments/README.md), the current default source control feature.
{% endhint %}

{% hint style="info" %}
**Preview status**

Environments are in Preview and may change in future releases. Try them on test instances before you set them up for your production instances. For what Preview means, see [Understand feature availability](../understand-feature-availability.md#feature-maturity-preview-ga-deprecated-and-removed).
{% endhint %}

## Instance-level and project-level actions

Some promotion actions apply to the whole instance, and others apply within one team project.

Instance owners and instance admins can do everything, including the instance-level actions:

- Set up environments and providers.
- Promote or apply the whole instance.
- Add missing projects when they apply.
- See and approve every promotion review.

Project admins and project editors can act within the projects where they hold the role:

- Promote the changes in that project.
- Apply changes into that project.
- See and approve that project's promotion reviews.

Project viewers hold no promotion scopes. To grant the project-level actions without the full admin or editor role, use [custom project roles](../manage-users-and-access/set-permissions-and-roles-rbac/create-custom-project-roles.md).

## Promotion scopes

n8n controls promotion with eight scopes. The first four are instance-level and belong to instance owners and admins. The last four act within a project, so you can assign them to project roles.

| Scope | What it allows | Level |
|---|---|---|
| `promotions:manageEnvironments` | Create and change environments | Instance |
| `promotions:readEnvironments` | View environments | Instance |
| `promotions:manageProviders` | Create and change Git providers | Instance |
| `promotions:readProviders` | View Git providers | Instance |
| `promotions:promote` | Promote a project's changes to an environment | Project |
| `promotions:apply` | Apply an environment's changes into a project | Project |
| `promotions:readReviews` | See a project's promotion reviews in the Inbox | Project |
| `promotions:approveReviews` | Approve a project's promotion reviews | Project |

## Default roles

Promotion scopes come with the built-in roles:

- **Instance owner and instance admin:** all eight scopes, across every project.
- **Project admin and project editor:** `promotions:promote`, `promotions:apply`, `promotions:readReviews`, and `promotions:approveReviews`, in the projects where they hold the role.
- **Project viewer:** none.

Instance-level promote and apply, and adding missing projects on apply, stay with instance owners and admins. A project admin or editor can't run them, even through an API key.

## Custom project roles for promotions

To grant promotion access without the full project admin or editor role, add the project-level scopes to a [custom project role](../manage-users-and-access/set-permissions-and-roles-rbac/create-custom-project-roles.md). For example, a reviewer role holds **View reviews** and **Approve reviews** for one project.

Promotion scopes depend on other project permissions, which the role editor lists in each scope's tooltip:

- **Approve reviews** needs **View reviews**, because you can't approve a review you can't see.
- **Promote** also needs **View reviews**, **View** and **Export** on the project, **Export** on workflows, and **View** on folders and data tables.
- **Apply** also needs **View** and **Export** on the project, **Export** on workflows, and **View** on folders, data tables, and credentials. Writing each change also needs the matching folder and workflow permissions, and updating a credential's name, description, or expression fields needs **Edit** on credentials.

## Promotion reviews settings

The promotion reviews card in **Instance settings** > **Environments** controls reviews across the instance. Changing these settings needs `promotions:manageEnvironments`.

**Enable promotion reviews** turns reviews on or off for the whole instance. When it's off, every promote pushes directly to the environment's branch, with no review.

When it's on, **Require approval** decides how reviews apply:

- **Set per environment** (default): each environment uses its own review setting.
- **Always required:** n8n turns on and locks the review setting of every GitLab environment, so every promote to one opens a review. This applies to every way to promote, including API keys and the CLI. Generic Git environments keep their own setting, because n8n can't open reviews for Generic Git.

For how reviews work with each provider, see [Promotion reviews](promotion-reviews.md).

## Review visibility and approval

Who sees and approves a promotion review depends on the review's project:

- A review appears in the **Inbox** only for people with `promotions:readReviews` in its project. Instance owners and admins see every review.
- Approving needs `promotions:approveReviews` in the review's project. A review from an instance-level promotion needs an instance owner or admin.
- You can't approve a review that includes a promotion you ran, unless you're an instance owner or admin. In a project with a single admin or editor, an instance owner or admin approves that member's reviews.
- Anyone with `promotions:approveReviews` in the review's project can close any review there, including another member's. The requester can also close their own review.

For how reviews work end to end, see [Promotion reviews](promotion-reviews.md).

## Promotion scopes on API keys

Members can add `promotions:promote`, `promotions:apply`, and `promotions:readReviews` to their API keys. A key acts in every project where its owner's role allows the action, so it can promote only the projects its owner can promote. Promoting or applying the whole instance still needs an instance owner or admin.

Two details of the promotions API affect existing scripts:

- `PATCH /api/v1/promotions/settings` replaces `PUT`. Send only the settings you want to change, and n8n keeps the rest.
- Change details leave out any credential the caller can't read, and list it under `missingKeys`.

## Related resources

- [Environments](./)
- [Plan your environments](plan-your-environments.md)
- [Promote changes](promote-changes.md)
- [Apply changes](apply-changes.md)
- [Promotion reviews](promotion-reviews.md)
- [Protect a production instance](protect-a-production-instance.md)
- [Create custom project roles](../manage-users-and-access/set-permissions-and-roles-rbac/create-custom-project-roles.md)
- [Known limitations](known-limitations.md)
