# Automation side hustles

# Automation Side Hustles

I built my first automation side hustle by turning a repetitive data‑entry task into a self‑running pipeline. The core of the hustle is a Python script that pulls product information from a public API, formats it, and posts it to an Etsy shop via the Etsy API. The script runs on a $5‑per‑month DigitalOcean droplet, and a cron job triggers it every hour. After about 6 hours of initial setup, the system started generating sales automatically, and I now see roughly $400 in monthly profit with less than 30 minutes of weekly monitoring.

## Step‑by‑step workflow

1. **Choose a niche with repeatable data** – I selected handmade home décor items that have a steady demand on Etsy. The niche is broad enough to avoid saturation but specific enough to keep the data set manageable.

2. **Set up a cheap cloud host** – I created a DigitalOcean droplet (1 GB RAM, 1 CPU) for $5/month. This provides a reliable environment for the script to run continuously.

3. **Write the data‑scraping script** – Using Python 3.11, I employed the `requests` library to call the API, `BeautifulSoup` to parse HTML when needed, and `pandas` to clean and transform the data. The script writes the processed items to a CSV file stored on the droplet.

4. **Automate posting** – The script authenticates to the Etsy API using an access token stored in environment variables. It loops through the CSV, creates a new listing for each item, and sets the price based on a simple markup formula (cost × 2.5). The API call is wrapped in a try/except block to handle rate limits.

5. **Schedule the job** – A cron entry (`0 * * * * /usr/bin/python3 /home/automation/hustle/run.py`) ensures the script runs at the top of every hour without manual intervention.

6. **Track performance** – I linked the droplet to a free Google Sheet via the `gspread` library. Each run appends a row with the number of listings created, any errors, and the total revenue earned that hour. This sheet doubles as a dashboard I can view from any device.

7. **Handle payments** – Etsy deposits earnings into my linked bank account after a 14‑day hold. I set up a simple Python notification that sends a Slack message via a webhook whenever a new order is fulfilled, so I stay informed without logging into Etsy constantly.

## Tools and numbers at a glance

- **Programming language:** Python 3.11  
- **API client libraries:** `requests`, `BeautifulSoup`, `pandas`, `gspread`  
- **Hosting:** DigitalOcean droplet, $5/month  
- **Scheduling:** cron, runs hourly  
- **Data storage:** CSV on droplet, Google Sheet for logging (free tier)  
- **Communication:** Slack webhook for order alerts (free tier)  

## Honest limitation

The biggest trade‑off is the upfront time investment. Building the script, securing the API credentials, and configuring the server took roughly 8–10 hours before the first sale appeared. While the ongoing maintenance is minimal, any change in the API’s authentication method or rate limits can break the pipeline, requiring immediate attention and occasional re‑coding. This means the side hustle is not fully “set‑and‑forget”; it still demands periodic checks to keep the automation running smoothly.
