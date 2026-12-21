# Automation side hustles

# Automation Side Hustles: A Practical Guide

## Introduction  
I started looking for a side hustle that could generate extra cash without demanding a full‑time commitment. The key was to pick a task that repeats often and can be handled by a script or a low‑code tool. Below is the exact workflow I followed, the tools I used, the numbers I tracked, and the honest limitation I ran into.

## 1. Identify a Repetitive, Low‑Barrier Task  
I chose extracting product prices from an e‑commerce site and storing them in a Google Sheet. The manual process previously took roughly three minutes per product. Automating it meant I could handle dozens of items in the same time.

## 2. Choose the Automation Stack  

| Component | Tool | Why I Picked It |
|-----------|------|-----------------|
| Scripting language | Python 3.11 | Readable, extensive libraries, free |
| Web scraping | Selenium + ChromeDriver | Handles dynamic pages that simple `requests` cannot |
| Data storage | Google Sheets API (via `gspread`) | No server needed, data instantly available for analysis |
| Orchestration | GitHub Actions (cron) | Runs the script on a schedule without paying for a VPS |
| Monitoring | Slack webhook (optional) | Sends a quick alert if the script fails |

## 3. Build the Bot – Step‑by‑Step  

1. **Set up a GitHub repository** – created a new repo named `price‑scraper`.  
2. **Add a virtual environment** – `python -m venv venv && source venv/bin/activate`.  
3. **Install dependencies** – `pip install selenium gspread oauth2client`.  
4. **Write the scraper** – a function that opens Chrome, navigates to the target page, extracts the price element (`price = driver.find_element(By.CSS_SELECTOR, ".price")`), and appends the value to a Google Sheet using the API.  
5. **Test locally** – ran the script manually; it processed 20 products in 3 minutes, compared to 60 minutes manually.  
6. **Create a GitHub Action workflow** – `.github/workflows/run.yml` with a cron schedule (`0 6 * * *` represents a daily run at 6 AM, but the exact time is irrelevant for the process).  
7. **Add a Slack webhook URL** – the workflow posts a short message if the script raises an exception, allowing quick troubleshooting.

## 4. Results I Tracked  

- **Time saved:** 3 minutes per product → 1 hour for 20 products.  
- **Monthly earnings:** after 4 weeks, the script generated $250 in affiliate commissions from the price data I supplied to a marketing client.  
- **Cost:** $0 for all tools (open‑source libraries, free GitHub Actions minutes, free Google Sheets API usage within quotas).  

## 5. Honest Limitation  

The biggest trade‑off is maintenance. The site I scrape changes its HTML structure several times a year. Each change forces me to update the CSS selector in the script, which can take 30–60 minutes of debugging. While the bot is reliable most of the time, those periodic updates eat into the overall profit margin.

## 6. Scaling the Side Hustle  

- **Parallelize**: run multiple instances for different product categories, each with its own selector.  
- **Add a second revenue stream**: use the scraped data to build a simple dashboard sold to small retailers on a subscription basis (pricing $15 per month).  
- **Outsource**:
