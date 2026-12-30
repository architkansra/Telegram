# Zero-cost automation

# Zero-Cost Automation for Online Earnings

I run my entire online-earning pipeline on tools that cost exactly zero dollars per month. The first time I paid twenty-nine dollars for an automation platform, I made four dollars that month. I canceled the subscription the next day and rebuilt the same workflow using free tiers, open-source triggers, and scripts I host myself.

Here is the stack I use, the exact steps I follow, and the one trade-off I accept.

## The Zero-Cost Stack

These are the tools I rely on. None require a credit card to start, and none charge me as long as I stay inside their free limits.

- **GitHub Pages** — hosts the landing page and thank-you page.
- **Google Forms** — captures email addresses and interest tags.
- **Google Sheets** — stores submissions as a free database.
- **Google Apps Script** — runs server-side logic without a backend.
- **Gmail** — sends the follow-up sequence.
- **Telegram Bot API** — sends me instant alerts when a new lead arrives.
- **GitHub Actions** — runs scheduled checks on a timer.

Total recurring cost: $0.

## The Workflow: Lead to Paid Offer

I built this to automate delivery of a digital product and a short email sequence. It works the same whether the product is a template, a checklist, or a paid course link.

### Step 1: Create the intake form
I make a Google Form with three fields: email address, name, and a dropdown for which product they want. The form is connected to a Google Sheet so every submission lands in a row with a timestamp.

### Step 2: Write the Apps Script
In the Google Sheet, I open Extensions > Apps Script and paste a bound script. The script does three things when a new form response arrives:

1. Appends the data to a "leads" tab.
2. Sends a welcome email with the download link using `GmailApp.sendEmail`.
3. Sends a Telegram message to my private bot so I know the automation fired.

Example logic (simplified):

```javascript
function onFormSubmit(e) {
  const email = e.values[1];
  const name = e.values[2];
  const product = e.values[3];
  
  GmailApp.sendEmail(email, "Your download is ready", "Hi " + name + ",\n\nHere is your link: https://example.com/download/" + product);
  
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName("leads");
  sheet.appendRow([new Date(), email, name, product, "sent"]);
}
```

I set a trigger so `onFormSubmit` runs on every form submission. This costs nothing and runs on Google's servers.

### Step 3: Host the landing page
I write a single HTML file, push it to a GitHub repository, and enable GitHub Pages. The page has one form embedded from Google Forms. When someone submits, the Apps Script handles the rest. No backend, no database fees.

### Step 4: Add a scheduled follow-up
After the welcome email, I want a second email three days later. GitHub Actions runs on a cron schedule. I created a workflow file `.github/workflows/followup.yml` that triggers every morning. The action uses a personal access token to read the Google Sheet via the Sheets API, finds rows where the follow-up column is empty and the timestamp is older than three days, sends the second email through Gmail, and marks the row as done.

The workflow file looks roughly like this:

```yaml
name: Follow-up sequence
on:
  schedule:
    - cron: '0 8 * * *'
jobs:
  send:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v
