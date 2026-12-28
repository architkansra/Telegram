# Automation side hustles

# Automation Side Hustles

I started my first automation side hustle by building a data extraction pipeline that monitors product prices for a niche e‑commerce store. The whole system runs on a cheap virtual server and generates a steady supplemental income without requiring daily manual effort.

## Choosing the Niche  
I focused on price monitoring because the market is large, the data is publicly available, and price changes happen frequently enough to create demand for up‑to‑date information. The niche also allows for easy integration with affiliate programs, which become the revenue source.

## Gathering Data  
1. I used Python with the `requests` library and `BeautifulSoup` to scrape the product pages.  
2. The script extracts the current price, stock status, and product title.  
3. It stores the results in a Google Sheet via the Google Sheets API, using a service account with read/write permissions.

## Scheduling the Work  
I set up a cron job on a $5 per month DigitalOcean droplet to run the script every six hours. The job logs success or failure to a local file, which I review weekly.

## Automating the Delivery  
1. I connected the Google Sheet to a Zapier workflow.  
2. When a new row appears, Zapier sends a formatted message to a Slack channel I monitor.  
3. The Slack message includes a link to the product page and an affiliate tag that I have pre‑configured with Amazon Associates.

## Monetization  
The Slack alerts trigger a weekly newsletter that I send through Mailchimp. The newsletter contains the latest price changes and a short recommendation. Affiliate clicks from the newsletter have averaged $0.30 per click, resulting in roughly $150 of monthly revenue.

## Tools and Costs  
- Python 3.11, requests, BeautifulSoup – free, open source.  
- Google Cloud service account – free tier.  
- DigitalOcean droplet – $5/month.  
- Zapier free plan (up to 100 tasks per month) – sufficient for my volume.  
- Mailchimp free plan – up to 2,000 contacts.

## One Honest Limitation  
The biggest trade‑off is maintenance: whenever the target website changes its HTML structure, the scraper breaks and requires a quick fix. This means I spend a few hours each month updating selectors, which reduces the “set‑and‑forget” appeal.

## Why It Works  
The automation handles data collection, storage, and notification without manual input. The low ongoing cost and modest earnings make it a realistic side hustle that can be scaled by adding more products or expanding to other niches such as stock price tracking or service‑provider rate monitoring.

If you have a modest budget for a server and some programming time, this approach can be replicated with different data sources and notification channels, providing a reliable stream of passive income.
