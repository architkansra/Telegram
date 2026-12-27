# Zero-cost automation

# Zero-Cost Automation: My Free-Tool Stack and One Honest Catch

I built my first zero-cost automation because I refused to pay $19 a month to move data between two apps. It was a Python script running on GitHub Actions, checking a webpage every six hours and sending me a Telegram message when the price changed. That workflow still runs. It cost nothing to set up, and it still costs nothing to run.

Here is exactly how I structure zero-cost automation, the tools I use, and the trade-off I accept every time.

## The rule I follow

I only use tools with a permanent free tier, open-source software I can self-host, or services with generous enough quotas that a personal workflow never touches the paid plan. I do not use "free trial" automation. If the free tier expires in 14 days, it is not part of my stack.

My core stack:

- **GitHub Actions** for scheduled execution. Free accounts get 2,000 minutes per month for private repositories. A 10-minute daily job uses about 300 minutes a month, leaving headroom for several workflows.
- **Google Apps Script** as a free glue layer. It can read and write Google Sheets, send emails, and expose webhooks that receive data from other services.
- **Telegram Bot API** for notifications. Creating a bot is free, and messaging yourself costs nothing.
- **n8n** self-hosted via Docker when I need a visual workflow builder. I run it on an always-free cloud instance or an existing machine I already power on.
- **Python with requests and BeautifulSoup** for scraping and API calls. All open source.

## A concrete workflow I run

One automation monitors a product page and alerts me when the price drops below a threshold.

Step 1: Write a Python script that fetches the page, parses the price element, and compares it to my target number.

Step 2: Save the script in a private GitHub repository.

Step 3: Create a GitHub Actions workflow file that runs the script on a cron schedule. I use `0 */6 * * *` to run every six hours.

Step 4: If the condition is met, the script sends an HTTP POST to a Telegram bot webhook with the product name and price. It also calls a Google Apps Script webhook that appends the result to a spreadsheet for history.

Step 5: Commit and push. GitHub handles the scheduling and execution.

This workflow runs roughly 120 times per month. At two minutes per run, that is 240 minutes, well under the 2,000-minute GitHub Actions free tier. Telegram and Google Apps Script remain free at this volume.

## Where I draw the line

I do not automate financial transactions with zero-cost tools. If money moves, I use a paid service with audit logs and support. Zero-cost automation is fine for monitoring, notification, data movement, and personal productivity. It is not appropriate for anything where a silent failure costs me real money.

## The honest limitation

Free tiers are built around limits, and the biggest one is time. A zero-cost automation often takes three times longer to build than a paid no-code alternative because I am debugging API rate limits, managing cron syntax, and patching scrapers when a website changes its HTML structure. I trade money for maintenance hours. That trade is worth it for personal projects, but it is not free in the way people assume.

## How to start

Pick one repetitive task that takes under five minutes and happens on a schedule. Find a free tool that can trigger it. Write the smallest possible script that does the job. Run it once manually, then automate the trigger. Add monitoring only after the core logic works.

Start small, keep the dependencies minimal, and treat every free tier as a constraint to design around
