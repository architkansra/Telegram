# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I automate repetitive tasks without spending a dime by combining free services and simple scripts. Below is the exact setup I use, with concrete tools, numbers, and steps that work regardless of when you read this.

## 1. Choose a trigger that runs on a schedule

I create a **GitHub Actions** workflow in a public repository. The workflow file lives at `.github/workflows/daily.yml` and contains:

```yaml
name: Daily Summary

on:
  schedule:
    - cron: '0 6 * * *'

jobs:
  send-summary:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v3

      - name: Run summary script
        run: ./summarize.sh
```

The `cron` expression tells GitHub to start the job once every day. The free tier of GitHub Actions provides **2,000 minutes** of execution time per month for public repositories, which is more than enough for a lightweight script.

## 2. Write the script that creates the content

I keep the script in the same repository under `summarize.sh`. It does the following:

1. **Reads data** from a Google Sheet that I share with the script via the Google Sheets API. The sheet contains a simple table of daily metrics.
2. **Calculates totals** using `awk` and stores the result in a temporary file.
3. **Formats an email** with the totals and a short paragraph.
4. **Sends the email** through the free tier of **SendGrid**. The SendGrid account is free for up to 100 emails per day, which covers my single‑recipient summary.

The script is only 45 lines of Bash and uses the `curl` command to call the Google Sheets API with an API key stored as a secret named `GSHEET_KEY` in the repository settings.

## 3. Set up the email credentials

In the GitHub repository, I add two secrets:

- `GSHEET_KEY` – the API key for the Google Sheet.
- `SENDGRID_API_KEY` – the API key from SendGrid’s free plan.

Both values are entered via the “Settings → Secrets and variables → Actions” page. No cost is incurred as long as the usage stays within the free limits.

## 4. Test the workflow

I trigger the workflow manually once after setting it up. The “Run workflow” button in the Actions tab lets me start the job instantly. The console output shows the script’s execution and the email being sent. I verify that the email arrives with the correct numbers.

## 5. Monitor usage

GitHub’s Actions dashboard displays the minutes used each month. I keep an eye on the “Usage” tab to ensure I stay under the 2,000‑minute free quota. If I ever approach the limit, I can pause the schedule or reduce the frequency.

## Honest limitation

The free tier of GitHub Actions caps the total execution minutes per month. Heavy usage—such as running a script every hour—can quickly exhaust the quota, forcing a switch to a paid plan or a less frequent schedule. This trade‑off means I must balance automation frequency with the free limits.

---

By chaining a scheduled GitHub Actions job, a concise Bash script, and free APIs for data and email, I achieve fully zero‑cost automation that runs reliably without any recurring fees. The same pattern can be adapted for other repetitive tasks, from data backups to notification alerts.
