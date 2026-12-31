# Zero-cost automation

# Zero-Cost Automation: The Stack I Use to Run a Business Without Paying for Tools

I run a small consulting practice on a strict rule: no paid SaaS for automation. Every workflow below costs $0 and runs on free tiers or self-hosted open source. The total recurring cost is zero, and the only thing I pay is attention.

## The Stack

- **n8n, self-hosted** on an Oracle Cloud "Always Free" ARM instance. That tier gives 4 OCPUs and 24 GB RAM at no cost. I run n8n in Docker with Postgres for storage.
- **Google Apps Script** for anything touching Gmail, Sheets, or Drive. It runs inside Google's infrastructure and needs no server.
- **A Telegram bot** for notifications. Free, instant, and more reliable than email for "something broke" alerts.
- **GitHub Actions** for scheduled Python jobs. Free for public repositories and 2,000 minutes per month for private ones.
- **SQLite** for small datasets. It lives next to the script and needs no database server.

## Three Automations That Actually Save Hours

### 1. Invoice chaser

A Google Sheet holds invoices: Client, Email, Amount, Due Date, Status, Last Reminder. An Apps Script function runs daily via a time-driven trigger. For any invoice unpaid past its due date, it sends a reminder at day 7, day 14, and day 30, then stops and flags the row for manual follow-up.

That single script removed roughly two hours of manual chasing per week and cut late payments noticeably.

The core function:

```javascript
function chaseOverdue() {
  const sheet = SpreadsheetApp.getActive().getSheetByName('Invoices');
  const rows = sheet.getDataRange().getValues();
  const now = new Date();
  rows.slice(1).forEach((r, i) => {
    const [client, email, amount, due, status, last] = r;
    if (status === 'Paid' || !due) return;
    const days = Math.floor((now - new Date(due)) / 86400000);
    if (days < 7) return;
    const step = days >= 30 ? 3 : days >= 14 ? 2 : 1;
    if (last && new Date(last) > new Date(now.getTime() - 6*86400000)) return;
    GmailApp.sendEmail(email, `Invoice reminder #${step}`, `Hi ${client}, invoice of ${amount} is ${days} days overdue.`);
    sheet.getRange(i + 2, 6).setValue(now);
    if (days >= 30) sheet.getRange(i + 2, 5).setValue('Escalate');
  });
}
```

### 2. Lead capture to Sheet plus ping

A web form posts to an n8n webhook. The workflow validates the email, appends a row to a Google Sheet, and sends me a Telegram message with the lead's name and source. Setup took about five minutes. I never miss a lead because I was away from my inbox.

### 3. Weekly report

A Python script runs on GitHub Actions on a cron schedule. It pulls data from two APIs, aggregates it, renders a PDF with matplotlib, and emails it to me. The whole thing lives in a public repository, so Actions minutes are free.

## The Honest Trade-off

Zero-cost automation is not free time. It is a trade of money for maintenance. Self-hosted n8n needs updates and occasional restarts. Free tiers change their limits without warning. Apps Script has a six-minute execution cap per run and daily quotas. When an integration breaks, I am the on-call engineer.

The other cost is fragility. A free API that changes its response shape at 2 a.m. breaks the workflow, and nothing alerts me except the Telegram ping I wired in myself. I have lost a few mornings to debugging that a paid, supported tool would have handled quietly.

## How I Would Start

Pick one repetitive task you do every week. Automate only that. Use Apps Script if it touches Google tools, n8n if it connects multiple services, GitHub Actions if it is a scheduled script. Add
