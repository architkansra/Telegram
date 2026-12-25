# Zero-cost automation

# Zero‑Cost Automation: How I Build Repetitive Workflows Without Spending a Dime

When I first started automating my daily tasks, the idea of “zero‑cost” felt almost impossible. Everyone talks about paid SaaS platforms, premium Zapier plans, or expensive robotic‑process‑automation (RPA) suites. I wanted something that could sit in my toolkit, run silently in the background, and not require a subscription fee. Below is a step‑by‑step guide that shows how I achieved that, the exact tools I used, and the trade‑off I learned along the way.

---

## 1. Identify the Repetitive Task

The first step is to pick a task that repeats at least once a day and that has a clear, rule‑based structure. For me, that was:

* **Collecting the daily email newsletter** from a list of 12 newsletters.
* **Saving each newsletter** to a folder in Google Drive.
* **Creating a markdown summary** with a brief headline for each email.

This task takes about 30 minutes if done manually, but I wanted it automated.

---

## 2. Gather the Free Tools

| Tool | Purpose | Why It’s Free |
|------|---------|---------------|
| **Google Apps Script (GAS)** | Automates Gmail and Drive actions | Built‑in to Gmail/Drive, no extra cost |
| **IFTTT** | Triggers on new Gmail labels | Free plan supports 5 applets |
| **Google Sheets** | Stores a log of processed emails | Included in Google Workspace free tier |
| **Markdown Editor (Typora)** | Generates markdown files | Free for personal use |

All of these tools are available without any subscription fees.

---

## 3. Set Up the Workflow

### 3.1 Label Your Newsletters

In Gmail, create a label called `Newsletter`. Add a filter that automatically applies this label to any email that matches the subjects or senders of your 12 newsletters. This ensures that only relevant emails trigger the automation.

### 3.2 Create a Google Apps Script

1. **Open Google Drive → New → More → Google Apps Script.**
2. **Paste the following code:**

```javascript
function onNewNewsletter() {
  const label = GmailApp.getUserLabelByName('Newsletter');
  const threads = label.getThreads();
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Log') || SpreadsheetApp.getActiveSpreadsheet().insertSheet('Log');
  sheet.appendRow(['Timestamp', 'Subject', 'From', 'URL']);

  threads.forEach(thread => {
    const message = thread.getMessages()[0];
    const subject = message.getSubject();
    const from = message.getFrom();
    const body = message.getBody();
    const url = generateDriveFile(subject, body);

    sheet.appendRow([new Date(), subject, from, url]);

    // Remove label to prevent re‑processing
    thread.removeLabel(label);
  });
}

function generateDriveFile(title, content) {
  const folder = DriveApp.getFolderById('YOUR_FOLDER_ID'); // Replace with your folder ID
  const file = folder.createFile(title + '.md', markdownSummary(content), MimeType.PLAIN_TEXT);
  return file.getUrl();
}

function markdownSummary(content) {
  const lines = content.split('\n');
  const headline = lines[0].substring(0, 50);
  return `# ${headline}\n\n${content}`;
}
```

3. **Save** and **authorize** the script (you’ll be asked to grant permissions to Gmail, Drive, and Sheets).

### 3.3 Trigger the Script

Set a time‑driven trigger:

1. In the script editor, click **Triggers** → **Add Trigger**.
2. Choose `onNewNewsletter` → **Head** → **Time‑based** → **Every 30 minutes**.

This makes the script run automatically, checking for new newsletters every half hour.

---

## 4. Logging and Monitoring

The script writes every processed email to a Google Sheet named `Log`. The sheet contains:

| Timestamp | Subject | From | URL |
|-----------|---------|------|-----|

This gives you a clear audit trail and allows you to verify that no emails slip through.

---

## 5. Optional: Push a Notification

If you want a quick heads‑up, add this line at the end of `onNewNewsletter()`:

```javascript
MailApp.sendEmail(Session.getActiveUser().getEmail(), 'Newsletter saved', 'A new newsletter has been saved to Drive.');
```

It uses the free Gmail API and sends a single notification per batch.

---

## 6. Honest Limitation

> **The main trade‑off is maintenance overhead.**  
> Because the script is custom, any change in Gmail’s interface, Drive’s API limits, or the newsletter’s format may break the automation. I spend roughly one hour every few weeks reviewing the logs and tweaking the script.

---

## 7. Summary

- **Identify a repetitive, rule‑based task.**
- **Use free Google services (Gmail, Drive, Apps Script, Sheets).**
- **Label emails to trigger the workflow.**
- **Write a simple Apps Script that processes, logs, and saves to Drive.**
- **Set a time‑driven trigger.**
- **Accept that custom scripts require periodic maintenance.**

This setup costs nothing beyond the time you invest in writing and occasionally updating the script. It runs silently, saves 30 minutes per day, and can be replicated for any number of similar tasks. If you’re looking to start automating without opening a bank account, this zero‑cost approach is a practical starting point.
