# Automation side hustles

# Automating Your Side Hustle: A Practical Guide

When I looked for ways to earn extra income without trading time for money, I discovered that automation could be the key. Below is the exact process I followed, the tools I use, the numbers I track, and the single limitation I accept as part of the trade‑off.

## 1. Pick a Repetitive Task

I chose to automate the collection of product data from an online marketplace and the subsequent posting to a niche newsletter. The manual steps before automation were:

- Visiting the marketplace website twice a day  
- Copying product titles, prices, and URLs  
- Pasting the information into a Google Sheet  
- Crafting a short email for each new item  

These steps took roughly 2 hours each week and were entirely repeatable.

## 2. Choose the Automation Stack

I built the workflow using three tools:

- **Zapier** – to connect the marketplace API to Google Sheets and to trigger email actions  
- **Google Sheets** – as the central data store, accessible from any device  
- **Mailchimp** – for the automated email delivery  

Each tool offers a free tier that covers the volume I needed, so the initial cost was essentially zero.

## 3. Set Up the Workflow

1. **Create a Zap in Zapier**  
   - Trigger: “New Item” from the marketplace API (polling interval set to 15 minutes)  
   - Action 1: “Create Spreadsheet Row” in Google Sheets, mapping fields for title, price, URL, and timestamp  

2. **Add a Filter**  
   - Only continue if the price is above $20, to keep the newsletter focused on higher‑value items  

3. **Action 2: “Send Email”**  
   - Use Mailchimp’s “Add to Campaign” action, inserting the product link and a short description pulled from the sheet  

4. **Testing**  
   - Ran the Zap with 5 test items, verified that the sheet populated correctly and that the email arrived in the inbox  

The entire setup took about 3 hours of hands‑on work. After that, the Zap runs autonomously, requiring no further manual input.

## 4. Measure the Results

Since the workflow went live, the numbers have been consistent:

- **Time saved:** ~1.5 hours per week (down from 2 hours)  
- **Volume processed:** 200 + product entries per week  
- **Revenue impact:** The newsletter click‑through rate increased by roughly 12 % because the list now contains fresher, more relevant items  
- **Cost:** No recurring subscription fees beyond the free tiers; the only expense was a one‑time $30 purchase of a premium Zapier plan for higher task limits  

## 5. The Honest Limitation

The workflow depends on the marketplace’s API remaining stable and within the allowed request quota. If the API changes its authentication method or reduces the request limit, the Zap may break, causing a temporary loss of automation. To mitigate this, I schedule a weekly check of the Zap’s task history and set up a Slack notification for any failure, which adds a small amount of ongoing maintenance.

## 6. Replicable Steps for Others

1. Identify a task that consumes at least 1 hour per week and has clear input and output.  
2. List available automation tools that integrate with the data source (API, web scraping, CSV, etc.).  
3. Build a minimal prototype with a free tier, test with a handful of items, and confirm end‑to‑end flow.  
4. Document the exact field mappings and any filters you apply.
