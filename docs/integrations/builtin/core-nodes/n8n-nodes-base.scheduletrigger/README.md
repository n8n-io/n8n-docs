---
title: Schedule Trigger node documentation
description: >-
  Learn how to use the Schedule Trigger node in n8n. Follow technical
  documentation to integrate Schedule Trigger node into your workflows.
contentType:
  - integration
  - reference
priority: critical
nodeTitle: n8n-nodes-base.scheduletrigger
originalFilePath: integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/index.md
originalUrl: >-
  https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger
url: >-
  https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger
layout:
  description:
    visible: false
---

# Schedule Trigger node <a href="#schedule-trigger-node" id="schedule-trigger-node"></a>

Use the Schedule Trigger node to run workflows at fixed intervals and times. This works in a similar way to the Cron software utility in Unix-like systems.

{% hint style="info" %}
**You must publish the workflow**

If a workflow uses the Schedule node as a trigger, make sure that you save and publish the workflow.
{% endhint %}

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/ttmJg4aaEfjB4LyKpCzt/" %}

## Node versions

This page describes **node version 1.4**, the default for new **Schedule Trigger** nodes. Each node keeps the node version it was added with. You can find a node's version at the bottom of its **Settings** tab.

| Node version | Status | Available from | Change type | Summary |
| --- | --- | --- | --- | --- |
| [1.4](#node-version-1.4) | Default | n8n 2.36.0 | Added | Adds settings for executions missed while the instance is down. |
| [1.3](#node-version-1.3) | Supported | n8n 1.121.0 | Behavior changed | An interval out of range stops the trigger with an error. |
| [1.2](#node-version-1.2) | Supported | n8n 1.39.0 | Behavior changed | An empty **Trigger at Minute** counts as 0. |
| [1.1](#node-version-1.1) | Supported | n8n 0.233.0 | Behavior changed | Cron expressions use standard month and weekday numbers. |
| [1](#node-version-1) | Supported | n8n 0.199.0 | Initial | First node version. |

Status values:

* **Default**: new nodes get this version. Use it unless you have a reason not to.
* **Supported**: existing workflows run. You can't change the node version of an existing node in the editor. To use a newer node version, add a new node and set it up again.
* **Deprecated**: existing workflows run, but you can't add or edit a node on this version while your instance blocks deprecated nodes. Refer to [Deprecated and versioned nodes](../../deprecated-nodes.md).
* **Removed**: the node version no longer exists in current n8n releases.

### Choose a node version

* **New workflows**: use node version 1.4.
* **Existing workflows on node version 1 to 1.3**: to choose what happens with missed executions, add a new **Schedule Trigger** node on node version 1.4 and set the rules again. There are no **Security** or **Breaking** entries on the way.
    * Check that each interval is in range. From node version 1.3, a value out of range stops the trigger with an error when you publish the workflow.
    * The **Behavior changed** entries for node versions 1.1 and 1.2 don't apply from n8n 1.51.0, because all node versions run the same scheduling code. On an older n8n release, read them before you move a node version 1 workflow, because a **Custom (Cron)** month like `11` changes meaning.
* **Self-hosted instance on an older n8n release**: you can only use node versions available in your release. Compare your n8n version with the **Available from** column.

## Node parameters <a href="#node-parameters" id="node-parameters"></a>

These parameters apply to node version 1.4.

Add **Trigger Rules** to determine when the trigger should run.

Use the **Trigger Interval** to select the time interval unit of measure to schedule the trigger for. All other parameters depend on the interval you select. Choose from:

- [Seconds trigger interval](#seconds-trigger-interval)
- [Minutes trigger interval](#minutes-trigger-interval)
- [Hours trigger interval](#hours-trigger-interval)
- [Days trigger interval](#days-trigger-interval)
- [Weeks trigger interval](#weeks-trigger-interval)
- [Months trigger interval](#months-trigger-interval)
- [Custom (Cron) interval](#custom-cron-interval)

You can add multiple **Trigger Rules** to run the node on different schedules.

Refer to the sections below for more detail on configuring each **Trigger Interval**. Refer to [Templates and examples](#templates-and-examples) for further examples.

From node version 1.3, the node checks each interval when you publish the workflow. If a value is out of range, the trigger stops with an **Invalid interval** error. The ranges are: seconds 1 to 59, minutes 1 to 59, hours 1 to 23, days 1 to 31, and months 1 or more.

{% hint style="info" %}
**Default timing from n8n 2.45.0**

Schedule Trigger nodes use the durable scheduler by default, as long as `N8N_USE_WORKFLOW_PUBLICATION_SERVICE` stays on (its default). The Seconds and Minutes trigger intervals run at uniform intervals measured from workflow publication, rather than on clock boundaries. Custom (Cron) intervals keep their timing. See [Schedule Trigger timing](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/durable-scheduler#trigger-node-mode) for clock-aligned timing, or [Use the in-memory scheduler](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/durable-scheduler#use-the-in-memory-scheduler) to switch schedulers.
{% endhint %}

### Seconds trigger interval <a href="#seconds-trigger-interval" id="seconds-trigger-interval"></a>

* **Seconds Between Triggers**: Enter the number of seconds between each workflow trigger. For example, if you enter `30` here, the trigger will run every 30 seconds.

### Minutes trigger interval <a href="#minutes-trigger-interval" id="minutes-trigger-interval"></a>

* **Minutes Between Triggers**: Enter the number of minutes between each workflow trigger. For example, if you enter `5` here, the trigger will run every 5 minutes.

### Hours trigger interval <a href="#hours-trigger-interval" id="hours-trigger-interval"></a>

* **Hours Between Triggers**: Enter the number of hours between each workflow trigger.
* **Trigger at Minute**: Enter the minute past the hour to trigger the node when it runs, from `0` to `59`.

For example, if you enter `6` **Hours Between Triggers** and `30` **Trigger at Minute**, the node will run every six hours at 30 minutes past the hour.

### Days trigger interval <a href="#days-trigger-interval" id="days-trigger-interval"></a>

* **Days Between Triggers**: Enter the number of days between each workflow trigger.
* **Trigger at Hour**: Select the hour of the day to trigger the node.
* **Trigger at Minute**: Enter the minute past the hour to trigger the node when it runs, from `0` to `59`.

For example, if you enter `2` **Days Between Triggers**, **9am** for **Trigger at Hour**, and `15` **Trigger at Minute**, the node will run every two days at 9:15am.

### Weeks trigger interval <a href="#weeks-trigger-interval" id="weeks-trigger-interval"></a>

* **Weeks Between Triggers**: Enter the number of weeks between each workflow trigger.
* **Trigger on Weekdays**: Select the day(s) of the week you want to trigger the node.
* **Trigger at Hour**: Select the hour of the day to trigger the node.
* **Trigger at Minute**: Enter the minute past the hour to trigger the node when it runs, from `0` to `59`.

For example, if you enter `2` **Weeks Between Triggers**, **Monday** for **Trigger on Weekdays**, **3pm** for **Trigger at Hour**, and `30` **Trigger at Minute**, the node will run every two weeks on Monday at 3:30 PM.

### Months trigger interval <a href="#months-trigger-interval" id="months-trigger-interval"></a>

* **Months Between Triggers**: Enter the number of months between each workflow trigger.
* **Trigger at Day of Month**: Enter the day of the month the day should trigger at, from `1` to `31`. If a month doesn't have this day, the node won't trigger. For example, if you enter `30` here, the node won't trigger in February.
* **Trigger at Hour**: Select the hour of the day to trigger the node.
* **Trigger at Minute**: Enter the minute past the hour to trigger the node when it runs, from `0` to `59`.

For example, if you enter `3` **Months Between Triggers**, `28` **Trigger at Day of Month**, **9am** for **Trigger at Hour**, and `0` **Trigger at Minute**, the node will run each quarter on the 28th day of the month at 9:00 AM.

### Custom (Cron) interval <a href="#custom-cron-interval" id="custom-cron-interval"></a>

Enter a custom cron **Expression** to set the schedule for the trigger.

To generate a Cron expression, you can use [crontab guru](https://crontab.guru). Paste the Cron expression that you generated using crontab guru in the **Expression** field in n8n.

#### Examples <a href="#examples" id="examples"></a>

|Type|Cron Expression|Description|
|---|---|---|
|Every X Seconds|`*/10 * * * * *`|Every 10 seconds.|
|Every X Minutes|`*/5 * * * *`|Every 5 minutes.|
|Hourly|`0 * * * *`|Every hour on the hour.|
|Daily|`0 6 * * *`|At 6:00 AM every day.|
|Weekly|`0 12 * * 1`|At noon every Monday.|
|Monthly|`0 0 1 * *`|At midnight on the 1st of every month.|
|Every X Days|`0 0 */3 * *`|At midnight every 3rd day.|
|Only Weekdays|`0 9 * * 1-5`|At 9:00 AM Monday through Friday.|
|Custom Hourly Range|`0 9-17 * * *`|Every hour from 9:00 AM to 5:00 PM every day.|
|Quarterly|`0 0 1 1,4,7,10 *`|At midnight on the 1st of January, April, July, and October.|

{% hint style="warning" %}
**Using variables in the Cron expression**

While variables can be used in the scheduled trigger, their values only get evaluated when the workflow is published. If you alter a variable's value in the settings after a workflow is published, the changes won't alter the cron schedule. To re-evaluate the variable, unpublish the workflow and then re-publish it.
{% endhint %}

#### Why there are six asterisks in the Cron expression <a href="#why-there-are-six-asterisks-in-the-cron-expression" id="why-there-are-six-asterisks-in-the-cron-expression"></a>

The sixth asterisk in the Cron expression represents seconds. Setting this is optional. The node will execute even if you don't set the value for seconds.

|  (*)  |  *  |  *  |  *  |  *  |  *  |
|:--:|:--:|:--:|:--:|:--:|:--:|
|(second)|minute|hour|day of month|month|day of week(Sun-Sat)|

## Node options <a href="#node-options" id="node-options"></a>

The node's **Settings** tab offers options controlling what happens when an execution misses its scheduled time, for example because the instance was down. From node version 1.4:

* **If Execution Is Missed**: What to do with missed executions. Choose from:
    * **Don't Run Missed Executions** (default): Discard missed executions and resume on schedule.
    * **Run the Most Recent Missed Execution**: Run a single catch-up execution at the most recent missed time, then resume on schedule.
    * **Run the Most Recent Missed Execution Per Rule**: Like the previous option, but each trigger rule runs its own catch-up execution.
* **Missed Execution Grace Period (Seconds)**: How late an execution may start before it counts as missed. Set to `0` to use the instance setting (`N8N_SCHEDULER_MISFIRE_GRACE`, 60 seconds by default). n8n raises values below the instance minimum (60 seconds with the defaults) to it, and caps values above 30 days.

{% hint style="info" %}
**Feature availability**

These options are available from n8n 2.36, on Schedule Trigger nodes added from that version on. They take effect only when the instance runs the [durable scheduler](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/host-n8n/configure-n8n/durable-scheduler), which is on by default from n8n 2.45.0. If you set `N8N_SCHEDULER_ENABLED=false`, Schedule Trigger nodes use the in-memory scheduler, which never runs missed executions.
{% endhint %}

## Templates and examples <a href="#templates-and-examples" id="templates-and-examples"></a>

[Browse n8n-nodes-base.scheduletrigger integration templates](https://n8n.io/integrations/schedule-trigger) or [search all templates](https://n8n.io/workflows/).

## Common issues <a href="#common-issues" id="common-issues"></a>

For common questions or issues and suggested solutions, refer to [Common Issues](common-issues.md).

## Version history

Newest node version first. Each entry lists only what changed from the previous node version. To move to a newer node version, add a new node, set it up again, and connect it in place of the old node. Then delete the old node. Each **Upgrade from** note says what to check in the new node.

### Node version 1.4

Available from n8n 2.36.0. Default for new nodes.

* **Added**: **If Execution Is Missed** and **Missed Execution Grace Period (Seconds)** in the **Settings** tab. They decide what happens to executions that come due while the instance is down. They work only with the durable scheduler. The default, **Don't Run Missed Executions**, matches what earlier node versions do with the durable scheduler from n8n 2.36.0.

**Upgrade from node version 1.3**: nothing changes until you pick another option in **If Execution Is Missed**.

### Node version 1.3

Available from n8n 1.121.0.

* **Behavior changed**: when you publish the workflow, the node checks that each interval is in range, for example 1 to 23 for **Hours Between Triggers**. A value out of range stops the trigger with an **Invalid interval** error. Earlier node versions accept the value, and the schedule doesn't run as you expect.

**Upgrade from node version 1.2**: check that every **Trigger Rules** interval is in range before you publish the workflow.

### Node version 1.2

Available from n8n 1.39.0.

* **Behavior changed**: an empty **Trigger at Minute** counts as minute 0.

From n8n 1.51.0, node versions 1 to 1.2 run the same scheduling code, so this difference no longer exists. In current releases (tested on n8n 3.4.5), if you clear **Trigger at Minute** in the editor, it goes back to 0 and the node runs at minute 0. If the workflow JSON sets the minute to `null`, for example in a workflow built through the API, every node version picks a fixed minute that differs per workflow.

### Node version 1.1

Available from n8n 0.233.0.

* **Behavior changed**: in a **Custom (Cron)** expression, months use the standard numbers 1 to 12, and both 0 and 7 mean Sunday. In node version 1, the node passed the expression to a library that counted months from 0.

From n8n 1.51.0, node versions 1 to 1.2 run the same scheduling code, so this difference no longer exists. This changed existing node version 1 nodes: in n8n 1.50.0, month `11` in a node version 1 cron expression means December. From n8n 1.51.0, it means November.

### Node version 1

Available from n8n 0.199.0.

* **Initial**: the first node version.
