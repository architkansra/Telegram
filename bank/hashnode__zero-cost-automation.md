# Zero-cost automation

# Zero-Cost Automation: My $0 Stack for Online Earnings

I built my first automated earner with a free Google Sheet, a 50-line Apps Script, and a Telegram bot. It cost nothing to launch, and it still runs while I sleep. Here is the exact setup I use, the numbers behind it, and the one trade-off you need to accept.

## The tools I actually use

Every piece of this stack has a permanent free tier. I do not pay for hosting, databases, or automation minutes.

- **Google Sheets**: Acts as my lightweight database. It holds up to 10 million cells per spreadsheet, which is more than enough for tracking leads, prices, or content queues.
- **Google Apps Script**: The engine that reads the sheet, runs logic, and sends webhooks. The free allowance is 100 triggers per day per script, which I have never come close to exceeding.
- **GitHub Actions**: Handles scheduled jobs that need more than a simple spreadsheet can do. The free tier gives 2,000 minutes per month for public repositories; my workflows use roughly 15 minutes a month.
- **Telegram Bot API**: Sends alerts when a job finishes or breaks. Free, no credit card required, and I can manage it from my phone.
- **Cloudflare Pages**: Hosts simple landing pages or redirect scripts at no cost, with automatic SSL included.

## A concrete workflow: monitor, match, notify

I run a price-monitor loop that feeds affiliate links. Here is the step-by-step:

1. I list target URLs and threshold prices in a Google Sheet. Currently I track 12 items.
2. An Apps Script runs every six hours. It fetches each page, parses the price, and compares it to my threshold.
3. If a price drops below the threshold, the script writes the row to a "alerts" tab and sends a Telegram message with the product link and my affiliate ID.
4. A second GitHub Action runs once daily, pulls the alerts tab, and formats a markdown post for a static site hosted on Cloudflare Pages.
5. The site updates automatically. Visitors click the affiliate link, and if they buy, I earn a commission.

In a typical month, this loop sends about 40 notifications and generates a handful of sales. The revenue is modest, but the cost is exactly zero.

## Scaling without spending money

When I wanted to add email alerts instead of just Telegram, I connected a free SMTP relay that allows 12,000 emails per month. I use a custom domain through a free DNS provider, and I point a subdomain to my Cloudflare Pages site. No part of this chain requires a credit card.

The key rule I follow is: if a tool asks for payment before I have proven the workflow earns more than the cost, I replace it with a free alternative or build the logic inside Apps Script.

## The honest limitation

Free tiers come with hard ceilings. If my Apps Script hits the daily trigger limit or my GitHub Actions minutes run out, the automation stops silently. There is no support ticket to file, and no one restarts it for me. I have to check the logs, fix the breakage, and redeploy manually. Zero-cost automation is reliable until it is not, and then the maintenance is entirely on me.

## How to start this weekend

1. Open a new Google Sheet and label columns: Item, URL, Threshold Price, Current Price, Status.
2. Open Extensions > Apps Script and write a function that uses `UrlFetchApp` to read one URL and write the result back to the sheet.
3. Set a time-driven trigger in Apps Script to run that function every six hours.
4. Create a Telegram bot with BotFather, copy the API token, and add `Url
