# Zero-cost automation

# Zero‑Cost Automation That Works Forever

I built a zero‑cost automation pipeline that runs continuously without any subscription fees. The system handles repetitive tasks for my personal and side‑project workflows, and it has been operating without interruption for years.

## The Core Stack

- **GitHub Actions**: I trigger lightweight Python scripts on a schedule. The free tier allows unlimited public workflows and up to 2,000 minutes of execution per month for private repositories; my usage stays well below that limit.
- **Python 3.11**: The scripting language I use for all data pulls, transformations, and pushes. I keep the runtime under 30 seconds per run to stay within the free minute quota.
- **Google Sheets API (free tier)**: I store the master data set in a Google Sheet. The API provides 10,000 requests per day at no cost, which is more than enough for my daily syncs.
- **IFTTT Free Plan**: I create applets that watch the Google Sheet for new rows and fire a webhook to a Telegram bot. The free tier permits up to 3 applets and 15‑minute trigger intervals, which covers my needs.
- **Telegram Bot API**: The bot receives the webhook payload, formats a concise message, and posts it to a private chat. The API allows 30 messages per second, far exceeding my volume.
- **RSS Reader (self‑hosted)**: I run a tiny Node.js script on a free-tier Heroku dyno (or any free container service) that polls an RSS feed every 10 minutes and posts new items to the same Telegram chat.

## Step‑by‑Step Example: Daily Report Generation

1. **Schedule** – I set a GitHub Actions workflow to run at 02:00 UTC every day. The cron expression is `0 2 * * *`.
2. **Pull Data** – The Python script uses `gspread` to read the latest 200 rows from the Google Sheet. This call consumes 200 requests, well under the daily quota.
3. **Transform** – I filter rows where the “status” column equals “ready” and compute a summary total. The script runs in 12 seconds, using 0.6 minutes of the allowed quota.
4. **Push to Telegram** – The script posts a formatted markdown message via the Telegram Bot API. Each message counts as one API call; I send 5 messages, staying far below the per‑second limit.
5. **Archive** – I append the summary to a CSV file stored in a public GitHub repository, enabling versioned history without any storage cost.

## One Honest Limitation

The free tier of IFTTT caps the number of active applets at three. When I need to monitor more than three distinct data sources, I must consolidate triggers or accept a manual step. This trade‑off forces me to keep the automation lean, which actually improves reliability.

## Why It Stands the Test of Time

All components are free, open, and widely supported. There are no vendor‑specific lock‑ins that could disappear overnight. If a service changes its free limits, the core Python scripts can be rerouted to another free endpoint with minimal code changes. The system’s resilience comes from its simplicity and the abundance of no‑cost alternatives.

I rely on this zero‑cost automation to keep my data tidy, my notifications timely, and my workload light, without ever paying a subscription fee. It demonstrates that powerful, reliable automation does not require a budget — just thoughtful tool selection and disciplined limits.
