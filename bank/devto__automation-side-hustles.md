# Automation side hustles

# Automating Your Side Hustle Income

I have built a few side hustles that run largely without my constant presence, using simple scripts and low‑cost services. Below is the workflow I follow, with concrete tools, numbers, and a realistic limitation.

## 1. Pick a niche with recurring demand  
I focused on price monitoring for niche e‑commerce products. Sellers need up‑to‑date pricing data to stay competitive, and the information updates daily.

## 2. Write a lightweight scraper  
- **Language:** Python 3  
- **Libraries:** `requests`, `beautifulsoup4`, `gspread`  
- **Steps:**  
  1. Request the product page with a user‑agent header.  
  2. Parse the HTML to extract the price element.  
  3. Append the price and timestamp to a Google Sheet using the gspread API.

## 3. Schedule the job  
I run the script on a $5‑per‑month DigitalOcean droplet. The cron job fires at 02:00 UTC, processes roughly 2,000 products per run, and finishes in under three minutes.

## 4. Store and visualize data  
- **Google Sheet** holds the raw price feed.  
- I connect the sheet to a simple Notion dashboard that displays price trends and alerts.

## 5. Automate notifications  
- **Slack webhook** posts a message when a price moves more than 5 % from the previous day.  
- The webhook is triggered by a tiny Python function that reads the latest row from the sheet.

## 6. Monetize the service  
I offer a subscription to a private Slack channel where members receive:  
- Daily price snapshots for their selected products.  
- Access to a tiny API endpoint that returns the current price for any SKU they specify.  

**Pricing:** $10 per month per subscriber. With three active subscribers, monthly revenue is about $30, while total monthly cost (hosting + API usage) stays under $15, yielding a modest profit.

## 7. One honest limitation  
The biggest trade‑off is maintenance: whenever a product site changes its HTML structure, the selector in my scraper breaks, causing the script to miss data. I spend roughly an hour each week reviewing logs and updating the parsing logic to keep the flow running. This manual upkeep is the primary constraint on scalability.
