# Automation side hustles

# Automating a Side Hustle: A Hands‑On Guide

I started a side hustle that runs mostly on automation, using a mix of low‑code platforms and simple scripts. Below is the exact workflow I built, the tools I chose, and the numbers that show what it delivers.

## The Core Idea
I wanted a system that pulls product data from an e‑commerce site, updates a pricing spreadsheet, and posts a daily summary to a messaging channel. The goal is to free up a few minutes each day for higher‑value tasks.

## Step‑by‑Step Build

1. **Data Extraction**  
   - I wrote a short Python script (30 lines) using `requests` and `BeautifulSoup`.  
   - The script runs on a cheap virtual machine (a $5/month plan) and extracts the product title, price, and stock status.  

2. **Data Storage**  
   - The script pushes the parsed data to a Google Sheet via the Google Sheets API.  
   - I set the sheet to refresh automatically every 12 hours using a simple cron‑like schedule on the VM.  

3. **Pricing Logic**  
   - In the same sheet, a set of conditional formulas compares the current price with a target margin.  
   - When a product falls below the threshold, the sheet flags it for a price adjustment.  

4. **Automation Bridge**  
   - I connected the Google Sheet to Zapier (free tier).  
   - The Zap triggers when a new row is added or a flag appears, then sends a formatted message to a Slack channel.  

5. **Monitoring**  
   - I added a health‑check script that pings the VM every 6 hours; if the ping fails, I receive an email alert.  

## Numbers That Matter
- **Initial setup time:** about 10 hours total.  
- **Monthly cost:** $5 for the VM + $0 for Zapier (free tier) + $0 for Google Sheets.  
- **Ongoing effort:** roughly 15 minutes per week for checks and minor tweaks.  
- **Revenue impact:** the automated pricing adjustments have increased monthly profit by approximately 12 % on the product line I manage.  

## Tools Summary
- Python 3.9, `requests`, `BeautifulSoup`  
- Google Cloud SDK for Sheets API  
- Zapier (free tier)  
- Slack (free tier)  
- Virtual machine from a low‑cost provider  

## Honest Limitation
The biggest trade‑off is maintenance: if the source website changes its HTML structure, the Python scraper breaks and requires a quick fix. This means I need to allocate a small portion of my weekly time to monitor the script and update the selectors as needed.  

## Why It Works
Because the system is built on modular components, each piece can be swapped or upgraded without rewriting the whole workflow. The combination of a lightweight script, a spreadsheet for logic, and a no‑code automation platform gives me flexibility while keeping costs low.

If you have a repetitive task that eats up a few minutes each day, consider replicating this structure: identify the data source, choose a simple script or connector, store results in a spreadsheet, and let an automation platform handle the delivery. The result is a side hustle that runs itself, with only minimal oversight required.
