# Zero-cost automation

# Zero-Cost Automation: My $0 Stack for Repetitive Work

I used to pay $29 a month for a workflow tool that sent me price alerts and copied rows between spreadsheets. I canceled it after building the same system on hardware I already owned, using only free tiers and open-source tools. Here is how I did it, step by step.

## The stack I actually run

I run everything on a repurposed laptop with Ubuntu and Docker installed. The core pieces are:

- **n8n** (self-hosted via Docker) for visual workflow building
- **GitHub Actions** for scheduled triggers on the free tier
- **Google Apps Script** for reading and writing to Google Sheets
- **Telegram Bot API** for instant notifications

None of these required a credit card. The only recurring cost is electricity, which I was already paying for the laptop.

## Workflow one: price monitoring

I track three product pages and get alerted when any price drops below $45.

1. A GitHub Action runs on a schedule and fetches the HTML of each page.
2. A small Python script inside the action parses the price element and compares it to my threshold.
3. If the price is lower, the action sends an HTTP request to my self-hosted n8n instance.
4. n8n formats the message and forwards it to my Telegram bot.
5. The same action appends a row to a Google Sheet via Apps Script so I have a history.

The free GitHub Actions tier provides 2,000 minutes per month. This workflow uses roughly 12 minutes per month across all three checks.

## Workflow two: form intake to task list

When someone fills out a Google Form, I want the entry in n8n without paying for a middleware connector.

1. The Google Form writes responses to a linked Google Sheet.
2. Google Apps Script watches the sheet for new rows.
3. On a new row, Apps Script sends a JSON payload to a webhook in n8n.
4. n8n creates a task in my self-hosted task board and sends me a Telegram summary.

Setup took one afternoon. The Apps Script editor is free, and the webhook endpoint costs nothing because it lives on my existing n8n instance.

## Specific numbers from my setup

- Docker container for n8n: ~300 MB RAM idle
- Time to create a Telegram bot and get an API token: under five minutes
- Number of workflows currently running: 4
- Monthly cost: $0

## The honest limitation

Running n8n on my own hardware means I am the operations team. If the laptop loses power, the Docker container stops, and webhooks fail until I restart it. There is no support ticket to open and no uptime guarantee. I trade money for time and for the responsibility of keeping the machine awake.

If you want automation without a monthly bill, start with one repetitive task, pick one free tool, and build the connection yourself. The logic is the same whether you pay for it or not; only the infrastructure changes.
