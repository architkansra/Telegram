# Zero-cost automation

# Zero-Cost Automation: My Free-Tool Stack for Repetitive Work

I stopped paying for automation tools after I realized most of my workflows ran once a day and took less than thirty seconds to execute. Paying twenty dollars a month for a scheduled task felt wasteful, so I rebuilt everything on free tiers and self-hosted open-source tools. Here is how I do it, what I use, and where it falls short.

## The tools I actually run

I rely on three pieces of infrastructure that cost nothing:

- **GitHub Actions**: 2,000 free minutes per month for public repositories, which is more than enough for scheduled scripts and lightweight CI-style jobs.
- **n8n self-hosted**: I run this on a small VPS I already pay for for other projects. The community edition is free, and it handles visual workflow building without a monthly subscription.
- **Google Apps Script**: Free for personal Google accounts. It handles spreadsheet manipulation, Gmail triggers, and Calendar events without any server management on my end.

For notifications, I use a Telegram bot. The Bot API is free, and I can send messages to myself or a private channel without hitting a paywall.

## A concrete example: price monitoring

One of my automations checks a product page once every six hours and messages me on Telegram if the price drops. Here is the exact flow:

1. I created a Telegram bot through BotFather and saved the API token.
2. I wrote a Python script that requests the target page, parses the price with BeautifulSoup, compares it to the last known price stored in a JSON file, and sends a Telegram message if there is a decrease.
3. I pushed the script to a private GitHub repository.
4. I added the Telegram token and chat ID as encrypted repository secrets.
5. I created `.github/workflows/price-check.yml` with a cron schedule:

```yaml
name: Price Check
on:
  schedule:
    - cron: '0 */6 * * *'
  workflow_dispatch:

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: pip install requests beautifulsoup4
      - name: Run monitor
        env:
          TELEGRAM_TOKEN: ${{ secrets.TELEGRAM_TOKEN }}
          TELEGRAM_CHAT_ID: ${{ secrets.TELEGRAM_CHAT_ID }}
        run: python monitor.py
```

The workflow runs on GitHub’s infrastructure. I do not manage a server for this specific task, and I do not pay for execution time because it stays well under the monthly free allowance.

## Another example: spreadsheet cleanup

I have a Google Sheet where I log expenses. Every Monday at 8:00 AM, an Apps Script archives rows older than ninety days into a separate sheet and sends me a summary email. Because it runs inside Google’s ecosystem, there is no server to provision, no secrets to rotate, and no cron syntax to debug. I wrote the function once, set a trigger in the Apps Script editor, and it has run unattended for months.

## Where free automation breaks down

The honest trade-off is reliability. When a paid service fails, there is usually support or an SLA. When my self-hosted n8n instance crashes at 2:00 AM, I am the on-call engineer. I have to monitor uptime, handle Docker updates, and restore from backups myself. Free tiers also impose hard limits: GitHub Actions stops after my minutes run out, Telegram bots have message rate limits, and Google Apps Script enforces daily quotas on email sends. I cannot automate everything for zero cost; I
