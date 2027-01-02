# Zero-cost automation

# Zero-Cost Automation: How I Remove Repetitive Work Without Paying for Tools

Most of my automation started with annoyance, not ambition. A form entry would arrive, I would copy it into a sheet, send a confirmation email, add a task, then forget the follow-up. The work was small, but it kept interrupting real work. I did not want another subscription, so I built the system from tools I already had access to at no cost.

This is the stack I use, the exact order I set it up, and the place where the zero-cost promise breaks.

## The rule I use before automating anything

I only automate tasks that are boring, repeatable, and easy to verify. If a task requires judgment, taste, or a conversation, I leave it manual. Automating a bad process just makes the bad process faster.

My threshold is simple: the task must happen often enough that I can describe every step without thinking. If I cannot write the steps in five lines, I am not ready to automate it.

I also keep one manual escape hatch. Every automated flow sends a copy to a queue I review twice a week. If the automation makes a mistake, I catch it before it becomes a customer problem.

## The four tools I lean on

### 1. Google Apps Script

Apps Script is the quiet workhorse. It lives inside Google Sheets, Docs, Forms, and Gmail. I use it for rules that are too specific for no-code tools but too small to justify a server.

A simple example: when a Google Form collects a lead, I want a row in a sheet, a confirmation email, and a Telegram message. The script below does that.

```javascript
function onFormSubmit(e) {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Leads');
  const values = e.namedValues;
  const name = values['Name'][0];
  const email = values['Email'][0];
  const need = values['What do you need?'][0];

  sheet.appendRow([new Date(), name, email, need, 'new']);

  GmailApp.sendEmail(email, 'Thanks for reaching out', 
    `Hi ${name},\n\nI received your request about: ${need}\nI will reply within one business day.`);

  const telegramToken = PropertiesService.getScriptProperties().getProperty('TELEGRAM_TOKEN');
  const chatId = PropertiesService.getScriptProperties().getProperty('CHAT_ID');
  UrlFetchApp.fetch(`https://api.telegram.org/bot${telegramToken}/sendMessage`, {
    method: 'post',
    payload: { chat_id: chatId, text: `New lead: ${name} — ${need}` }
  });
}
```

The secrets live in script properties, not in the code. That matters because shared sheets get copied, exported, and accidentally forwarded.

### 2. Make

Make’s free tier gives me 1,000 operations per month. That is enough for low-volume workflows: new subscriber to newsletter list, form to CRM, invoice PDF to cloud storage. I use Make when I need visual branching, retries, or connections to services that do not have a simple API.

I keep each scenario small. One scenario does one job. When a scenario grows beyond six modules, I split it. Large scenarios fail in ways that are hard to read at 11 p.m.

### 3. GitHub Actions

I use GitHub Actions for scheduled jobs and repository tasks. The free tier includes 2,000 minutes per month on Linux runners. That is plenty for small Python scripts.

A typical workflow checks a public data source, compares it with yesterday’s stored version, and opens an issue if something changed. The schedule lives in the workflow file:

```yaml
name: Check source changes
on:
  schedule:
    - cron: '0 6 * * *'
  workflow_dispatch:

jobs:
  check:
    runs-on: ubuntu
