# Zero-cost automation

# Zero-Cost Automation: How I Run a Business Workflow for Free

I run a small service business. For the first eighteen months, I spent roughly $40 a month on Zapier and Make.com to move data between forms, a spreadsheet, and email. Then I sat down one weekend and rebuilt the entire thing for nothing. Here is how I did it, what it costs me now, and the one trade-off I accepted to get there.

## The Setup I Started With

My workflow is boring, which is exactly why it was expensive to automate:

1. A client fills out a Typeform intake form.
2. Their answers land in a Google Sheet.
3. I get an email with the key fields.
4. A row is created in a project tracker.
5. A Slack message goes to my team channel.
6. A confirmation email goes to the client.

Six steps. Zapier handled it in two Zaps. Make.com handled it in one scenario with six modules. Both billed me for "premium" app connections because Typeform and Slack are gated on free tiers. That is the trick with no-code automation tools: the free tier covers the simple stuff, and the moment you touch a premium connector, you are paying.

## The Rebuild: What I Use Now

I replaced the whole thing with four pieces, all free.

**Google Apps Script** sits at the center. It is JavaScript that runs inside your Google account. It can read sheets, send email, call external APIs, and trigger on form submissions or time-based triggers. Free tier is generous — six minutes of execution per trigger, which is more than enough for a workflow that takes 200 milliseconds.

**Typeform webhooks** are free on every plan, including the free plan. Instead of Typeform -> Zapier -> Sheet, I point Typeform's webhook directly at a Google Apps Script web app. The script receives the JSON payload, parses it, and writes the row.

**Slack incoming webhooks** are free. I create one webhook URL in the Slack app settings and POST a formatted message to it from the script. No Slack API token, no premium connector.

**Gmail via MailApp** is built into Apps Script. `MailApp.sendEmail()` sends from my account, with attachments if needed, and costs nothing.

## The Actual Code

Here is the core of it. It is about 60 lines and took me an afternoon to write and test.

```javascript
function doPost(e) {
  const payload = JSON.parse(e.postData.contents);
  const answers = payload.form_response.answers;

  const name = answers[0].text;
  const email = answers[1].email;
  const budget = answers[2].number;
  const scope = answers[3].text;

  const sheet = SpreadsheetApp.openById('YOUR_SHEET_ID').getSheetByName('Intake');
  sheet.appendRow([new Date(), name, email, budget, scope, 'New']);

  const projectSheet = SpreadsheetApp.openById('YOUR_SHEET_ID').getSheetByName('Projects');
  projectSheet.appendRow([name, scope, budget, 'Unassigned', new Date()]);

  MailApp.sendEmail({
    to: email,
    subject: 'We received your intake',
    body: `Hi ${name},\n\nThanks for reaching out. We will be in touch within two business days.\n\n— The team`
  });

  UrlFetchApp.fetch('https://hooks.slack.com/services/YOUR/WEBHOOK/URL', {
    method: 'post',
    contentType: 'application/json',
    payload: JSON.stringify({
      text: `New intake: ${name} — budget ${budget} — ${scope}`
    })
  });

  return ContentService.createTextOutput(JSON.stringify({status: 'ok'}))
    .setMimeType(ContentService.MimeType.JSON);
}
```

Then I deploy it as a web app: Execute as me, Anyone can access. Copy the URL. Paste it into Typeform's webhook settings. Done.

## A Second Workflow: Scheduled Reminders

I also had a Zapier Zap that ran every morning at 8am, checked the project tracker for rows with status "Overdue", and emailed me a digest. That was another $20/month.

I replaced it with an Apps Script time-driven trigger:

```javascript
function sendOverdueDigest() {
  const sheet = SpreadsheetApp.openById('YOUR_SHEET_ID').getSheetByName('Projects');
  const rows = sheet.getDataRange().getValues();
  const overdue = rows.filter(r => r[3] === 'Overdue');

  if (overdue.length === 0) return;

  const body = overdue.map(r => `• ${r[0]} — ${r[1]}`).join('\n');
  MailApp.sendEmail({
    to: 'me@example.com',
    subject: `${overdue.length} overdue projects`,
    body: body
  });
}
```

I set a trigger: daily, 8am to 9am. In the Apps Script editor, this takes three clicks. No cron syntax, no server.

## What I Actually Saved

Monthly automation spend went from about $40 to $0. Over a year that is $480. More importantly, the failure rate dropped. Zapier and Make occasionally miss a trigger or hit a rate limit and I do not notice for a day. Apps Script runs in my own account, logs to Stackdriver, and fails loudly with an email to me.

## The Honest Trade-Off

Here is the limitation, and it is a real one: **I am now the maintainer.**

When Typeform changes its webhook payload structure, I fix the parsing code. When Google deprecates an API method, I update the script. When a new hire asks "how does our intake work?" I cannot point
