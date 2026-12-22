---
description: Approve promoted changes in n8n before they reach the environment's branch, using promotion reviews.
status: preview
layout:
  description:
    visible: false
---

# Promotion reviews

A promotion review lets someone approve promoted changes on the source instance before they reach the branch of the environment. Instances that apply from that environment get the changes only after approval.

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

## How promotion reviews work

You turn on promotion reviews on the environment you promote to. Each promote then opens a review instead of changing the environment's branch directly. Reviews appear in **Inbox** in the left menu of the source instance, where you inspect the changes and approve them.

An instance owner or admin controls reviews across the instance from the promotion reviews card: **Enable promotion reviews** turns them on or off, and **Require approval** can force them for every GitLab environment. See [Promotion reviews settings](#promotion-reviews-settings).

You can't add changes to an open review. If n8n finds an open review that includes your project in the target environment, **Changes to promote** shows **A review is open** instead of the changes. Once someone merges or closes the review, you can promote the project again. If you close the review in n8n, close its merge request on GitLab too, so it doesn't compete with the next promote.

Promoting the whole instance doesn't check for open reviews.

Who sees and approves a review depends on its project. A review appears in the **Inbox** for people with `promotions:readReviews` in its project, and approving needs `promotions:approveReviews` in that project. Instance owners and admins see and approve every review, and a review from an instance-level promotion needs an instance owner or admin. You can't approve a review that includes a promotion you ran, unless you're an instance owner or admin. See [Promotion permissions](promotion-permissions.md).

### Promotion reviews settings

The promotion reviews card in **Instance settings** > **Environments** controls reviews across the instance. Changing these settings needs `promotions:manageEnvironments`.

**Enable promotion reviews** turns reviews on or off for the whole instance. When it's off, every promote pushes directly to the environment's branch, with no review.

When it's on, **Require approval** decides how reviews apply:

- **Set per environment** (default): each environment uses its own review setting.
- **Always required:** n8n turns on and locks the review setting of every GitLab environment, so every promote to one opens a review. This applies to every way to promote, including API keys and the CLI. Generic Git environments keep their own setting, because n8n can't open reviews for Generic Git.

## Supported providers

Only GitLab supports promotion reviews at the moment. n8n opens a merge request and syncs it to **Inbox**, where you see a visual diff of the changed workflows instead of the raw files. Support for more Git providers is planned, as well as promotion reviews that don't depend on a Git host. With [Generic Git](git-based-promotion/generic-git.md), n8n can push each promote to a feature branch, and someone merges it on the Git host manually.

## Promotion reviews with GitLab

### Turn on promotion reviews

On the instance that promotes, edit the environment you promote to and turn on **Open a merge request in GitLab**.

Each promote then pushes a feature branch and opens a merge request into the environment's branch. The merge request appears as a promotion review in **Inbox**. **Inbox** lists only merge requests that n8n opened.

### Review and approve a promotion

1. On the instance that promoted the changes, select **Inbox** in the left menu. Promotion reviews have a **Promotion** badge.
2. Open the review. The **Changes** tab shows each changed workflow and dependency. **Before** is the environment's branch, and **After** is the review.
3. Select **Approve and merge**. n8n approves the merge request on GitLab, merges it, and deletes its branch. You can't undo this.

### When you can't approve and merge

n8n disables **Approve and merge** when:

- A reviewer requested changes on GitLab.
- The merge request has conflicts.
- Someone pushed new commits since you loaded the review.

GitLab can also reject the merge, for example when a required pipeline hasn't passed. n8n then shows GitLab's message. Resolve the cause on GitLab, then reload **Inbox**.

### Close a promotion review

To discard a promotion without merging it, open the review in **Inbox**, select **Close review**, and confirm. n8n closes the review in n8n only. The merge request stays open on GitLab, so close it there too.

### n8n acts as the token's user

n8n opens, approves, and merges merge requests as the GitLab user of the provider's access token, not as the n8n user who selects **Approve and merge**. n8n adds a note to the merge request with the name of the n8n user who approved it.

Because the same GitLab user opens and approves the merge request, GitLab approval rules that stop authors from approving their own merge requests block **Approve and merge**. Adjust the approval rules, or merge on GitLab.

### Review states

| State | Meaning |
|---|---|
| **Open** | The review waits for approval. |
| **Changes requested** | A reviewer asked for changes on GitLab. |
| **Merged** | The changes are on the environment's branch. |
| **Closed** | Someone closed the review without merging it. |

## Approve changes without promotion reviews

If promotion reviews aren't available for your setup, for example because you don't use GitLab, you can build an approval step as an n8n workflow. Use it for production changes in shared or high-impact projects.

A typical approval workflow:

1. Receives a change request from a developer through a webhook or an API call.
2. Notifies a reviewer, for example in Slack or by email.
3. Waits for the reviewer to approve, for example through an n8n form or an external system.
4. Deploys the approved change to the target instance.
5. Logs the result for your audit trail.

{% hint style="warning" %}
Secure the approval workflow itself. Require authentication on the webhook or API call that starts it. If step 3 uses a form or callback, authenticate that endpoint and verify that the submitter is an authorized reviewer. Give the API key the deploy step uses only the scopes it needs.
{% endhint %}

## Related resources

- [Environments](./)
- [Plan your environments](plan-your-environments.md)
- [Promote changes](promote-changes.md)
- [Apply changes](apply-changes.md)
- [Promotion permissions](promotion-permissions.md)
- [Git-based promotion](git-based-promotion/README.md)
- [Known limitations](known-limitations.md)
- [Upgrade from Environments (Classic)](upgrade-from-environments-classic.md)
- [GitLab](git-based-promotion/gitlab.md)
- [Workflow reviews](https://app.gitbook.com/s/rPN1zU5jaYNvwH7RzxqA/manage-workflows/workflow-reviews)
