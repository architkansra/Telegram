# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Use

I run five automated workflows that handle form responses, email reminders, and repository notifications. My monthly infrastructure bill is exactly zero dollars. I did not get here by signing up for every "free forever" plan I could find. I got here by picking tools that stay free at the scale I actually need, and by accepting that free means I am responsible for the maintenance.

## The Free Stack

I rely on four tools. None of them require a credit card to start, and none of them have asked me for one yet.

**GitHub Actions**  
I use this for anything tied to code or a schedule. The free tier includes enough build minutes for personal automation. I use cron syntax to trigger jobs on a timer, so a workflow can run every morning without me touching it.

**Google Apps Script**  
This runs JavaScript inside Google’s ecosystem. I connect it to Google Sheets, Gmail, and Google Forms. It has a built-in trigger system, so I can tell a script to run daily or hourly without managing a server.

**n8n**  
I self-host n8n on a small machine I already own. It gives me a visual workflow builder. Because I host it myself, there is no per-execution fee. The trade-off is that I handle updates and uptime.

**Telegram**  
I use a Telegram bot as a notification channel. It is free to create a bot, and messages cost nothing. I send alerts from GitHub Actions and n8n directly to my phone.

## Three Workflows I Run

### Workflow 1: Spreadsheet to Email Reminder

I keep a Google Sheet with a list of tasks and a column for due dates. An Apps Script reads the sheet every morning. If a due date is today, the script sends an email to the address in the next column.

Here is the core logic:

```javascript
function sendReminders() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
  const data = sheet.getDataRange().getValues();
  
  data.forEach((row, index) => {
    if (index === 0) return; // skip header
    
    const task = row[0];
    const dueDate = new Date(row[1]);
    const email = row[2];
    const today = new Date();
    today.setHours(0, 0, 0, 0);
    
    if (dueDate.getTime() === today.getTime()) {
      MailApp.sendEmail(email, 'Task Due Today', task);
    }
  });
}
```

I set a time-driven trigger to run this function once per day. It costs nothing, and it means I do not manually check the sheet.

### Workflow 2: GitHub Issue to Chat Notification

When someone opens an issue in one of my repositories, I want to know immediately without checking email. I created a GitHub Action that triggers on `issues: opened`. The action sends an HTTP POST to a Telegram bot webhook with the issue title, number, and link.

The workflow file looks like this:

```yaml
name: Notify on Issue
on:
  issues:
    types: [opened]

jobs:
  notify:
    runs-on: ubuntu-latest
    steps:
      - name: Send Telegram Message
        run: curl -X POST "https://api.telegram.org/bot${{ secrets.BOT_TOKEN }}/sendMessage" \
          -d "chat_id=${{ secrets.CHAT_ID }}" \
          -d "text=New issue #${{ github.event.issue.number }}: ${{ github.event.issue.title }}"
```

I store the bot token and chat ID as GitHub secrets so they are not visible in the repository. The action runs on GitHub’s infrastructure, so I
