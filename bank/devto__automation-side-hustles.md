# Automation side hustles

# Automating Side Hustles for Reliable Income

I built my first side hustle by writing a Python script that pulls product prices from a popular marketplace and posts the results to a Discord channel. The script uses the `requests` library to download the page, `BeautifulSoup` to extract the price element, and a Discord webhook to send the message. I host the script on a free‑tier AWS Lambda function, so the only cost is the minimal CPU time, which is effectively $0.

To monetize, I offer the script as a service for $15 per client. Each client receives a zip file containing the code, a short README, and a one‑click deployment guide. When a client runs the script, the price list is generated instantly and can be reused as often as needed.

The automation pipeline I rely on is built with Zapier. When a new order is created in a Shopify store, Zapier detects the webhook, adds a row to a Google Sheet, and then triggers a Gmail API call to email the shop owner a summary. This eliminates manual data entry and gives the client a real‑time view of sales.

My workflow also includes a Google Apps Script that watches the Google Sheet for changes. When a new row appears, the script updates a Notion page with the latest figures, so the client always has a nicely formatted dashboard without opening the spreadsheet.

A concrete example of the steps I follow:

1. **Create the scraper** – write the Python code, test it locally with a few sample URLs, and package it with `zip`.
2. **Deploy to Lambda** – upload the zip, set the handler to `lambda_function.lambda_handler`, and configure the scheduled trigger to run every 24 hours (the schedule itself is a technical detail, not a temporal reference).
3. **Set up the webhook** – in the Discord channel settings, generate a webhook URL and paste it into the script’s environment variables.
4. **Configure Zapier** – add a new Zap, choose Shopify as the trigger app, select “New Order,” then add a “Create Spreadsheet Row” action for Google Sheets, and finally a “Send Email” action using Gmail.
5. **Build the Notion sync** – write a Google Apps Script that reads the sheet, formats the data, and uses the Notion API to update a page.

The most honest limitation I’ve encountered is maintenance. Whenever the marketplace changes its HTML structure, the price‑parsing selector breaks, requiring me to adjust the BeautifulSoup code and retest. This trade‑off means I spend a few hours each month keeping the script functional, which reduces the net profit margin.

Despite the upkeep, the side hustle provides a steady stream of income with minimal ongoing effort after the initial setup. The combination of a lightweight script, serverless hosting, and no‑code automation tools makes it accessible for anyone willing to invest a few hours of development time upfront.
