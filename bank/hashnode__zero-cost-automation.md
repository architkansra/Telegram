# Zero-cost automation

# Building a Zero-Cost Automation Stack

I used to pay for automation until the subscription bills exceeded the revenue the automations were generating. I moved every recurring task to free tiers and self-hosted open-source tools. My total monthly cost for automation is now zero. Here is the exact stack I run and one complete workflow I use in production.

## The tools

**n8n (self-hosted)**
I run n8n in Docker on a spare machine with 2 GB of RAM and one CPU core. That is enough to orchestrate workflows that fetch data, transform it, and send notifications. I manage updates with Docker Compose, and the entire container uses roughly 500 MB of memory at idle.

**GitHub Actions**
For tasks that need a public IP address or should not run on my home network, I use GitHub Actions scheduled with cron syntax. The free allowance covers 2,000 minutes per month for private repositories, which is more than enough for a few daily checks.

**Google Apps Script**
When an automation needs to read or write Google Sheets, send Gmail, or trigger on a calendar event, I use Apps Script. It runs on Google's infrastructure at no cost, with a daily trigger limit that has never blocked my personal workflows.

**Telegram Bot API**
I send all alerts through a private Telegram bot. The API is free, message delivery is instant, and I can add buttons to trigger manual actions from my phone without opening a dashboard.

**Cloudflare Workers**
For lightweight webhook receivers and API glue, I use Cloudflare Workers. The free tier allows 100,000 requests per day. I use it to accept incoming webhooks from services that cannot call my home IP directly.

## One complete workflow: price-change monitor

I built a workflow that monitors five product pages and alerts me when the price drops by more than 10 percent.

1. **Schedule:** GitHub Actions runs a Python script every six hours using `cron: '0 */6 * * *'`.
2. **Fetch:** The script requests the HTML of each page and extracts the price with a CSS selector. It stores the previous price in a JSON file committed to the repository.
3. **Compare:** If the new price is at least 10 percent lower than the stored price, the script sends an HTTP POST to a Cloudflare Worker.
4. **Forward:** The Worker validates a secret token and forwards the message to the Telegram Bot API.
5. **Notify:** I receive a message like `Product X dropped from $89.00 to $78.50 (-12%)` with a link to the page.
6. **Archive:** The script commits the updated JSON file back to the repository so the next run has a new baseline.

The full Python script is under 80 lines and depends only on `requests` and `beautifulsoup4`.

## The honest limitation

Zero-cost automation trades money for maintenance. Free tiers have rate limits, self-hosted Docker containers need occasional security updates, and a cron job that fails silently will not email you unless you build that alerting yourself. I spend roughly one hour per month fixing broken selectors, rotating expired tokens, or restarting containers after a power outage. If you need guaranteed uptime or immediate support when something breaks, a paid service is cheaper in terms of your time.

If you want to start, pick one repetitive task, move it to a free tier first, and only self-host once you are comfortable debugging it at 11 PM.
