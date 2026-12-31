# Automation side hustles

# Automation Side Hustles: A Practical Guide

I built my first automated side hustle by scraping product prices from three e‑commerce sites using Python and BeautifulSoup. The script saves the data to a CSV file and runs on a free‑tier AWS Lambda function triggered every 6 hours via CloudWatch Events. I then connect the CSV to a Google Sheet and a Twitter bot with n8n, a self‑hosted workflow tool that costs $20. The bot posts a short summary with an affiliate link, and each click that results in a purchase earns me $500 in commissions.

**Step‑by‑step workflow**

- Write a Python script that extracts price and title data from the target sites and writes it to a CSV file.  
- Deploy the script to AWS Lambda (free tier) and set a CloudWatch Events rule to run it every 6 hours.  
- Install n8n on a low‑cost VPS (the VPS costs $5).  
- Create a workflow in n8n: read the CSV, format a tweet, and post it to a dedicated Twitter account using the Twitter API.  
- Add a Google Sheet node that logs each tweet’s ID and the number of clicks recorded by the affiliate program.  
- Monitor the Google Sheet; when the click count reaches a threshold, the workflow sends a notification to Slack.

**Tools and numbers I rely on**

- Python 3.11 with BeautifulSoup and requests libraries  
- AWS Lambda (free tier) + CloudWatch Events  
- n8n self‑hosted (costs $20)  
- Google Sheets for logging  
- Twitter API v2 for posting  
- Affiliate program that pays $500 per qualifying sale  

**One honest limitation**

The biggest trade‑off is the initial setup time. Building the script, configuring Lambda, and wiring the n8n workflow can take several hours, which delays the first payout. Once running, the system requires minimal ongoing effort, but the upfront investment in learning the tools is a realistic hurdle.

**Why it works**

Automation removes repetitive manual tasks, allowing the side hustle to operate continuously without my direct involvement. The combination of low‑cost cloud services and a self‑hosted workflow keeps expenses modest while delivering a steady stream of commissions.
