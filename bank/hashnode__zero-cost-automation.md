# Zero-cost automation

# How I Automated 80% of My Workday for $0

Most automation content assumes you have a Zapier budget, a dedicated server, or a team of engineers. I had none of those. I had a free GitHub account, a spare laptop that could stay awake, and about six evenings of tinkering. Over roughly four months of iteration, I got to a point where about four-fifths of my repetitive daily tasks run without me touching them. The cash outlay stayed at zero the entire time, and I want to walk through exactly what I built and where it broke.

## The Starting Point

My day job involved three recurring chores: pulling data from three dashboards into a single spreadsheet, sending status updates to a Slack channel, and filing expense receipts into a folder with consistent naming. None of it was hard. All of it was mind-numbing. I estimated I was spending close to ninety minutes a day on this, which is about seven and a half hours a week. That was my target to reclaim.

I did not want to pay for Zapier, Make, or n8n cloud. I also did not want to hand over credentials to a third-party automation SaaS that I did not control. So the constraint was simple: everything had to run on infrastructure I already owned or that was genuinely free for personal use.

## The Stack I Settled On

After trying a few combinations, here is what stuck:

- **GitHub Actions** for scheduled jobs. The free tier gives 2,000 minutes per month on Linux runners. That is more than enough if you keep jobs short.
- **Python 3.11** with `requests`, `pandas`, `openpyxl`, and `slack-sdk`. All free.
- **Google Sheets API** for the spreadsheet target. Free with a service account.
- **A self-hosted n8n instance** running in a Docker container on an old laptop. Community edition, no license cost.
- **cron** on that same laptop for anything that needed to run locally and not on GitHub's servers.

I want to be precise about why both. GitHub Actions handles anything stateless and credential-light: fetching public-ish dashboards, transforming data, pushing to Sheets. The local n8n instance handles anything that needs my browser session cookies or local file access, like receipt parsing and screenshot capture. Splitting them this way meant neither system had to do something it was bad at.

## The Three Automations

### 1. Dashboard to Spreadsheet (GitHub Actions)

Every weekday morning at 07:15, a workflow runs. It authenticates to three internal dashboards using saved API tokens stored as GitHub Secrets, pulls the previous day's metrics, normalizes the column names with pandas, and appends a new row to a Google Sheet.

```yaml
name: daily-metrics
on:
  schedule:
    - cron: "15 7 * * 1-5"
jobs:
  pull:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: pip install -r requirements.txt
      - run: python pull_metrics.py
        env:
          DASH_A_TOKEN: ${{ secrets.DASH_A_TOKEN }}
          SHEET_CREDS: ${{ secrets.SHEET_CREDS }}
```

The script itself is about ninety lines. The trickiest part was not the HTTP calls, it was normalizing date formats across the three dashboards, which all used different conventions. I wrote a small helper that tries four formats and falls back to `dateutil` parsing. That one function saved me more debugging time than anything else in the project.

Total run time: about forty seconds. Monthly minutes consumed: roughly 2,000 seconds, or about thirty-three minutes. Well inside the free tier.

### 2. Slack Status Updates (GitHub Actions)

Same workflow, second step. After the spreadsheet updates, a short script reads the new row and posts a formatted message to a Slack channel using a bot token. The message includes the three key numbers, a delta from the previous day, and a link to the sheet.

```python
from slack_sdk import WebClient
client = WebClient(token=os.environ["SLACK_BOT_TOKEN"])
client.chat_postMessage(
    channel="#team-metrics",
    text=f"Yesterday: {revenue} revenue, {tickets} tickets, {nps} NPS. Deltas: {dr}, {dt}, {dn}. Full sheet: {sheet_url}"
)
```

This took maybe two hours to get right, mostly because I wanted the deltas to show arrows and color-coded text. Slack's mrkdwn does not support color, so I settled on emoji. Yes, this is the one place I allowed emojis, and only because they carry information.

### 3. Receipt Filing (Local n8n)

This one runs on the laptop. A watcher node monitors a folder called `incoming-receipts`. When a new file lands there, n8n runs it through a small Python node that uses OCR to extract the vendor name, date, and amount. It then renames the file to `YYYY-MM-DD_vendor_amount.pdf` and moves it into a tax-year folder.

The OCR is done with Tesseract, which is free and runs locally. Accuracy is about 85% on clean receipts and worse on crumpled ones or thermal paper that has faded. I accept that. The 15% failure rate means I manually check the folder once a week for misnamed files. That takes about five minutes.

## What I Learned About Free Infrastructure

**GitHub Actions cron is not precise.** Scheduled workflows can be delayed by up to fifteen minutes during high-load periods. For a daily metrics summary, this does not matter. For anything time-critical, it would.

**Secrets management on free tiers is real but limited.** GitHub Secrets is fine for tokens. For anything more complex, like a service account JSON for Google, you base64-encode it and store it as one secret, then decode at runtime. This works but feels fragile. I keep a backup of the decoded file on an encrypted USB drive.

**Free tiers change.** I started this project assuming GitHub Actions would stay free at 2,000 minutes. That is still true today, but I have a monthly reminder to check the billing page. If it ever disappears, my fallback is to move the cron jobs to the local laptop and run them with `systemd` timers.

## The Honest Trade-off

The limitation I have to admit: this system is brittle in ways that paid tools are not. When a dashboard changes its HTML structure, my scraper breaks silently and I do not notice until the Slack message looks wrong. When the laptop sleeps, n8n stops. When GitHub has an outage, the morning job simply does not run, and there is no alert because I never built one.

I have mitigated some of this. The scraper now writes a heartbeat file to the sheet, and a separate small check flags if no row was added by 09:00. But that check itself is another piece of automation that
