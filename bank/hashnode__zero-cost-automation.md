# Zero-cost automation

# Zero-Cost Automation: How I Run Workflows Without Paying for SaaS

I stopped paying for automation tools after my monthly bill hit $29 for a workflow that ran fewer than fifty times. I rebuilt the same process using free tiers and self-hosted software, and it has run for months without costing anything. Here is exactly what I use, how I set it up, and where it breaks.

## The Stack I Actually Use

I rely on four tools that cost nothing for personal-scale automation:

- **GitHub Actions**: 2,000 free CI minutes per month on private repositories. I use it to run scheduled Python scripts.
- **n8n (self-hosted)**: I run it in a Docker container on a Raspberry Pi. The desktop app is also free for local use. It handles visual workflow logic without a monthly subscription.
- **Google Apps Script**: Free with any Google account. I use it to read and write Google Sheets, then trigger emails or Slack messages.
- **Telegram Bot API**: Free. I use it as a notification channel because it requires no credit card and no SMTP configuration.

## A Concrete Workflow I Built

I automate price checks on a single product page and alert myself when the price drops.

**Step 1: The script.** I wrote a 30-line Python script that uses `requests` and `BeautifulSoup` to scrape a price element, compares it to the last stored value in a local SQLite database, and sends a Telegram message if the price changed.

**Step 2: The schedule.** I push the script to a private GitHub repository and add a workflow file under `.github/workflows/`:

```yaml
name: price-check
on:
  schedule:
    - cron: '0 */6 * * *'
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: pip install requests beautifulsoup4
      - name: Run checker
        env:
          TELEGRAM_TOKEN: ${{ secrets.TELEGRAM_TOKEN }}
          CHAT_ID: ${{ secrets.CHAT_ID }}
        run: python check_price.py
```

This runs every six hours. GitHub Actions gives me roughly 83 hours of free compute per month on private repos, so this single job uses a small fraction of the allowance.

**Step 3: Secrets.** I store `TELEGRAM_TOKEN` and `CHAT_ID` in the repository's Secrets settings. The script reads them from environment variables, so credentials never appear in the code.

**Step 4: Local fallback.** If GitHub Actions is down or I hit the minute limit, I run the same script manually from my laptop using `python check_price.py`. It takes about 15 seconds.

## Where I Use No-Code Instead

Not everything needs a custom script. For simple app-to-app triggers, I use the free tier of Zapier, which allows 100 tasks per month. I connect a Typeform submission to a Google Sheet row. That is one zap, two steps, and zero cost as long as I stay under the task limit. When I need more than 100 tasks, I move the logic to n8n or Apps Script rather than upgrade.

## The Honest Limitation

Free tiers are built to encourage upgrades, not to support unlimited scale. GitHub Actions will stop running jobs once monthly minutes are exhausted. Zapier disables zaps after 100 tasks. Self-hosted n8n means I am responsible for updates, backups, and uptime; if my Raspberry Pi loses power, the workflow stops. Zero-cost automation trades money
