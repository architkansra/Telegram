# Automation side hustles

# Automation Side Hustles

I build automated side hustles that run in the background while I focus on other work. Here’s how I do it, step by step, with the tools I use and the numbers that matter.

## 1. Choose a simple, repeatable task  
The best candidates are data collection, report generation, or basic web scraping. I look for a task that:

* Takes less than 15 minutes for a human to complete once.  
* Can be broken into discrete steps that a script can handle.  

For example, I scrape product prices from an e‑commerce site and store them in a Google Sheet. The manual version takes about 10 minutes per product, but the script runs in under a minute.

## 2. Set up the data source  
I create a Google Sheet with columns for the product name, current price, and timestamp. I use the **Google Sheets API** to read and write data programmatically. The sheet is the single source of truth, so no extra database is needed.

## 3. Write a lightweight script  
I use **Python 3** with the **pandas** library for data handling and **requests** for HTTP calls. The script does the following:

1. Loads the list of product URLs from a separate CSV file.  
2. Sends a GET request to each URL, parses the HTML with **BeautifulSoup**, and extracts the price element.  
3. Writes the new price to the Google Sheet, appending a timestamp.  

The entire script runs in about 30 seconds on a modest laptop. I keep the code in a GitHub repository for version control.

## 4. Automate the execution  
I schedule the script with **cron** on a cheap VPS that costs $5 per month. The cron entry runs the script at 02:00 UTC every day. Because the VPS is always on, the automation is truly hands‑off.

## 5. Monetize the output  
I sell the cleaned price data to a small niche of sellers who need up‑to‑date market info. I list the service on a freelance platform and charge **$75 per client**. Each client typically orders a weekly update, which means I run the script once a week and deliver a CSV file. This yields roughly **$300 per month** after platform fees.

## 6. Tools and costs breakdown  

| Item                     | Cost (per month) |
|--------------------------|------------------|
| VPS (digital ocean)      | $5               |
| Google Cloud API usage   | $0 (free tier)   |
| GitHub private repo      | $0 (free)        |
| Freelance platform fee   | 10 % of earnings |

Total monthly overhead is under **$6**, leaving a healthy margin.

## 7. One honest limitation  
The biggest trade‑off is the initial setup time. Writing the script, configuring the API, and testing the workflow took me about **4 hours** of focused work. Once it’s running, maintenance is minimal, but any change in the website’s HTML structure requires a quick rewrite. That means the hustle is **low‑maintenance but not zero‑maintenance**.

## 8. Quick checklist for anyone starting  

1. Identify a repetitive task that a human can do in under 15 minutes.  
2. Create a simple data store (Google Sheet, CSV, or Airtable).  
3. Write a short script in a language you’re comfortable with (Python, JavaScript, etc.).  
4. Use a free automation service (cron, Zapier, Integromat) to run it on a schedule.  
5. Find a buyer or subscriber willing to pay for
