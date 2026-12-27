# Automation side hustles

# Automation Side Hustles

I discovered that a repetitive data‑entry task for a local boutique could be turned into a passive income stream by automating the extraction, transformation, and delivery of product listings.

## Identify the Opportunity
I scanned my daily workflow for tasks that consume at least an hour and involve structured data. The boutique’s CSV export of inventory updated twice a day, and manually copying the rows into my Shopify store took about 45 minutes each cycle. Recognizing this repetition, I noted a potential $250‑$400 monthly earnings if I could eliminate the manual step.

## Build the Pipeline
1. **Data source** – The boutique exported a CSV file to a shared Google Drive folder.  
2. **Trigger** – I created a Google Apps Script that runs every 6 hours, checks for a new file, and moves it to a processing folder.  
3. **Processing** – A Python script using pandas reads the CSV, normalizes column names, and pushes the data to a Shopify API endpoint via the `shopify` Python library.  
4. **Verification** – The script logs the number of rows processed (typically 312) and sends a Slack notification with a success/failure status.  
5. **Error handling** – If the CSV format changes, the script raises an exception that I receive via email; I then update the mapping dictionary.

## Tools & Numbers
- **Google Apps Script**: free, runs on Google’s infrastructure.  
- **Python 3.11** with `pandas`, `requests`, and `shopify` packages.  
- **Slack webhook**: delivers a concise status message each run.  
- **Cost**: Only the $5‑$10 monthly Google Cloud Functions subscription (if I opt for a hosted solution) and a $0 Slack plan.  
- **Revenue**: After the automation stabilizes, I invoice the boutique $75 per month for the service, resulting in a net profit of roughly $650 after tooling expenses.  
- **Throughput**: The pipeline processes 312 rows per run, handling the entire inventory update in under 5 minutes.

## Limitations
The main trade‑off is maintenance overhead; any change to the boutique’s CSV schema or Shopify API authentication requires manual adjustment, which can interrupt the automation for several hours until I intervene. This means the side hustle demands periodic monitoring, reducing the “set‑and‑forget” appeal.
