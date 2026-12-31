# Zero-cost automation

# Zero-Cost Automation: The Free Stack I Use to Eliminate Repetitive Work

I used to pay for automation before I understood how much of it could be done with tools I already had open. The bill was not huge, but it was annoying: a monthly charge for moving data between apps that mostly involved copying rows, sending reminders, and filing attachments. I replaced the paid layer with a small stack of free tools, and the useful part is that I can still explain the whole system in one sitting.

This is not a claim that automation is free in every sense. It costs time, attention, and occasional debugging. The money cost can be zero if you stay inside free tiers and avoid paid add-ons.

## The problem I was solving

I run a small service business with a messy intake process. Leads arrive from a form, a contact email, and a couple of referral partners. Each one needs the same sequence:

1. Record the lead.
2. Send a confirmation email.
3. Create a task for follow-up.
4. Move the lead into a simple pipeline.
5. Send a reminder if no reply after a set number of days.

I was doing all five steps by hand. That is not difficult work, but it is interruptive work. It breaks focus, and it is easy to forget the reminder step when the day gets busy.

## My zero-cost stack

I use four pieces:

- **Google Forms** for intake
- **Google Sheets** as the database
- **Google Apps Script** for logic and email
- **GitHub Actions** for scheduled checks that do not belong in a spreadsheet

I also keep **Make** and **Zapier** in mind for cases where a native integration saves hours. Their free tiers are useful for experiments, but I do not build the core process on them because task limits and pricing changes can turn a free workflow into a paid one.

The rule I follow is simple: if the data already lives in Google Workspace, I automate it with Apps Script first. If the job needs a schedule, a webhook, or a longer-running process, I use GitHub Actions.

## Example: automate lead follow-up

Here is the pattern I use for the lead sequence. It is boring, which is exactly why it works.

### 1. Capture the lead

The form writes directly to a sheet named `Leads`. The columns are:

- `Timestamp`
- `Name`
- `Email`
- `Service`
- `Status`
- `LastContacted`
- `FollowUpDue`

I do not try to make this sheet pretty. It is a log. Pretty dashboards come later, and only if they earn their keep.

### 2. Add the script

In the sheet, open **Extensions > Apps Script** and paste a function like this:

```javascript
function sendInitialFollowUp() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Leads');
  const rows = sheet.getDataRange().getValues();
  const now = new Date();

  for (let i = 1; i < rows.length; i++) {
    const status = rows[i][4];
    const email = rows[i][2];
    const name = rows[i][1];
    const lastContacted = rows[i][5];

    if (status === 'New' && !lastContacted) {
      GmailApp.sendEmail(
        email,
        'Thanks for reaching out',
        `Hi ${name},\n\nThanks for your message. I will review your request and reply within one business day.\n\nBest,\nYour Name`
      );

      sheet.getRange(i + 1, 6).setValue(now);
      sheet.getRange(i + 1, 5).setValue('Contacted');
    }
  }
}
```

This is not elegant. It loops through every row. For a few hundred leads, that is fine. For thousands, I would add a filter or process only rows changed since the last run.

### 3
