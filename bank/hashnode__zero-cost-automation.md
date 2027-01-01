# Zero-cost automation

# Zero-Cost Automation for Online Earnings

I run a small affiliate site that brings in a few hundred dollars a month. My entire software stack costs exactly zero dollars per month. I did not get there by stacking free trials that expire after fourteen days. I got there by only using tools with either a permanent free tier or an open-source license I can host myself.

Here is how the system is built, what it costs, and where it breaks.

## The stack I actually use

I keep the stack to four layers. If a tool asks for a credit card to "start for free," I do not use it.

**1. Scheduling and compute: GitHub Actions**
GitHub Actions gives free minutes every month for private repositories (enough for dozens of scheduled workflows). I use it as my cron server. A YAML file triggers a Python script on a schedule. No server to patch, no credit card required.

**2. Scripting: Python 3**
Python handles the logic. I use `requests` for HTTP calls, `BeautifulSoup` for scraping, and `google-auth` for writing to spreadsheets. All open source.

**3. Database and logging: Google Sheets**
Google Sheets acts as my lightweight database. I publish a sheet as a web app using Google Apps Script, which gives me a URL I can POST data to from Python. It costs nothing and works as a simple read-write log.

**4. Alerts: Telegram Bot API**
I created a bot with BotFather and connected it to a private Telegram channel. The Telegram Bot API is free. My scripts send messages to that channel when a job finishes or fails.

## A concrete example: price-drop monitor

I built one automation that checks affiliate product pages for price drops. Here is the exact flow:

1. A GitHub Actions workflow runs every six hours.
2. It executes a Python script that fetches a list of product URLs from a Google Sheet.
3. The script parses each page for the current price.
4. If the price is lower than the last recorded price, it sends a Telegram message with the product name, old price, new price, and affiliate link.
5. It writes the new price back to the same Google Sheet row so the next run knows what changed.

The Python script is roughly eighty lines. The GitHub Actions YAML is about thirty lines. I spent one afternoon writing it, and it has run without monthly hosting fees since then.

## Step-by-step setup

1. Create a GitHub repository for the project.
2. Add a `.github/workflows/monitor.yml` file with a `schedule` trigger using cron syntax (for example, `0 */6 * * *`).
3. Store secrets (Telegram bot token, Google service account JSON) in GitHub repository settings under Secrets and variables.
4. Write a Python script that reads environment variables, fetches data, compares values, and posts updates.
5. Commit and push. GitHub will run the workflow on the schedule you set.

## Numbers that matter

- Monthly software cost: $0.
- GitHub Actions free minutes: enough for a six-hourly check on ten URLs with room to spare.
- Telegram Bot API messages: unlimited for normal use.
- Google Sheets API writes: within the free daily quota for a low-volume site.

## The honest limitation

Free tiers are not built for reliability. GitHub Actions is tied to repository events and scheduled jobs; it is not a general-purpose background server. If a script hangs or a website changes its HTML structure, no one pages me. I find out when I check the Telegram channel or notice stale data in the sheet. I trade support guarantees and uptime SLAs for the absence of a monthly bill. If you need a mission-critical pipeline that cannot miss a single run, zero-cost automation is not the right foundation.
