# Zero-cost automation

# Zero-Cost Automation

## The Core Idea  

I design workflows that run without any recurring subscription fees. By chaining free services and open‑source scripts, I keep the entire pipeline operational while spending only the electricity required to keep the devices on.

## Tools I Leverage  

- **Zapier Free** – 100 tasks per month, each task can call a webhook or run a simple code step.  
- **IFTTT Free** – 3 active applets, each linking a trigger (e.g., new email) to an action (e.g., create a Google Sheet row).  
- **GitHub Actions** – 2,000 free minutes per month for public repositories; private repos receive 500 minutes.  
- **Google Sheets** – unlimited cells, free API access via Apps Script.  
- **Python on a Raspberry Pi** – runs a nightly script that processes CSV files and posts results to a webhook; the Pi consumes less than 5 W of power.

## Step-by-Step Implementation  

1. **Identify the trigger** – I start with a free email inbox (Gmail) that receives a specific label.  
2. **Create a webhook** – Using Zapier, I set the label as the trigger and configure a webhook URL that points to a GitHub Action.  
3. **Write the processing script** – In the GitHub Action, a Python script pulls the email content, extracts key fields, and writes a new row into a Google Sheet via the Sheets API.  
4. **Add a secondary action** – IFTTT monitors the Google Sheet for a “status” column; when it detects “ready”, it sends a Slack notification to my phone.  
5. **Schedule nightly cleanup** – The Raspberry Pi runs a cron job at 02:00 that archives processed files to an S3‑compatible bucket (free tier) and deletes local copies.  

Each step uses only the free tier of the respective service, so the monthly cost remains zero.

## Real-World Example  

I applied this architecture to a small freelance data‑entry project. The Gmail label flags incoming PDF invoices; Zapier forwards the PDF URL to a GitHub Action that runs a OCR script (tesseract) to extract totals. The script writes the extracted amount and invoice number into a Google Sheet. IFTTT watches the sheet; when a row reaches a total of $1,000, it posts a summary to a Discord channel. The entire loop runs on free resources and requires no manual intervention after the initial setup.

## Limitations and Trade-Offs  

The primary trade‑off is reliability versus cost. Free tiers impose usage caps (e.g., 100 Zapier tasks per month) and may experience occasional downtime or delayed execution. If the volume of tasks spikes, the system can pause until the quota resets, which could affect time‑sensitive processes. I mitigate this by monitoring task counts through Zapier’s built‑in usage dashboard and by falling back to a self‑hosted script on the Raspberry Pi for high‑volume periods. This approach keeps costs at zero but requires occasional manual adjustments to stay within limits.
