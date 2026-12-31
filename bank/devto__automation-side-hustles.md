# Automation side hustles

# Automating Side Hustles for Consistent Income

I have built several small automated income streams that run without my constant presence. Below is the exact workflow I use, the tools I rely on, the steps I follow, and the single limitation I accept as part of the trade‑off.

## The Core Automation Workflow

1. **Data Capture** – I use a Google Sheet as the central repository. A Python script, scheduled via Google Apps Script, pulls new data from a public API (e.g., a real‑estate listing feed) and appends rows to the sheet. The script runs once every 12 hours and processes 1500 rows per run, using the free tier of Google Cloud Functions.

2. **Transformation** – In the same script I add a simple Python function that calculates a commission rate (e.g., 5 % of the sale price) and formats the data for the next step. This step is pure logic; no external services are called.

3. **Distribution** – I connect the sheet to a Discord webhook using Make.com (formerly Integromat). The scenario watches for new rows, then sends a formatted message to a dedicated Discord channel. Each message includes a short description, a link, and an affiliate tag. Make.com handles up to 1000 operations per month on the free plan, which is more than enough for my volume (≈ 600 operations per month).

4. **Monetization** – The Discord channel is linked to a Stripe payment link that I share in the message. When a follower clicks the link and completes a purchase, the affiliate network records the sale and credits my account. In my experience, a 10 % conversion rate on 30 clicks yields about $250 in commissions each month.

## Tools and Numbers

| Component | Tool | Free Tier Limits | My Usage | Cost |
|-----------|------|------------------|----------|------|
| Data Pull | Python + Google Apps Script | 2 M executions / month | 24 runs / month | $0 |
| Transformation | Python (local) | N/A | 1500 rows per run | $0 |
| Distribution | Make.com | 1000 operations / month | 600 operations / month | $0 |
| Monetization | Affiliate network (e.g., ShareASale) | No explicit limit | 30 clicks / month | $0 |
| Hosting | Google Cloud Functions | 2 M invocations / month | 24 invocations / month | $0 |

The total out‑of‑pocket expense for the first three months was $12 for a premium Make.com plan (to unlock 10 000 operations), which gave me headroom for future scaling.

## Step‑by‑Step Guide

1. **Create the Google Sheet** – Open a new sheet, add columns: *Title, URL, Price, Affiliate ID*. Share the sheet with edit rights to the script account.

2. **Write the Python script** – Use the `gspread` library to read/write the sheet. Pull data via the API endpoint, loop through the response, and append rows. Schedule the script with a time‑driven trigger (e.g., “Every 12 hours”).

3. **Set up Make.com** – Add a new scenario. Choose “Google Sheets” as the trigger (new row added). Add a “Webhook” module to format the message and send it to the Discord channel. Test with a single row to verify formatting.

4. **Generate Affiliate Links** – Use the affiliate network’s link builder to create a unique URL for each product. Insert the URL into the Discord message template.

5. **Monitor and Optimize** – Check
