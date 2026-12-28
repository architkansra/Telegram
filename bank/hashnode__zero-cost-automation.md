# Zero-cost automation

# Zero-Cost Automation: My Free-Stack Setup for Recurring Tasks

I used to pay a monthly subscription for an automation platform. After the third price increase, I rebuilt the same workflows using only free tools and have not paid for automation since. The setup below is what I actually run. It costs zero dollars per month, requires no credit card, and handles everything from scheduled scraping to notification routing.

## The stack

I use four tools. None of them require a paid plan for the volume I process.

- **GitHub Actions** — scheduled jobs and container runs. The free tier includes 2,000 minutes per month on Linux runners for private repositories, and unlimited minutes for public repositories. I use it for tasks that need to run on a clock.
- **n8n** — self-hosted workflow engine. I run it in a Docker container on an old laptop connected to my home network. The desktop application is also free for local use. It connects to over 300 services without writing glue code.
- **Google Apps Script** — free with a Google account. I use it for spreadsheet cleanup, email parsing, and triggering actions from Gmail or Sheets. It runs on Google's servers, so there is nothing to maintain locally.
- **Discord webhooks** — free incoming webhooks for notifications. I send alerts to a private server so I can see automation output without checking logs.

## A concrete example: price monitor

I track price changes on a product page and get alerted when the price drops below a threshold. Here is the exact flow.

1. **Schedule:** GitHub Actions triggers a workflow every 30 minutes using a cron expression (`*/30 * * * *`).
2. **Fetch:** A Python script requests the page with `requests` and parses the price with `BeautifulSoup`.
3. **Compare:** The script reads the last known price from a small JSON file stored in the repository. If the new price is lower and under my threshold, it proceeds.
4. **Notify:** The script sends a POST request to a Discord webhook URL with the product name, old price, new price, and product link.
5. **Store:** If the check succeeds, the script updates the JSON file and commits it back to the repository so the next run has the latest baseline.

The workflow file looks like this:

```yaml
name: Price Check
on:
  schedule:
    - cron: '*/30 * * * *'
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
          DISCORD_WEBHOOK: ${{ secrets.DISCORD_WEBHOOK }}
          TARGET_URL: ${{ secrets.TARGET_URL }}
          MAX_PRICE: '99.00'
        run: python monitor.py
```

I store secrets in GitHub repository settings under Secrets and variables. The script never touches my primary email or personal accounts.

## A second example: spreadsheet cleanup

Every Monday morning, a Google Apps Script opens a shared Sheet, deletes empty rows, highlights cells with values above 10,000, and sends a summary email to three addresses. The script is bound to the spreadsheet, so it runs under my Google account quota. Apps Script gives free consumer accounts 90 minutes of total execution time per day and 20,000 inbound SMS or email triggers depending on the service, which is more than enough for a weekly cleanup.

To deploy it:

1. Open the Google Sheet.
2. Click Ext
