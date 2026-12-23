# Zero-cost automation

# Zero-Cost Automation: How I Remove Repetitive Work Without Buying Tools

I automate the boring parts of my work with free tiers, built-in scripting, and one self-hosted tool I already had running. The goal is not to build a perfect system. The goal is to stop copying the same data between tabs, inboxes, and dashboards.

My rule is simple: I only automate a task if it repeats and the steps are predictable. If the task needs judgment, I leave it manual. If it needs the same five clicks every time, I automate it.

## The stack I actually use

I keep the stack small so I do not spend hours maintaining it.

- **Google Apps Script** for anything inside Google Workspace: Gmail, Sheets, Drive, Calendar.
- **Make** for connecting apps when I want a visual workflow. The free plan is enough for light personal use.
- **Zapier** as a backup when an app only has a native Zapier integration.
- **n8n** self-hosted when I need unlimited runs and do not want per-task pricing.
- **GitHub Actions** for scheduled jobs that can run as code.

I do not use all of them at once. I pick the tool closest to where the data already lives.

## Three automations that saved real time

### 1. Email attachments become a searchable spreadsheet

I receive receipts and invoices as email attachments. Instead of downloading them and typing amounts into a sheet, I use a Google Apps Script attached to a dedicated Gmail label.

The script does four things:

1. Searches for unread emails under the label `finance-inbox`.
2. Saves each PDF attachment to a Drive folder named by month.
3. Extracts the sender, subject, date, and attachment name into a Google Sheet row.
4. Marks the email as read and applies a `processed` label.

The trigger runs every hour. The script includes a `LockService` check so two runs do not process the same email.

The honest limitation: PDF parsing is fragile. If a vendor changes its invoice layout, the extracted amount may be wrong. I still review the sheet weekly, but review takes minutes instead of an hour.

### 2. Form submissions become clean database rows

I use a simple form for intake. Instead of manually copying submissions into Notion, I route them through Make.

The workflow looks like this:

1. Form submission arrives.
2. Make checks whether the email already exists in the Notion database.
3. If it exists, append a note to the existing record.
4. If it is new, create a record with normalized fields: name, email, request type, and source.
5. Send a short confirmation email.

The deduplication step matters. Without it, the same person submitting twice creates duplicate records, and cleanup becomes its own chore
