# AI agents

# I Let an AI Agent Send My Overdue Invoice Reminders

I connected an AI agent to my bookkeeping spreadsheet and my email. It watches for unpaid invoices older than 30 days, drafts a reminder email, and waits for me to click send.

Here is the exact setup:

1. A Google Sheet with columns for client name, invoice amount, due date, and status.
2. An automation tool polls that sheet every six hours.
3. When a row shows "unpaid" and the date is past due, the agent pulls the client’s last three email threads from my inbox to match tone.
4. It writes a short reminder—usually three sentences—and drops it into a draft folder.
5. I review the draft. If it looks right, I hit send. If not, I edit it or delete it.

Numbers from the first 60 days:

- 83 reminders drafted
- 71 sent without changes
- 12 edited before sending
- 28 invoices paid within a week of the reminder
- Roughly 45 minutes of manual work saved per week

The agent cost about $12 in API fees for that period, mostly from reading email context.

One trade-off: it occasionally pulls the wrong tone from an old thread and sounds too casual with a new client. I still have to read every draft before it goes out. It saves time, but it does not replace judgment.
