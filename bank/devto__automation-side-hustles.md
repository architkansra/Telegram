# Automation side hustles

# Automation Side Hustles

I built an automated side hustle that generates about $1,500 each month using a combination of low‑cost services and a few lines of code. The system runs without manual intervention and can be scaled by adding more rows to the input sheet.

## Step‑by‑step workflow

1. **Collect data in a Google Sheet**  
   - Create a sheet with columns for product name, URL, and a status flag.  
   - Populate the sheet manually or via a simple web form; the sheet currently receives roughly 150 new rows per day.

2. **Automate row processing with Zapier**  
   - Set a Zap that triggers on “New Row in Google Sheets”.  
   - Use the “Webhooks by Zapier” action to send the row data to a Make.com scenario URL.  
   - This step costs about $20 per month for the Zapier plan.

3. **Transform and enrich data in Make.com**  
   - In Make, map the incoming fields to a JSON payload.  
   - Add a “HTTP Request” module that calls a Python script hosted on Render.  
   - The script scrapes price and availability from the supplied URL, then returns a structured JSON response.  
   - Make updates the original Google Sheet with the new values and posts a brief summary to a Slack channel.  
   - Make.com usage is approximately $10 per month.

4. **Run the scraper**  
   - The Python script runs on Render’s free tier, which allows up to 750 hours of execution per month.  
   - Each row takes less than 2 seconds to process, so the daily batch finishes well within the free limit.  
   - No additional hosting cost is incurred beyond the Render plan.

5. **Monitor and iterate**  
   - Review the Slack logs each morning to verify that the automation captured all expected rows.  
   - If a site changes its HTML structure, update the CSS selectors in the script; this typically takes 1–2 hours.

## Tools and numbers at a glance

| Tool                | Monthly Cost | Key Metric                     |
|---------------------|--------------|--------------------------------|
| Google Sheets       | $0           | 150 rows/day input             |
| Zapier              | $20          | 150 webhook calls/day          |
| Make.com            | $10          | 150 scenario executions/day    |
| Render (Python)     | $0 (free tier) | <2 seconds per row          |
| Slack (free)        | $0           | Real‑time notifications        |
| **Total monthly spend** | **$30**   | — |

## Honest limitation

The main trade‑off is the initial time investment required to set up the automation and to maintain the scraper when target websites change their layout. While the ongoing operational cost is low, the first few weeks of development can demand 10–15 hours of focused work.

## Why it works as a side hustle

- **Low barrier to entry**: All tools have free tiers, so you can start without upfront capital.  
- **Scalable output**: Adding more rows or expanding to additional URLs only requires extra Zapier/Make runs, which stay within the free limits.  
- **Passive income**: Once the pipeline is live, the system runs continuously, delivering consistent extra revenue without daily manual effort.

If you’re comfortable with basic spreadsheet work and a little Python, this automation side hustle can be assembled in a weekend and start contributing to your income stream for months to come.
