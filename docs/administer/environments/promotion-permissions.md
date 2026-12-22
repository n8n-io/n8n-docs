---
description: Who can promote, apply, and approve changes with Environments, and the promotion scopes you can assign to project roles.
status: preview
layout:
  description:
    visible: false
---

# Promotion permissions

Instance owners and admins can do every promotion action. Project admins and editors can promote, apply, and review changes in their own projects. To give these project actions to other people, add them to a custom project role. n8n controls each action through a permission called a promotion scope.

{% hint style="info" %}
**Feature availability**

Environments are available on:

- **n8n Cloud:** Enterprise
- **Self-hosted:** Enterprise

Environments are available from n8n 2.47.0. This page covers Environments, not [Environments (Classic)](../use-source-control-and-environments/README.md), the current default source control feature. Project-level promotion permissions are available from n8n 3.8.0. In earlier versions, only instance owners and instance admins can promote, apply, and review promotions.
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

Project viewers have no promotion scopes. To grant the project-level actions without the full admin or editor role, use [custom project roles](../manage-users-and-access/set-permissions-and-roles-rbac/create-custom-project-roles.md).

## Promotion scopes

n8n controls promotion with eight scopes. The first four are instance-level and belong to instance owners and admins. The last four act within a project, so you can assign them to project roles.

| Scope | Name in the role editor | What it allows | Level |
|---|---|---|---|
| `promotions:manageEnvironments` | — | Create and change environments | Instance |
| `promotions:readEnvironments` | — | View environments | Instance |
| `promotions:manageProviders` | — | Create and change Git providers | Instance |
| `promotions:readProviders` | — | View Git providers | Instance |
| `promotions:promote` | **Promote** | Promote a project's changes to an environment | Project |
| `promotions:apply` | **Apply** | Apply an environment's changes into a project | Project |
| `promotions:readReviews` | **View reviews** | See a project's promotion reviews in the Inbox | Project |
| `promotions:approveReviews` | **Approve reviews** | Approve a project's promotion reviews | Project |

## Default roles

Promotion scopes come with the built-in roles:

- **Instance owner and instance admin:** all eight scopes, across every project.
- **Project admin and project editor:** `promotions:promote`, `promotions:apply`, `promotions:readReviews`, and `promotions:approveReviews`, in the projects where they hold the role.
- **Project viewer:** none.

Instance-level promote and apply, and adding missing projects on apply, stay with instance owners and admins. A project admin or editor can't run them, even through an API key.

{% hint style="warning" %}
By default, every project admin and editor can approve the promotion reviews of other members in the same project. To limit who approves, give members a custom project role without **Approve reviews**.
{% endhint %}

## Custom project roles for promotions

To grant promotion access without the full project admin or editor role, add the project-level scopes to a [custom project role](../manage-users-and-access/set-permissions-and-roles-rbac/create-custom-project-roles.md). For example, a reviewer role has **View reviews** and **Approve reviews**.

Promotion scopes depend on other project permissions. The role editor lists them in each scope's tooltip. Select them in the same role:

- **Approve reviews** needs **View reviews**, because you can't approve a review you can't see.
- **Promote** also needs **View reviews**, because n8n checks for an open review before it promotes. It also needs **View** and **Export** on the project, **Export** on workflows, and **View** on folders and data tables.
- **Apply** also needs **View** and **Export** on the project, **Export** on workflows, and **View** on folders, data tables, and credentials. Writing each change also needs the matching folder and workflow permissions, and updating a credential's name, description, or expression fields needs **Edit** on credentials.

## Review visibility and approval

Changing the [promotion reviews settings](promotion-reviews.md#promotion-reviews-settings) needs `promotions:manageEnvironments`.

Who sees and approves a promotion review depends on the review's project:

- A review appears in the **Inbox** only for people with `promotions:readReviews` in its project. Instance owners and admins see every review.
- Approving needs `promotions:approveReviews` in the review's project. A review from an instance-level promotion needs an instance owner or admin.
- You can't approve a review that includes a promotion you ran, unless you're an instance owner or admin. If no other member of the project has `promotions:approveReviews`, an instance owner or admin approves the review.
- Anyone with `promotions:approveReviews` in the review's project can close any review there, including another member's. The requester can also close their own review.

For how reviews work end to end, see [Promotion reviews](promotion-reviews.md).

## Promotion scopes on API keys

Members can add `promotions:promote`, `promotions:apply`, and `promotions:readReviews` to their API keys. You can't add `promotions:approveReviews` to an API key, so approve reviews in n8n. A key acts in every project where its owner's role allows the action, so it can promote only the projects its owner can promote. Promoting or applying the whole instance still needs an instance owner or admin.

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
