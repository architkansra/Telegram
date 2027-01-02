# Zero-cost automation

# Zero‑Cost Automation: How I Turn Tiny Tasks Into Big Gains

---

## Why I Chase Zero‑Cost Automation

I’m the kind of person who loves to free up hours in a day, not because I’m chasing a spreadsheet of hours saved, but because I enjoy doing more of the things that matter—learning, building, and spending time with family. The trick is to keep the cost of the automation at zero (or close to zero) so that even a hobbyist can deploy it without a budget.

---

## The Toolbox I Rely On

| Tool | Free Tier Limits | Why It Works for Me |
|------|------------------|---------------------|
| **Zapier** | 100 tasks/month, 5 Zaps | Simple point‑and‑click, great for email → Slack or Trello. |
| **IFTTT** | Unlimited applets, 3 active at a time | Extremely lightweight, perfect for IoT and quick “if‑this‑then‑that”. |
| **Google Apps Script** | Unlimited scripts, 90 min/day quota | Runs inside G Suite, no extra cost, excellent for Gmail, Drive, Sheets. |
| **GitHub Actions** | 2000 min/month (free tier) | Automate CI/CD, backups, or simple scheduled jobs. |
| **Power Automate** | 750 runs/month, 3 connectors | Works with Microsoft 365, handy for office‑centric workflows. |
| **Python (Anywhere)** | 500 MB storage, 1 GB RAM in Replit free tier | Run custom scripts, schedule via cron or Cloud Functions. |

All of these have generous free tiers or are completely free. The key is to keep each task on the lighter side—under 5 kB of code for scripts, under 5 Zaps or applets for no‑code tools, and minimal API calls to avoid hitting rate limits.

---

## Step‑by‑Step: Automating a Daily Task

Let’s say I receive a weekly report in PDF from a client via email and I want to:

1. **Save the PDF to a specific folder in Google Drive.**
2. **Create a Google Sheet row with the report date and a link to the PDF.**
3. **Send a Slack message to my team confirming the upload.**

### 1. Trigger: New Email in Gmail

- **Tool**: Google Apps Script (GAS).  
- **Code (≈ 80 lines)**:

```javascript
/**
 * Triggered by a time‑driven event every 10 minutes.
 * Looks for unread emails from the client with PDF attachments.
 */
function checkClientReport() {
  const threads = GmailApp.search('from:client@example.com subject:"Weekly Report" is:unread');
  threads.forEach(thread => {
    const message = thread.getMessages()[0];
    const attachments = message.getAttachments();
    attachments.forEach(att => {
      if (att.getContentType() === 'application/pdf') {
        processAttachment(att, message.getDate());
      }
    });
    thread.markRead();
  });
}

function processAttachment(att, msgDate) {
  const folder = DriveApp.getFolderById('YOUR_FOLDER_ID');
  const file = folder.createFile(att);
  const sheet = SpreadsheetApp.openById('YOUR_SHEET_ID').getSheetByName('Reports');
  sheet.appendRow([Utilities.formatDate(msgDate, Session.getScriptTimeZone(), 'yyyy-MM-dd'), file.getUrl()]);
  postToSlack(`✅ Report uploaded: ${file.getName()}`);
}

function postToSlack(text) {
  const url = 'https://hooks.slack.com/services/XXXXX/XXXXX/XXXXX';
  const payload = JSON.stringify({ text });
  const options = {
    method: 'post',
    contentType: 'application/json',
    payload
  };
  UrlFetchApp.fetch(url, options);
}
```

- **Deployment**: Set a time‑driven trigger (`checkClientReport`) to run every 10 minutes.  
- **Result**: Every time the client sends a PDF, the script kicks in, stores it, logs it, and notifies Slack—all without any paid subscription.

### 2. Testing and Refinement

- Test with a sample email from your own account to ensure the PDF is recognized.  
- Fine‑tune the search query if the client changes their subject line format.  
- Add error handling (try/catch) if the file name contains unsupported characters.

### 3. Security Consideration

The only trade‑off is that the script runs with your Google account’s permissions. Anyone who gains access to the script editor (via Google Drive sharing) can see your Slack webhook URL and the folder ID. Restrict sharing to “Only me” and store sensitive URLs in a separate, private spreadsheet or in the GAS `PropertiesService`.

---

## Building More With No‑Cost Tools

| Use‑Case | Tool | One‑Line Setup |
|----------|------|----------------|
| **Event reminders** | Google Calendar + IFTTT | `When new event → Slack message on date`. |
| **Backup notebooks** | GitHub Actions | `Every Sunday, run a script that pushes your Jupyter notebooks`. |
| **Website uptime checks** | UptimeRobot (free) | `Notify via Zapier to Discord`. |
| **RSS to email** | IFTTT | `New article → Gmail “digest”`. |

The micro‑automation pattern—<trigger> → <action>—keeps each component simple, making maintenance trivial.

---

## Honest Limitation

Even though the cost is zero, there’s a **time investment** in setting up and debugging. I usually spend 30–45 minutes crafting a script or configuring a Zap, but once it’s running, the time saved is often more than the effort. The cost of learning scripting or using a no‑code platform for the first time is the trade‑off I accept.

---

## Final Thought

Zero‑cost automation isn’t about finding a secret hack; it’s about turning repetitive, low‑value actions into invisible background work. Pick a task that repeats daily, pick a free tool that can handle it, and write a minimal script or build a quick Zap. You’ll soon find yourself spending less time on the mundane and more on the creative.

Happy automating!
