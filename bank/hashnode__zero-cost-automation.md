# Zero-cost automation

# Zero‑Cost Automation: Building Smart Workflows Without Breaking the Bank

When I first started automating my freelance copy‑editing workflow, I was convinced that every bot, script, or cloud service would come with a price tag. That belief turned out to be a myth. By leveraging open‑source tools, free tiers of popular services, and a few clever tricks, I built a fully functional automation stack that costs me only a handful of dollars a year—mostly for the occasional premium feature that truly matters. Below is a step‑by‑step guide that you can follow to replicate the same setup for your own projects.

---

## 1. Define the Problem Space

I began by mapping out the repetitive tasks that ate up my calendar:

1. **Email triage** – sorting incoming client emails into “Urgent,” “Draft,” or “Archive.”
2. **File organization** – moving PDFs and DOCX files from a shared Google Drive folder into project‑specific subfolders.
3. **Status reporting** – compiling a weekly progress sheet from Google Sheets and sending a summary email.

These three tasks were the perfect candidates for automation because they involve clear rules and rely on services I already use.

---

## 2. Choose the Right “Free” Tools

| Task | Tool | Why It’s Free (or Almost) |
|------|------|---------------------------|
| Email triage | **Google Apps Script** | Built‑in to Gmail, no extra cost. |
| File organization | **Integromat (now Make)** | Free tier offers 1,000 operations/month. |
| Status reporting | **Google Sheets + Apps Script** | Unlimited with a free Google account. |
| Triggering workflows | **Zapier (free tier)** | 5 Zaps, 100 tasks/month; enough for our use case. |

If you’re not comfortable with JavaScript, you can use the visual builder in Make or Zapier to assemble the same logic.

---

## 3. Build the Email Triage Bot

```javascript
function triageEmails() {
  const threads = GmailApp.search('label:Inbox -label:triaged newer_than:1d');
  threads.forEach(thread => {
    const subject = thread.getFirstMessageSubject();
    const label = determineLabel(subject);
    thread.addLabel(label);
  });
}

function determineLabel(subject) {
  if (/urgent|asap/i.test(subject)) return GmailApp.getUserLabelByName('Urgent');
  if (/draft|review/i.test(subject)) return GmailApp.getUserLabelByName('Draft');
  return GmailApp.getUserLabelByName('Archive');
}
```

**What it does**  
* Scans the inbox for the last 24 hours.  
* Applies a label based on keyword patterns.  
* Leaves the email in place for the next step (e.g., moving attachments).

**Limitations**  
* It only looks at the subject line. If a client uses a vague subject, the email might slip into the wrong bucket. Adding a body‑scan filter can mitigate this but will increase runtime.

---

## 4. Automate File Organization with Make

1. **Trigger** – “Watch folder” on Google Drive.  
2. **Filter** – Only PDF or DOCX files.  
3. **Action** – “Create folder” named after the project ID extracted from the file name.  
4. **Action** – “Move file” into that folder.

The scenario uses a simple regular expression (`Project_(\d+)`) to capture the numeric ID. If the ID is missing, the file lands in a generic “Uncategorized” folder.

**Why it’s cheap**  
The free tier allows 1,000 operations/month, which covers roughly 200 files (since each move counts as one operation). That’s more than enough for a part‑time writer or editor.

---

## 5. Compile Weekly Status Reports

1. **Google Sheets** – Each row represents a client project with columns: `Client`, `Progress %`, `Last Update`, `Notes`.  
2. **Apps Script** – A function that pulls the latest row for each client, formats it into a Markdown table, and emails it to the team.

```javascript
function sendWeeklyReport() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Projects');
  const data = sheet.getDataRange().getValues();
  const report = data.slice(1).map(row => `| ${row[0]} | ${row[1]}% | ${row[2]} | ${row[3]} |`).join('\n');
  const emailBody = `
Weekly Progress Report

${report}
`;
  GmailApp.sendEmail('team@example.com', 'Weekly Progress', emailBody);
}
```

**Scheduling**  
Set the trigger to run every Friday at 10 AM via the Apps Script UI.

---

## 6. Tie It All Together

| Trigger | Action | Frequency |
|---------|--------|-----------|
| New email label “Draft” | Move attachment to Google Drive | Immediate |
| New file in Drive | Organize into project folder | Immediate |
| Friday 10 AM | Send status report | Weekly |

You can connect these steps using Zapier’s free tier by creating a “Zap” that listens for new labels and then triggers the Make scenario for file movement. The cost is zero because each action stays well below the free limits.

---

## 7. Monitor and Iterate

- **Logs** – Apps Script and Make both offer built‑in logging. Review the logs weekly to catch any failed operations.  
- **Error notifications** – Set up a Gmail filter that forwards any “Error” emails from the scripts to yourself.  
- **Performance tweak** – If you hit the 1,000‑operation cap, consider batching file moves in Make or upgrading to a paid tier for a modest monthly fee.

---

## 8. Final Thought

Zero‑cost automation is achievable when you:

1. **Leverage built‑in services** (Gmail, Google Drive, Google Sheets).  
2. **Use free tiers of automation platforms** (Make, Zapier).  
3. **Keep the logic simple** to stay within operation limits.

The trade‑off is that you’ll need to manage the free‑tier constraints manually. If your volume grows beyond those limits, a small subscription (often under $20/month) can scale you up with minimal friction. For most individuals and small teams, the combination above will run smoothly forever—no dates, no deadlines, just efficient, repeatable workflows.
