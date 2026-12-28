# Automation merch quote

# Automate Your Merch Quotes to Scale Without Breaking a Sweat

I automated my merchandise quoting process using Zapier and Google Sheets after spending too many evenings calculating profit margins by hand. Here's exactly what I built and how it works.

## The Setup That Actually Works

I connected my Printful store to a Google Sheet that calculates quotes automatically. When I add a product to the sheet, Zapier triggers three actions: it pulls current Printful pricing via their API, calculates my desired 40% profit margin, and sends the final quote back to a separate "Ready Quotes" tab.

**Tools used:**
- Google Sheets (free tier)
- Zapier (free plan handles 100 tasks/month)
- Printful API integration
- Simple formulas: `=(B2*0.6)/0.6` for base cost, `=B2*1.4` for retail

## Step-by-Step Build Process

1. Create a new Google Sheet with columns: Product Name, SKU, Printful Base Cost, Your Retail Price
2. Set up a Zapier account and create a new Zap
3. Add "New Spreadsheet Row" as your trigger app
4. Connect to your Google Sheet, select the tab where you'll input products
5. Add "Webhooks by Zapier" as an action step
6. Configure the webhook to call Printful's product API using the SKU from your row
7. Add a second "Google Sheets" action to update the same row with returned pricing data
8. Test with three products before going live

## The One Trade-Off I Accept

My automated system doesn't account for seasonal shipping fluctuations or promotional discounts automatically. I still need to manually adjust quotes during major sales events, which takes maybe 10 minutes once a quarter. This limitation keeps the automation simple and reliable, whereas trying to build a fully dynamic pricing engine would require constant maintenance that isn't worth it for my volume.

## Results After Six Months

This setup processes 90% of my merchandise quotes without manual intervention. I've reduced quote turnaround from 2-3 hours per week to under 15 minutes, and I haven't made a calculation error in months. When clients ask for rush orders, I can generate accurate quotes instantly instead of scrambling through spreadsheets.

The real win is confidence - I know every quote is calculated consistently, and I can scale to handle 50+ products without adding work time.
