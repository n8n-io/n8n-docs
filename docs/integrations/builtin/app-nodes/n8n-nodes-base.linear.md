---
title: Linear node documentation
description: >-
  Learn how to use the Linear node in n8n. Follow technical documentation to
  integrate Linear node into your workflows.
contentType:
  - integration
  - reference
nodeTitle: Linear node documentation
originalFilePath: integrations/builtin/app-nodes/n8n-nodes-base.linear.md
originalUrl: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.linear'
url: 'https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.linear'
layout:
  description:
    visible: false
---

# Linear node <a href="#linear-node" id="linear-node"></a>

Use the Linear node to automate work in Linear, and integrate Linear with other applications. n8n has built-in support for a wide range of Linear features, including managing issues, comments, projects, initiatives, documents, and customers.

On this page, you'll find a list of operations the Linear node supports and links to more resources.

{% hint style="info" %}
**Credentials**

Refer to [Linear credentials](../credentials/linear.md) for guidance on setting up authentication.
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/6vuTxJwns2nA8U7V56ij/" %}

{% hint style="info" %}
**Feature availability**

Node version 2 of the Linear node is available from n8n 3.9.0. No n8n 2.x release includes it. For earlier node versions, refer to [Linear node version 1 operations](#linear-node-version-1-operations).
{% endhint %}

## Operations <a href="#operations" id="operations"></a>

These operations are available in node version 2:

* **Attachment**
    * **Create**: Attach a URL to an issue.
    * **Delete** an attachment.
    * **Get** an attachment.
    * **Get Many**: Get the attachments of an issue.
* **Comment**
    * **Create**: Add a comment to an issue. To reply to a comment, set **Parent Comment ID**.
    * **Delete** a comment.
    * **Get** a comment.
    * **Get Many**: Get the comments of an issue.
    * **Update** a comment.
* **Customer**
    * **Create** a customer.
    * **Delete** a customer.
    * **Get** a customer.
    * **Get Many**: Get a list of customers.
    * **Update** a customer.
* **Customer Need**: a customer's request, which you can link to an issue.
    * **Create** a customer need.
    * **Delete** a customer need.
    * **Get** a customer need.
    * **Get Many**: Get a list of customer needs.
    * **Update** a customer need.
* **Cycle**: Linear creates cycles from your team's cycle settings, so the node can't create or delete them.
    * **Archive** a cycle.
    * **Get** a cycle.
    * **Get Many**: Get a list of cycles.
    * **Update** a cycle.
* **Document**
    * **Create** a document. In **Additional Fields**, set exactly one of **Initiative**, **Issue**, **Project**, or **Team** as its container.
    * **Delete** a document.
    * **Get** a document.
    * **Get Many**: Get a list of documents.
    * **Update** a document.
* **Initiative**
    * **Archive** an initiative.
    * **Create** an initiative.
    * **Delete** an initiative.
    * **Get** an initiative.
    * **Get Many**: Get a list of initiatives.
    * **Update** an initiative.
* **Issue**
    * **Archive** an issue.
    * **Create** an issue.
    * **Delete** an issue.
    * **Get** an issue.
    * **Get Many**: Get a list of issues. Refer to [Filter issues](#filter-issues).
    * **Search**: Find issues that match a text query.
    * **Unarchive** an issue.
    * **Update** an issue.
* **Issue Relation**
    * **Create**: Link two issues as **Blocks**, **Duplicate**, **Related**, or **Similar**.
    * **Delete** an issue relation.
    * **Get Many**: Get a list of issue relations.
* **Label**
    * **Create** a label. To create a workspace label, leave **Team** empty.
    * **Delete** a label.
    * **Get** a label.
    * **Get Many**: Get a list of labels.
    * **Update** a label.
* **Project**
    * **Create** a project.
    * **Delete**: Move a project to the trash.
    * **Get** a project.
    * **Get Many**: Get a list of projects.
    * **Update** a project.
* **Project Milestone**
    * **Create** a project milestone.
    * **Delete** a project milestone.
    * **Get** a project milestone.
    * **Get Many**: Get the milestones of a project.
    * **Update** a project milestone.
* **Project Update**
    * **Archive** a project update.
    * **Create** a project update.
    * **Get** a project update.
    * **Get Many**: Get the updates of a project.
    * **Update** a project update.
* **Release**
    * **Create** a release in a release pipeline.
    * **Delete** a release.
    * **Get** a release.
    * **Get Many**: Get a list of releases.
    * **Update** a release.
* **Team**
    * **Get** a team.
    * **Get Many**: Get a list of teams.
* **Team Membership**
    * **Add Member**: Add a user to a team.
    * **Get Many**: Get the memberships of a team.
    * **Remove Member**: Remove a user from a team. This operation needs the team membership ID, not the user ID. Use **Get Many** to find it.
* **User**
    * **Get** a user.
    * **Get Current**: Get the user that the credential belongs to.
    * **Get Many**: Get a list of users.
* **View**
    * **Create** a view.
    * **Delete** a view.
    * **Get** a view.
    * **Get Many**: Get a list of views.
    * **Update** a view.
* **Workflow State**
    * **Get** a workflow state.
    * **Get Many**: Get a list of workflow states. You can filter them by team.

## Select an issue or other record <a href="#select-an-issue-or-other-record" id="select-an-issue-or-other-record"></a>

In node version 2, most fields that point to a Linear record, such as **Issue**, **Team**, or **Project**, let you choose how to identify it:

- **From List**: search for the record and select it. You can search issues by title or by identifier, such as `ENG-123`.
- **By ID**: enter the record's ID. Issues also accept the identifier.
- **By URL**: paste the URL of the issue, such as `https://linear.app/<workspace>/issue/ENG-123/<issue-title>`. Only issue fields have this option.

Some records don't have a list, such as comments, attachments, and project milestones. For these, enter the ID. You can get it from the output of a **Get Many** operation.

## Filter issues <a href="#filter-issues" id="filter-issues"></a>

In node version 2, the **Issue > Get Many** operation has these **Filters**. If you add more than one, the node returns only issues that match every filter.

| Filter | Returns |
|--------|---------|
| **Assignee**, **Cycle**, **Priority**, **Project**, **Project Milestone ID**, **State**, **Team** | Issues with the value you select |
| **Label Names or IDs** | Issues with at least one of the labels you select |
| **Created After**, **Created Before** | Issues created in the date range |
| **Updated After**, **Updated Before** | Issues last updated in the date range |
| **Due After**, **Due Before** | Issues due in the date range |

Date filters include the date you enter. For the created and updated filters, n8n uses the workflow's time zone unless the value has its own offset.

The **Get Many** and **Search** operations return up to 25 labels for each issue.

## Linear node version 1 operations <a href="#linear-node-version-1-operations" id="linear-node-version-1-operations"></a>

Existing workflows keep their node version and run as before. Node versions 1 and 1.1 support these operations:

* **Comment**
    * **Add Comment**: In node version 2, use **Comment > Create**.
* **Issue**
    * **Add Link**: In node version 2, use **Attachment > Create**.
    * **Create**
    * **Delete**
    * **Get**
    * **Get Many**
    * **Update**

To use the node version 2 operations in an existing workflow, add a new Linear node.

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>


[Browse Linear node documentation integration templates](https://n8n.io/integrations/linear) or [search all templates](https://n8n.io/workflows/)

## Related resources <a href="#related-resources" id="related-resources"></a>

n8n provides a trigger node for Linear. Refer to the [Linear Trigger node documentation](../trigger-nodes/n8n-nodes-base.lineartrigger.md) for more information.

Refer to [Linear's API documentation](https://linear.app/developers/graphql) for more information about the service.

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/96ifDzfcUuwOyYrubZUt/" %}
