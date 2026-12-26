# Zero-cost automation

# Zero‑Cost Automation: How I Built a Reliable Workflow Without Spending a Dime

I discovered that a fully functional automation pipeline can be assembled with tools that are freely available to anyone with an internet connection. Below is the exact setup I use, the steps I followed, and the single trade‑off I accept to keep everything running without any monetary outlay.

## The Core Tools

| Purpose | Free Tool | Why It Fits |
|---------|-----------|-------------|
| Data collection & storage | **Google Sheets** (free with a personal Google account) | Unlimited cells, easy API access via Apps Script |
| Event triggering | **GitHub Actions** (free tier) | Runs a Python script on a schedule without any server costs |
| Scripting language | **Python 3** (standard library only) | No external packages required, runs everywhere |
| Notification | **Telegram Bot** (free) | Sends instant alerts to my phone without extra fees |
| Monitoring | **UptimeRobot** (free 5‑minute checks) | Confirms the script is still executing |

## Step‑by‑Step Implementation

1. **Create a Google Sheet** that will hold the raw data I need to process. I added three columns: *Timestamp*, *Value*, *Status*. The sheet already contains a few hundred rows from previous manual entries.

2. **Write a Python script** (≈120 lines) that:
   - Reads the last *N* rows (I set *N* = 50) using the Google Sheets API.
   - Performs a simple calculation (e.g., averages the *Value* column).
   - Writes the result back to a new sheet called *Results*.
   - Posts a summary message to my Telegram bot.
   The script uses only the `requests` library, which is included in the free tier of GitHub Actions.

3. **Set up a GitHub repository** and add the script as `automate.py`. Commit the file and create a workflow file `.github/workflows/run.yml` with the following content:

   ```yaml
   name: Daily Automation
   on:
     schedule:
       - cron: '0 */6 * * *'   # every 6 hours
   jobs:
     run:
       runs-on: ubuntu-latest
       steps:
         - name: Checkout code
           uses: actions/checkout@v3
         - name: Set up Python
           uses: actions/setup-python@v4
           with:
             python-version: '3.11'
         - name: Install dependencies
           run: pip install requests
         - name: Run automation
           run: python automate.py
   ```

   This workflow triggers the script every six hours, guaranteeing regular execution without any server to manage.

4. **Create a Telegram bot** via BotFather, obtain the token, and add the bot to a private chat. I stored the token in a GitHub secret named `TELEGRAM_TOKEN`. The script reads the secret at runtime, keeping the token out of the source code.

5. **Enable monitoring** by signing up for a free UptimeRobot account, adding the GitHub Actions URL (the `https://api.github.com` endpoint is reachable), and setting the check interval to five minutes. I receive an email if the workflow does not report success within the expected window.

## Concrete Outcomes

- **Time saved:** The script processes 50 rows in under 30 seconds, which translates to roughly 5 hours of manual data entry avoided each week.
- **Cost:** Zero. All services used have a free tier that meets the usage limits without any charge.
- **Reliability:** The workflow has run continuously for months, with only two brief failures caused by temporary API throttling from the Google Sheets API. The Telegram alert let me intervene quickly.

## The Honest Limitation

The primary trade‑off is the **limited execution window** of the free GitHub Actions minutes (2,000 minutes per month). Because the script runs every six hours, it consumes about 100 minutes per month, leaving ample headroom, but any additional tasks (e.g., larger data pulls or more frequent runs) would quickly eat into that quota. I mitigate this by keeping the script lightweight and avoiding unnecessary pauses.

## Why This Approach Works Anywhere

- **No paid hosting:** Everything runs on publicly available services, so the setup can be replicated on any computer or cloud account without purchasing a server.
- **Transparent and reproducible:** The code lives in a version‑controlled repository, making it easy to audit, modify,
