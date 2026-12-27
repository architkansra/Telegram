# Automation side hustles

(the affiliate link) earns a commission each time a purchase is made. Over several months, the process generated a steady $250‑$300 per month with an initial investment of about 15 hours of setup work.

## Step 1: Choose a product category with frequent price changes
I focused on home‑office accessories because retailers update prices weekly. The category has enough volume to produce meaningful alerts without being oversaturated.

## Step 2: Write a scraper in Python
I used Python 3.11 with the `requests` library to download the product page, then `BeautifulSoup 4.12` to parse the price element. The script extracts the current price, converts it to a float, and appends the value together with a timestamp to a local CSV file. Running the script on a cheap VPS (DigitalOcean droplet, $5 per month) ensures it executes daily at 02:00 UTC.

## Step 3: Store and analyze data
The CSV file is synced to Google Sheets via the `gspread` library. In the sheet I use a simple `pandas` script to calculate a 7‑day moving average. When the current price drops more than 10 % below the average, the script flags the row.

## Step 4: Automate the alert
A Make.com scenario watches the Google Sheet for rows marked “alert”. When a new row appears, Make sends a formatted message to a Slack channel I created for the side hustle. The message includes the product name, current price, and a short description of the discount. I also added a Zapier webhook that posts the same message to a private Discord server, giving me an additional notification channel.

## Step 5: Monetize the traffic
The Slack alert contains an affiliate link from Amazon Associates. Each time a subscriber clicks the link and completes a purchase, I receive a 4‑5 % commission. Because the alert reaches an audience of roughly 150 active members, the conversion rate averages about 2 %, resulting in the $250‑$300 monthly earnings mentioned earlier.

## Tools and numbers at a glance
- **Programming language:** Python 3.11  
- **Web‑scraping libraries:** `requests`, `BeautifulSoup 4.12`  
- **Data storage:** CSV → Google Sheets (gspread)  
- **Analysis:** pandas (moving average calculation)  
- **Automation platforms:** Make.com (free tier) and Zapier (free tier)  
- **Hosting:** DigitalOcean droplet ($5/month)  
- **Time investment:** 15 hours initial setup, 2‑3 hours per month for maintenance  
- **Revenue:** $250‑$300 per month (average 2 % conversion on affiliate clicks)  

## One honest limitation
The biggest trade‑off is the reliance on the target website’s HTML structure. If the retailer changes the class name that holds the price, the scraper stops working and requires a quick fix. This means occasional downtime, typically lasting a few hours until I update the selector and redeploy the script.

## Why it works as a side hustle
The workflow runs automatically, so after the initial configuration the only ongoing effort is monitoring the Slack channel for any missed alerts and updating the script when the site layout changes. Because the process is repeatable across multiple product categories, I can clone the setup to add new items without reinventing the wheel.

In short, a modest amount of coding, a few free automation services, and a simple affiliate link can create a side income stream that continues to generate money long after the initial work is done. The key is to pick a niche
