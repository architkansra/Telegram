# Zero-cost automation

# Zero-Cost Automation: How I Reclaimed 12 Hours of Recurring Admin Work

I run a small freelance operations business with no full-time admin support. For a long time, my week was eaten by the same five tasks: copying lead details into a tracker, sending invoice reminders, formatting status reports, renaming and filing receipts, and posting weekly summaries to a client channel. None of these tasks required judgment. They required attention, and attention was the expensive part.

I decided to automate all five before buying another tool. The result was a zero-cash-cost stack built from free tiers, built-in scripting, and one Python script. It took about 18 hours of setup and now saves roughly 12 hours of manual work each cycle. The trade-off is that I became the maintainer.

## Start With a Task Audit, Not a Tool

I listed every recurring admin task for two weeks and recorded four fields for each one:

- **Task**: what happened
- **Trigger**: what started it
- **Inputs**: where the data came from
- **Output**: where the result had to go

Then I scored each task from 1 to 5 on two questions:

1. Is the process deterministic?
2. Does it happen more than once per week?

Anything scoring below 4 on either question stayed manual. That removed two tasks immediately: client escalation notes and custom proposal drafts. Both looked automatable from a distance, but both required context I could not encode cleanly.

The remaining five tasks were mechanical enough to automate.

## My Zero-Cash Stack

I deliberately avoided paid software. The stack was:

- **Google Sheets** as the database and dashboard
- **Google Apps Script** for spreadsheet and email automation
- **Make** free tier for webhook and app connections
- **GitHub Actions** for scheduled Python jobs
- **Python standard library** for parsing, validation, and file handling
- **Gmail filters and labels** for lightweight routing

Each tool has limits, and those limits are the real price. Make's free tier allowed 1,000 operations per month. GitHub Actions gave 2,000 free minutes per month on a private repository. Apps Script had daily quota limits for email and triggers. I designed every workflow to stay well below those ceilings.

## Example 1: Invoice Reminders From a Spreadsheet

I kept invoices in a Google Sheet with columns for client, amount, due date, status, and last reminder date. An Apps Script ran once per day and sent reminders only when three conditions were true:

1. Status was "unpaid"
2. Due date was within three days
3. No reminder had been sent in the last seven days

The script used `MailApp.sendEmail` and updated the last reminder date after sending. It also logged every sent reminder to a separate sheet called `reminder_log`.

```javascript
function sendInvoiceReminders() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName("invoices");
  const rows = sheet.getDataRange().getValues();
  const today = new Date();

  for (let i = 1; i < rows.length; i++) {
    const [client, email, amount, dueDate, status, lastReminder] = rows[i];

    if (status !== "unpaid") continue;
    if (!email) continue;

    const daysUntilDue = (new Date(dueDate) - today) / 86400000;
    const daysSinceReminder = lastReminder
      ? (today - new Date(lastReminder)) / 86400000
      : 999;

    if (daysUntilDue <= 3 && daysSinceReminder >= 7) {
      MailApp.sendEmail(
        email,
        `Invoice reminder: ${amount}`,
        `Hi ${client}, this is a reminder that ${amount} is due on ${dueDate}.`
      );
      sheet.getRange(i + 1, 6).setValue(today);
    }
  }
}
```

The important part was not the email. It was the guardrails. Without the "last reminder" check, a bad date format could spam a client
