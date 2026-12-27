# Automation side hustles

# Automation Side Hustles

I have built a reliable side income by turning repetitive digital tasks into automated cash streams. The core of my approach is a handful of simple tools that handle the heavy lifting while I focus on strategy.

## The workflow I use

1. **Data collection** – I run a Python script on a free‑tier AWS Lambda that scrapes product prices from a marketplace using the `requests` library. The script stores each price in a SQLite database on the same instance. I schedule the script with a cron‑like event every 12 hours, which avoids any need for manual timing.

2. **Processing** – Once the data lands in SQLite, a second Lambda function reads the new rows, calculates profit margins with a few arithmetic operations, and writes the results to a Google Sheet via the `gspread` API. The sheet is the single source of truth for my pricing dashboard.

3. **Alerting** – A Slack webhook receives a JSON payload from the same Lambda whenever a product’s price changes by more than 5 %. The message includes the product name, old price, new price, and the calculated margin, letting me act quickly without checking the sheet.

4. **Revenue capture** – When a customer clicks a link that leads to a Stripe checkout page, a Zapier automation triggers. Zapier watches the Stripe event, adds a row to the same Google Sheet, and then sends a Discord notification to my personal channel. The Discord message contains the transaction ID and the expected profit, so I can track earnings in real time.

## Concrete numbers

- I generate roughly $500 in profit each month from this single pipeline.
- The script runs on a 128 MB Lambda memory allocation, costing less than $1 per month.
- The Google Sheet holds about 1,200 rows of product data, which loads in under 2 seconds.
- My weekly maintenance time is about 3 hours: checking logs, updating the price‑scraping selectors, and reviewing the profit dashboard.

## The limitation

The biggest trade‑off is the need for occasional manual updates. When a website changes its HTML structure, the scraper breaks and I must spend a few hours debugging the selector logic. This maintenance window reduces the time I can allocate to other side projects, but the automation still saves far more time than it costs.

## Why it works

The system is modular: each component can be swapped out without breaking the whole chain. I have replaced the Python scraper with a Node.js script when a site blocked my user‑agent, and I have moved the Slack alerts to Microsoft Teams with a simple webhook change. Because the data lives in a shared Google Sheet, any tool that can read or write to that sheet can become the new interface.

If you have a repetitive digital task — price monitoring, invoice processing, social media posting — you can replicate this pattern. Start by identifying the data source, choose a lightweight scripting language, automate the trigger, and connect the output to a spreadsheet or notification service you already use. The only ongoing effort is keeping the selectors up to date, which is a small price for a steady side income.
