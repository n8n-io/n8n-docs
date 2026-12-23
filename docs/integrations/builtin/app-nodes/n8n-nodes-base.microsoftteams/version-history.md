---
description: >-
  What changed in each node version of the Microsoft Teams node, and what to
  check when you move a workflow to a newer node version.
layout:
  description:
    visible: false
---

# Microsoft Teams node version history

This page lists what changed in each node version of the [**Microsoft Teams**](../n8n-nodes-base.microsoftteams.md) node. Newest node version first. Each entry lists only what changed from the previous node version. Each **Upgrade from** note says what to check in the new node when you [move to a newer node version](../../node-versions.md#move-to-a-newer-node-version).

This history starts at node version 2.1. It doesn't cover node versions 1, 1.1, and 2.

## Node version 2.1

Available from n8n 3.7.0. Default for new nodes.

These changes apply to the Chat Message **Send and Wait for Response** operation with **Response Type** set to **Custom Form**.

* **Breaking**: a **Dropdown** element with **Multiple Choice** turned on doesn't carry over. Rebuild it as a **Checkboxes** element.
* **Output changed**: the node returns each form answer in the `data` field under the element's **Custom Field Name**. An element without a **Custom Field Name** uses its **Label**. Node version 2 uses the element's **Field Name**.
* **Added**: **Custom Field Name** in **Form Elements**, for every element type except **Custom HTML** and **Hidden Field**. It's the name of the field, used in input attributes and referenced by the workflow.
* **Renamed**: in **Form Elements**, **Field Name** becomes **Label**, the text above the input field. In a **Hidden Field** element, **Field Name** becomes **Custom Field Name**.
* **Removed**: **Multiple Choice** in **Dropdown** elements. To let users select several options, use a **Checkboxes** element.
* **Renamed**: in **Form Elements**, each element shows only its required settings. Add other settings, such as **Custom Field Name**, **Placeholder**, or **Required Field**, from the **Add Attributes** list. A setting with a value other than its default stays visible. Node version 2 shows every setting of an element.

**Upgrade from node version 2**: replace each **Dropdown** element that has **Multiple Choice** turned on with a **Checkboxes** element. If you set a **Custom Field Name**, update the expressions in later nodes that read the answer by its label.
