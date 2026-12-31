# Automation side hustles

# Automation Side Hustles: A Practical Guide

When I first built a simple Python script to pull product listings from an e‑commerce API and store them in a Google Sheet, I turned a repetitive task into a modest side income. The process is repeatable, requires only a few tools, and can be scaled without a full‑time commitment.

## 1. Spot a repeatable need
I looked for a task that took at least an hour each week for someone else: gathering price data for niche products. Small retailers often need fresh listings to stay competitive, and they are willing to pay for a reliable feed.

## 2. Choose the right tool
- **Make (formerly Integromat)** for visual workflows that connect APIs, webhooks, and Google Sheets without writing code.  
- **Python 3.9** with **requests** and **BeautifulSoup** for custom scrapers when the API lacks endpoints.  
- **Google Sheets** as a lightweight database; it integrates directly with both Make and Python via the Google Sheets API.

## 3. Build the pipeline (step‑by‑step)
1. **Create a Make scenario**:  
   - Add the “HTTP” module, set the GET request to the product API endpoint, and map the JSON response to fields like title, price, and URL.  
   - Use the “Google Sheets” module to append a new row for each product.  
   - Set the scenario to run every 6 hours; the free tier allows up to 1,000 operations per month, enough for a modest volume.
2. **Write a Python scraper** (if the API is unavailable):  
   - Use `requests.get()` to fetch the page, `BeautifulSoup` to parse the HTML, and extract the same fields.  
   - Run the script on a cheap VPS (e.g., $5/month) with a cron job that executes `python scraper.py` daily.  
   - Store results in a sheet using the `gspread` library; the script authenticates with a service account and writes up to 500 rows per run.
3. **Set up payment collection**:  
   - Add a “Form” field in the sheet for clients to input their PayPal email.  
   - Use a simple Apps Script that triggers on form submission, creates a PayPal invoice, and logs the transaction ID in a separate tab.

## 4. Real numbers from my experience
- **Volume**: 300 product rows processed each day, which translates to roughly 9,000 rows per month.  
- **Earnings**: $250 per month after deducting the $5 VPS cost and a 2.9 % PayPal fee.  
- **Time investment**: 3 hours to configure the Make scenario, 2 hours to write the initial Python script, and 1 hour each month for monitoring and updates.

## 5. Honest limitation
The biggest trade‑off is maintenance: if the source website changes its HTML structure or the API returns a different JSON schema, the scraper or Make scenario breaks and must be patched. This upfront effort can outweigh the low recurring cost, especially when the client expects near‑real‑time updates.

## 6. Scaling tips
- **Parallelize**: run multiple scenarios or scripts for different product categories, each with its own sheet tab.  
- **Automate alerts**: use Slack webhooks to notify you of failures, so downtime is caught within minutes.  
- **Package as a service**: offer a subscription model where clients pay a flat fee for a set number of rows, turning the side hustle into a predictable revenue stream.

## 7. Final thought
Automation side hustles
