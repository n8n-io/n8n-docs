---
title: Work with the virtual browser
description: >-
  Let n8n Assistant do browser tasks in a virtual browser in the cloud, with
  nothing to install, and save logins for later tasks.
status: preview
layout:
  description:
    visible: false
tags:
  - tag: preview
    primary: true
---

# Work with the virtual browser

The virtual browser lets n8n Assistant work in a browser that runs in the cloud. You don't need to install anything. n8n Assistant can navigate sites, click, type, read pages, and set up credentials for you.

The virtual browser runs in the background, so you can keep chatting while n8n Assistant works. n8n Assistant opens a new browser for each task, and you can watch it or take over when it needs you. To let n8n Assistant work in Chrome on your computer, use the [local browser](browser-use.md).

{% hint style="info" %}
**Feature availability**

The virtual browser is available on:

- **n8n Cloud:** Starter, Pro

The virtual browser isn't available on n8n Cloud Enterprise or self-hosted n8n yet.

The virtual browser is rolling out gradually on n8n Cloud from n8n 3.8.0. If **Virtual browser** doesn't appear in **Instance settings** > **Assistant**, your instance doesn't have it yet.
{% endhint %}

{% hint style="info" %}
**Preview status**

The virtual browser is in [Preview](https://app.gitbook.com/s/wMJrGrimpx3PxCJpUswm/understand-feature-availability#feature-maturity-preview-ga-deprecated-and-removed) and may change. Don't rely on it for production work.
{% endhint %}

## Virtual browser and local browser

n8n Assistant can use two kinds of browser:

| Feature | Virtual browser | [Local browser (Browser Use)](browser-use.md) |
|---|---|---|
| Where it runs | In the cloud | In Chrome on your computer |
| Setup | None | Install and connect the n8n Browser Use extension |
| Chat while it works | Yes. The task runs in the background. | No. You can't chat until the task finishes. |
| Signed-in sites | Starts signed out, unless you saved the login | Uses the sites you're already signed in to |

When the local browser isn't connected, n8n Assistant uses the virtual browser. To use your local browser instead, select **+** beside the chat input, then select **Connect browser**.

## Requirements

**Virtual browser** in **Instance settings** > **Assistant** is on by default. Instance owners and admins can turn it off there.

## Run a browser task

Ask for the task in the chat. For example:

```text
Go to news.ycombinator.com and list the titles of the top five posts.
```

n8n Assistant starts the task and shows it in the **Browsers** card above the chat input. While it works, you can keep chatting about other things. When the task finishes, n8n Assistant sends the result in the chat.

From the **Browsers** card you can:

- Select **Open browser** to watch a live view of the browser.
- Select **Stop browser task** to end the task.

Stopping a response doesn't stop its browser tasks. They keep running in the background, and the bar above the chat input shows how many are running. To stop them, expand that bar and select **Stop all tasks**. This stops all background tasks in the conversation, not only browser tasks.

## Take over the virtual browser

You can take control of the virtual browser when n8n Assistant asks for your help, or at any time while it works.

### When n8n Assistant asks for help

n8n Assistant can't sign in, complete two-factor authentication, or solve CAPTCHAs for you. When it needs you, the task shows **Needs you** in the **Browsers** card, and n8n gives you control of the browser.

1. Select **Open browser**. The browser shows **You have control of the browser** and what n8n Assistant needs you to do.
2. Do the step in the live view, for example sign in to the site.
3. Select **I'm done** to give control back to n8n Assistant.

If n8n Assistant asked you to sign in and saved logins are on, n8n then offers to save your login. Refer to [Save logins for later tasks](#save-logins-for-later-tasks).

### Take over at any time

You can also take control while n8n Assistant is working, for example to correct something on the page. n8n Assistant waits until you give control back.

1. Select **Open browser**, hover over the live view, and select **Take over**.
2. Make your changes in the live view.
3. Select **I'm done**.
4. Optional: in **Let n8n Assistant know what you changed**, describe what you did so n8n Assistant can continue, then select **Done**. To give control back without a note, select **Skip**.

## Save logins for later tasks

Each task starts in a new browser with no signed-in sites. With saved logins, n8n Assistant can keep your login for a site so you don't need to sign in again next time.

Saved logins are off by default. An instance owner or admin must turn them on first. Refer to [Control which sites can save logins](#control-which-sites-can-save-logins).

{% hint style="warning" %}
A saved login keeps you signed in, so n8n Assistant works on the site as you in later tasks. Save logins for sites where you're happy for n8n Assistant to do that, and delete the ones you no longer need.
{% endhint %}

When n8n Assistant asks you to sign in to a site, n8n asks **Save your login?** after you sign in and select **I'm done**. Select **Save login** or **Not now**. n8n saves the login when the task stops using the browser.

The next time n8n Assistant opens that site, it asks whether to use your saved login. Select **Open with my saved login**, **Open without my saved login**, or **Deny**. n8n Assistant asks on every task, even for sites you already allowed. When the browser uses your saved login, it shows **This session uses your saved login from `<date>`**.

Saved logins belong to you. Other users can't use them.

### Manage your saved logins

To view or delete your saved logins, go to **Settings** > **Profile & preferences** and select **Open saved browser logins** under **Saved logins**. The **Saved logins** section shows only when saved logins are on, or when you still have saved logins from before an admin turned them off.

When you delete a login, you need to sign in again the next time n8n Assistant opens that site.

### Control which sites can save logins

Saved logins are off by default. An instance owner or admin turns them on in **Instance settings** > **Assistant** > **Saved logins for virtual browser**. The options are:

- **Disabled** (default): n8n Assistant doesn't save or use logins.
- **All sites:** users can save logins for any site.
- **Specific sites:** users can save logins only for the sites in **Allowed sites**.
- **All sites except:** users can save logins for any site except the sites in **Blocked sites**.

Add one site per line, or separate sites with commas. n8n saves each site as its main domain, and it covers all subdomains. For example, n8n saves `mail.google.com` as `google.com`, which covers all `google.com` sites.

To allow saved logins only for the sites your team needs, use **Specific sites**. If you change the setting to **Disabled**, n8n Assistant stops using saved logins, but n8n doesn't delete them. Users can still delete their own logins in **Settings** > **Profile & preferences**.

## Control what the virtual browser can access

- **Sites:** before n8n Assistant opens a new site, it asks for your permission: **Allow n8n Assistant to open `<host>` in the "`<task>`" browser?** Select **Always allow `<host>` during this session** for the rest of the conversation, **Allow once** for this browser task, or **Deny**.
- **Credentials:** before n8n Assistant saves a credential it set up in the browser, it asks for your permission: **Allow n8n Assistant to save a credential from the "`<task>`" browser?** It asks for each credential. n8n Assistant never sees the secret. n8n moves it from the page straight into the credential. You need permission to create credentials in the project.
- **Admin permissions:** instance owners and admins can change both prompts in **Instance settings** > **Assistant** > **Permissions**. The local browser uses the same settings:
  - **Fetch URLs** (in **Web**): **Allow** skips the site prompt. **Block** stops browser tasks from starting.
  - **Create credentials from a browser session** (in **Credentials**): **Block** stops n8n Assistant from creating credentials in either browser. In the virtual browser, n8n Assistant asks before it saves each credential, also with **Allow**, because the prompt is where you check the credential's details.

## Virtual browser credit usage

The virtual browser uses [Assistant credits](https://app.gitbook.com/s/jm0ZYRpZIPWge2ZSiDYO/use-n8n-cloud/assistant-credits), on top of the credits n8n Assistant uses for the AI model's tokens:

| Usage | Assistant credits |
|---|---|
| Each minute a browser is open, including while you have control | 0.2 |
| Each MB of data through a location proxy | 1.2 |

n8n counts browser time from when the browser opens until it closes, rounded up to the next full minute. n8n Assistant only uses a location proxy when a task needs the browser to appear in a specific country, for example to check local prices.

## Virtual browser limitations

- n8n closes the browser after 15 minutes without use.
- If you don't give control back within 30 minutes, n8n closes the browser.
- The virtual browser can't use the sites you're signed in to in your own browser. Use the [local browser](browser-use.md) for that, or save the login.
- The virtual browser can't run as part of a published workflow.

## Related resources

* [Use n8n Assistant](../n8n-assistant.md)
* [Work with Browser Use](browser-use.md)
