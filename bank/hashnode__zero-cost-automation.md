# Zero-cost automation

# How I Automate My Workflow for Free (And Where It Actually Breaks)

I spent three months trying to cut my monthly software bill to zero without adding manual work. The result is a stack that costs nothing in dollars and about four hours a week in maintenance. Here is the exact setup, the order I built it, and the one trade-off that still bugs me.

## The rule I started with

I automate the task that wastes the most time per dollar it saves. I list recurring tasks by a simple ratio: minutes spent per week divided by what it would cost to automate. Anything under 30 minutes per week I leave alone. Anything over 2 hours gets priority. This alone cut my automation backlog in half, because most "cool" automations are not worth their upkeep.

## Layer 1: The free glue

I use four tools, in this order of preference:

1. **Google Apps Script** — free with any Google account. Best for anything touching Sheets, Gmail, Drive, or Calendar.
2. **Make (free tier)** — 1,000 operations per month. Best for connecting two SaaS apps with a visual flow.
3. **GitHub Actions (free tier)** — 2,000 minutes per month. Best for scheduled jobs, scraping, and file processing.
4. **Zapier (free tier)** — 100 tasks per month. I keep this as a fallback only, because the cap is low.

I do not pay for n8n cloud or Zapier Starter. If a flow exceeds a free cap, I move it to self-hosted n8n on an old laptop or a spare VPS free tier. The laptop costs electricity and nothing else.

## A concrete example: invoice reminders

My most valuable free automation is invoice follow-up. It saves roughly 90 minutes per week and cost me one afternoon to build.

The flow:

1. A Google Sheet named `invoices` with columns: `client`, `amount`, `due_date`, `status`, `reminder_sent`.
2. An Apps Script time-driven trigger running every weekday at 09:00.
3. The script checks rows where `status` is not `paid` and `due_date` is within 3 days.
4. For each match, it sends an email from my Gmail account and sets `reminder_sent` to `yes`.

Here is the core script:

```javascript
function sendInvoiceReminders() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('invoices');
  const rows = sheet.getDataRange().getValues();
  const today = new Date();

  for (let i = 1; i < rows.length; i++) {
    const [client, amount, dueDate, status, sent] = rows[i];
    if (status === 'paid' || sent === 'yes') continue;

    const daysLeft = (new Date(dueDate) - today) / (1000 * 60 * 60 * 24);
    if (daysLeft > 3 || daysLeft < 0) continue;

    GmailApp.sendEmail(
      client.email,
      `Invoice reminder: ${amount} due ${dueDate}`,
      `Hi ${client.name}, this is a reminder that invoice ${amount} is due on ${dueDate}.`
    );
    sheet.getRange(i + 1, 5).setValue('yes');
  }
}
```

Two details that matter more than the code:

-
