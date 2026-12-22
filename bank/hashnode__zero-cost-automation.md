# Zero-cost automation

# Zero‑Cost Automation: How to Build Workflows Without Spending a Dime

I’ve spent a lot of time wrestling with repetitive tasks—copying files, sending follow‑up emails, updating spreadsheets, posting on social media. Every time I thought, “I could do this faster,” I’d find the only way to automate was to buy a subscription. That changed when I realized that the most powerful automation tools are free if you’re willing to invest a bit of time and a little technical curiosity.

Below is a step‑by‑step guide that shows you how to set up fully functional, zero‑cost automation pipelines. I’ll walk through real examples, the exact tools I use, and the one trade‑off that comes with keeping everything free.

---

## 1. Identify the Repetitive Loop

The first step is to map out the exact steps you repeat each day or week. Write them down in a simple flowchart:

1. **Trigger** – e.g., a new email arrives, a new row is added to a Google Sheet, a file appears in a Dropbox folder.
2. **Action 1** – e.g., copy the attachment to Google Drive.
3. **Action 2** – e.g., post a summary on Slack.
4. **Action 3** – e.g., update a status column in the sheet.

By visualizing the loop, you’ll know which tools can hook into each step.

---

## 2. Pick a Free Automation Platform

| Platform | Free Tier | Typical Use Case |
|----------|-----------|------------------|
| **IFTTT** | Unlimited applets, limited to 3 per account | Simple “if‑this‑then‑that” triggers, like posting a tweet when a new blog post is published. |
| **Zapier** | 5 Zaps, 100 tasks/month | More complex multi‑step workflows, such as syncing Airtable to Gmail. |
| **Microsoft Power Automate** | 200 runs/month | Integrates well with Office 365 and SharePoint. |
| **Google Apps Script** | Unlimited runs (subject to quota) | Custom scripts for Google Workspace apps (Sheets, Docs, Drive). |

I prefer **Google Apps Script** for anything that lives inside Google Workspace because it’s script‑based, highly customizable, and completely free. For cross‑platform triggers (e.g., a webhook from a form), I pair it with **IFTTT**.

---

## 3. Example Workflow: Auto‑Save Email Attachments to Google Drive & Notify Slack

### 3.1 Trigger: New Email in Gmail

1. Open Gmail, click the gear icon → **See all settings** → **Filters and Blocked Addresses** → **Create a new filter**.
2. Set a filter for **Has attachment** and any other criteria (e.g., from a specific sender).
3. Click **Create filter** → check **Forward it to** → add a Gmail alias that will forward to a dedicated **Google Apps Script** inbox. (Create the alias in Gmail → Settings → Accounts and Import → **Add a mail address**.)

### 3.2 Action 1: Apps Script to Save Attachments

```javascript
function saveAttachments() {
  var threads = GmailApp.search('has:attachment from:example@domain.com is:unread');
  threads.forEach(function(thread) {
    var messages = thread.getMessages();
    messages.forEach(function(msg) {
      var attachments = msg.getAttachments();
      attachments.forEach(function(file) {
        DriveApp.getFolderById('YOUR_DRIVE_FOLDER_ID')
          .createFile(file);
      });
      msg.markRead();
    });
  });
}
```

- **Schedule**: `Triggers` → `Current project's triggers` → `+ Add Trigger` → choose `Time-driven` → `Every 5 minutes`.  
- This script runs on the free Apps Script quota (up to 90 minutes of CPU time per day), which is more than enough for a handful of emails.

### 3.3 Action 2: Post a Summary to Slack

1. Create a **Slack Incoming Webhook**: Settings → **Incoming Webhooks** → **Add New Webhook to Workspace** → copy the URL.
2. Extend the script:

```javascript
function postToSlack(file) {
  var webhookUrl = 'YOUR_SLACK_WEBHOOK_URL';
  var payload = {
    text: `New attachment saved: ${file.getName()}`,
    attachments: [
      {
        title: file.getName(),
        title_link: file.getUrl()
      }
    ]
  };
  UrlFetchApp.fetch(webhookUrl, {
    method: 'post',
    contentType: 'application/json',
    payload: JSON.stringify(payload)
  });
}
```

3. Call `postToSlack(file)` right after `createFile(file)` in the previous loop.

---

## 4. Scaling to Multiple Triggers

If you need to handle more complex chains—say, an incoming webhook from a form, a database update, and a notification—use **IFTTT** as the glue:

1. **IFTTT Trigger**: Webhook → Google Sheet append row.
2. **IFTTT Action**: Send the row data to a **Google Apps Script Web App** that processes the data and pushes it to a database or another service.

The free tier of IFTTT supports up to 3 applets, which is usually enough for personal projects. If you exceed that, consider using **Google Apps Script** alone; you can trigger scripts via HTTP requests.

---

## 5. One Honest Limitation

> **Reliability vs. Cost** – Free tiers come with limits on the number of tasks, the frequency of runs, and the amount of storage. While I’ve successfully kept all my automations under the free quotas, the moment you need more than 100 tasks a month or a higher trigger frequency, you’ll hit a wall. The trade‑off is that you either pay a small fee or refactor your workflow to stay within the limits.

---

## 6. Tips for Keeping It Zero‑Cost

| Tip | Why It Matters |
|-----|----------------|
| **Use native integrations** | Google Workspace tools (Sheets, Drive, Docs) have built‑in triggers that avoid external services. |
| **Batch operations** | Loop through multiple items at once to stay under task limits. |
| **Clean up old data** | Delete temporary files or archive old rows to avoid hitting storage limits. |
| **Monitor quotas** | Google Apps Script dashboard shows CPU time and URL fetch limits; adjust schedule accordingly. |
| **Document everything** | Keep a README in the script project so you remember why each step exists. |

---

## 7. Wrap‑Up

Zero‑cost automation is entirely achievable with the right combination of free tools and a willingness to write a few lines of code. By starting with a clear map of your repetitive tasks, choosing the right platform, and respecting the limits, you can build a robust, cost‑free workflow that saves hours each week.

Feel free to adapt these examples to your own use case—whether you’re a freelancer managing client emails, a small business owner syncing orders, or a hobbyist organizing photos. The key is to keep the system simple, test often, and iterate as your needs grow. Happy automating!
