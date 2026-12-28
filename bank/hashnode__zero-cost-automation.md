# Zero-cost automation

# Zero-Cost Automation: How I Run Workflows Without Paying for Software

I run my side projects on a $0 monthly software budget. That means no paid Zapier plans, no Make subscriptions, and no automation SaaS that asks for a credit card before the trial ends. Instead, I stitch together free tiers, open-source self-hosting, and scripts that run on hardware I already own.

Here is the stack I use, the exact workflow I rely on, and the one trade-off I accept.

## The zero-cost stack

I do not look for “automation platforms.” I look for free execution environments with generous enough limits for personal workloads.

**GitHub Actions**  
Free for public repositories: 2,000 minutes per month of compute time and 500 MB of artifact storage. I use it for scheduled tasks that need internet access, such as pulling an RSS feed and committing new items to a Markdown file. Private repositories get fewer minutes, but for public project maintenance it is effectively unlimited for my needs.

**Google Apps Script**  
Free with any Google account. It runs serverless JavaScript tied to Gmail, Drive, Sheets, and Calendar. Limits include 100 triggers per day and 90 minutes of total execution time per day for consumer accounts. That is enough to process a daily inbox scan or append rows to a spreadsheet.

**n8n self-hosted**  
n8n is fair-code workflow software. I run it on a Raspberry Pi I already use for other home services, so the marginal cost is electricity I was already paying. It gives me a visual drag-and-drop editor without monthly per-task fees. The trade-off is that I manage updates, backups, and uptime myself.

**Cron + Bash/Python on existing hardware**  
For local file organization, I use cron on a Linux machine. A Python script renames and sorts downloads every night. Zero cloud limits, zero API keys, zero dollars.

## The workflow I actually run

Every morning, I need a backup of specific email attachments from a shared inbox into a Google Drive folder, plus a one-line summary in a Google Sheet. Previously I would have paid for a middleware connector. Here is the zero-cost version I built.

**Step 1: Label the mail**  
In Gmail, I created a filter that applies the label `auto-ingest` to any message from a specific sender with the word `report` in the subject.

**Step 2: Apps Script to move attachments**  
I wrote a Google Apps Script bound to a spreadsheet. It does the following:
- Searches Gmail for `label:auto-ingest is:unread`
- For each thread, saves attachments to a Drive folder named `ingest/YYYY-MM` using `DriveApp.createFolder`
- Appends a row to the sheet with timestamp, sender, subject, and file URL
- Marks the thread as read

The script is about 60 lines. It runs once per hour via an Apps Script time-driven trigger. That is 24 runs per day, well under the 100-trigger daily limit.

**Step 3: Failure alert**  
If the script throws an error, Apps Script sends me an email. I do not pay for monitoring. I check the execution log in the Apps Script dashboard once a week.

**Step 4: Archive old data**  
A separate GitHub Actions workflow runs on the first day of each month. It clones a private repo that contains a Python archive script, connects to the Drive API using a service account JSON stored as a GitHub secret, and moves files older than 90 days into a cold-storage folder. It costs 5 minutes of Actions compute per month.

Total monthly cost: $0. Total setup time: about three hours across
