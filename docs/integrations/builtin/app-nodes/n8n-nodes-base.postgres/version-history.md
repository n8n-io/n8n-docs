---
description: >-
  What changed in each node version of the Postgres node, and what to check
  when you move a workflow to a newer node version.
layout:
  description:
    visible: false
---

# Postgres node version history

This page lists what changed in each node version of the [**Postgres**](./) node. Newest node version first. Each entry lists only what changed from the previous node version. Each **Upgrade from** note says what to check in the new node when you [move to a newer node version](../../node-versions.md#move-to-a-newer-node-version).

Earlier node versions (1 to 2.7) and node version 2.9 aren't documented yet.

## Node version 2.8

Available from n8n 2.45.0.

* **Behavior changed**: in **Execute Query**, each expression in **Options** > **Query Parameters** provides one value, even when the value contains commas or is an empty string. To pass more than one value from a single expression, return an array. Plain text without expressions still splits on commas. In node version 2.7, a non-JSON value containing commas splits into multiple parameter values, and the node skips an empty string, shifting later values to earlier placeholders.
* **Behavior changed**: in **Execute Query**, an expression in **Options** > **Query Parameters** that resolves to `null` or a missing field sends SQL `NULL`. This also applies to missing elements in an array and to a **Query Parameters** field that contains only one expression. In node version 2.7, `null` in a comma-separated expression list becomes the text `null`, and the node skips missing fields and missing array elements, shifting later values. When **Query Parameters** contains only one expression that resolves to `null`, node version 2.7 stops with the error `Query Parameters must be a string of comma-separated values or an array of values`.

**Upgrade from node version 2.7**: check any **Execute Query** node whose **Query Parameters** field relies on an expression returning a comma-separated string to fill more than one placeholder. Return an array from that expression instead. Also check queries where an expression can resolve to an empty string, `null`, or a missing field, because node version 2.8 keeps each placeholder position and sends SQL `NULL` for `null` and missing values.
