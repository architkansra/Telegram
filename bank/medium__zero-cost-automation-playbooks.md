# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks

I used to copy-paste form submissions into a spreadsheet every Monday morning. It took forty-five minutes, and I always missed at least one entry. When I finally automated it, the setup cost me zero dollars and about twenty minutes. That playbook is still running without touching my credit card.

The idea is simple: connect tools you already have using free tiers, open-source software, or built-in scripting. You do not need a developer, a monthly subscription, or a stack of paid integrations. You need a repeatable task, a free trigger, and a destination.

Here are three playbooks I use.

## Playbook 1: Form to Sheet to Slack

This is the one that started it all. A website visitor fills out a contact form. The entry lands in a Google Sheet. A message pings me in Slack. No manual copying.

**Tools:** Google Forms, Google Sheets, Google Apps Script, Slack (free workspace).

**Steps:**
1. Create a Google Form and link it to a new Google Sheet.
2. In the Sheet, click Extensions > Apps Script.
3. Paste a trigger script that watches for new form responses. About thirty lines of JavaScript is enough.
4. Set the script to run on form submit. It appends the timestamp, name, email, and message to the next empty row.
5. Add a Slack webhook URL to the script so it posts a message to a private channel every time a row is added.

**Time saved:** Five hours per month.  
**Cost:** Zero.

## Playbook 2: RSS to Email Digest

I follow a handful of industry blogs and newsletters. Checking them individually was a time sink. Now I get one weekly digest.

**Tools:** Free RSS reader with webhook output, Make.com (free tier), Gmail.

**Steps:**
1. Add your source feeds to the RSS reader.
2. Connect the reader to Make.com using the free module.
3. Set a filter: only items published in the last seven days.
4. Aggregate the titles and links into an HTML table.
5. Use the Gmail module to send the table to yourself every Monday at 8:00 AM.

**Time saved:** Roughly one hour per week.  
**Cost:** Zero, provided you stay within the free operation limit.

## Playbook 3: Invoice Follow-Up

Unpaid invoices used to slip through the cracks. I built a sheet that tracks due dates and sends gentle reminders automatically.

**Tools:** Google Sheets, Google Apps Script, Gmail.

**Steps:**
1. Maintain a sheet with columns: Client, Invoice Number, Amount, Due Date, Status, Last Reminder.
2. Write a script that scans the Due Date column.
3. If a date is within three days and Status is not "Paid," the script drafts an email from your Gmail account.
4. The script updates Last Reminder so the client does not get spammed daily.
5. Run the script daily via a time-driven trigger.

**Honest limitation:** Free automation breaks when an API changes or a free tier tightens its limits. You become the support team. When Google updated its Apps Script quota, my invoice script stopped running until I rewrote the trigger logic. There is no customer service ticket to file. You trade money for your own debugging time.

## How to Start Without Spending a Dollar

Pick one task you do at least once a week. Write down exactly where the data starts and where it needs to end. Look for a free connector between those two points. If none exists, check whether the destination has a scripting engine—most spreadsheets and email clients do.

Set it up, run it once manually, then let it run. Check the logs after the first week. If it survives seven days without intervention, it
