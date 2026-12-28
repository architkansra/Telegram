# Zero-cost automation

# Zero-Cost Automation: My Free-Tier Stack

I built my first automated earning pipeline with zero monthly software costs. It runs on a combination of free tiers, self-hosted open-source tools, and a few scripting tricks I picked up while breaking things. Below is the exact setup I use, the numbers that matter, and the trade-off I accept every month.

## The stack I actually run

I do not pay for automation software. My stack costs $0 per month, and it is held together by four layers:

**1. GitHub Actions**  
I use this as the scheduler and compute engine. The free tier gives 2,000 minutes per month for public repositories. I write small Python or Bash scripts that run on a schedule, pull data from APIs, and push results to a Google Sheet or a Telegram bot. I keep the scripts under 100 lines so they finish well within the six-hour job timeout.

**2. Google Apps Script**  
This acts as lightweight glue between Google Sheets, Gmail, and external webhooks. A single script can monitor a spreadsheet for new rows and fire a POST request to n8n whenever a value changes. The execution quota is generous enough for personal use—I rarely come close to the daily limit.

**3. Self-hosted n8n**  
I run n8n in a Docker container on hardware I already own. It handles the visual workflow logic: receiving webhooks, transforming JSON, filtering rows, and sending notifications. Because I host it myself, there are no per-workflow fees. The only cost is electricity and the occasional restart when a container hangs.

**4. Telegram Bot API**  
All alerts go through a private Telegram bot I created via BotFather. It is free, has no message limits for personal bots, and gives me instant mobile notifications when a workflow succeeds or fails.

## A concrete workflow example

Here is one automation I run end-to-end for $0:

1. A Google Form collects input and writes responses to a Google Sheet.
2. Google Apps Script watches that sheet. When a new row appears, it sends a webhook to my self-hosted n8n instance.
3. n8n validates the payload, checks a second sheet for duplicate entries, and enriches the data with a public API.
4. If the data passes validation, n8n sends a formatted message to my Telegram bot and logs the result back to the sheet.
5. A separate GitHub Action runs once per day to clean old rows and back up the sheet to a GitHub repository as CSV files.

The entire chain triggers in under thirty seconds. I track roughly 200 to 400 events per month across all workflows, which stays comfortably inside the free quotas of every tool listed above.

## Specific limits I watch

Free tiers are not unlimited. I keep a running list of hard stops so nothing breaks silently:

- GitHub Actions: 2,000 minutes/month for public repos; 500 MB storage for artifacts.
- Google Apps Script: 100 triggers per day per script; 90 minutes maximum execution time per run.
- Make.com (if I use it as a backup): 1,000 operations/month on the free plan.
- Telegram Bot API: no hard message cap for personal bots, but rate limits apply if I broadcast to groups.

I log every run to a private GitHub repository. If a workflow fails, the action creates an issue automatically so I can fix it before data piles up.

## The honest trade-off

The biggest limitation is maintenance. Because nothing is managed for me, I am the support team. When Docker updates break a container image, when Google changes an API scope, or when a free tier silently changes its quota, I have to diagnose and fix it myself. Zero-cost automation trades
