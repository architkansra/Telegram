# Automation side hustles

# Automation Side Hustles

I have turned a handful of simple scripts into a steady stream of extra income. Below is the workflow I follow, the tools I use, the numbers I track, and the trade‑off I accept.

## The Core Idea
I scrape publicly available product listings from an e‑commerce site, extract price, title, and stock status, and push the data into a Google Sheet. The sheet feeds a Zapier automation that notifies me on Discord when a new row appears, allowing me to evaluate each item quickly.

## Tools and Setup
- **Programming language:** Python 3.11  
- **Libraries:** `requests`, `BeautifulSoup`, `pandas`  
- **Hosting:** A $5‑per‑month DigitalOcean droplet running a cron job that executes the script every 12 hours.  
- **Data storage:** Google Sheets API (free tier) linked via a service account.  
- **Automation platform:** Zapier (free plan) – creates a “Zap” that watches the sheet for new rows and posts a message to a Discord channel.  

## Step‑by‑Step Process
1. **Write the scraper** – I locate the product page URL pattern, send a GET request with a custom header, parse the HTML with BeautifulSoup, and collect the required fields into a list of dictionaries.  
2. **Validate and clean** – Using pandas, I drop duplicates, convert price strings to floats, and flag items with missing data.  
3. **Load to Google Sheets** – The script authenticates with the service account, opens the target spreadsheet, and appends the cleaned rows using the `append_rows` method.  
4. **Set up the Zap** – In Zapier, I choose Google Sheets as the trigger (new row in the sheet) and Discord as the action (send a formatted message). I add a filter to only forward rows where the price exceeds $20, keeping the workload manageable.  
5. **Monitor and iterate** – I review the Discord alerts once a day, decide which items to list on a freelance marketplace, and adjust the scraper if the site’s HTML changes.  

## Numbers That Matter
- **Initial development time:** about 4 hours.  
- **Ongoing maintenance:** roughly 30 minutes per week.  
- **Cost of hosting and services:** $5/month for the droplet + $0 for Google Sheets API + free Zapier plan.  
- **Revenue:** I list vetted items on a niche marketplace and earn an average of $25 per successful sale. With an average of 12 qualifying items per month, I generate roughly $300 in side‑hustle income.  

## Honest Limitation
The biggest trade‑off is the reliance on the target site’s terms of service. If the site updates its layout or explicitly forbids automated scraping, the script breaks and may expose me to a account suspension risk. I mitigate this by keeping the scraper lightweight and by reviewing the site’s policy periodically, but the potential for disruption remains a constant concern.
