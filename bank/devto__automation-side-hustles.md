# Automation side hustles

# Automation Side Hustles

I discovered a niche where code does the heavy lifting and I capture recurring revenue without a traditional job. My first project started with a simple Python script that scraped product listings from an e‑commerce site and stored the data in a Google Sheet. I used the `requests` library for HTTP calls, `BeautifulSoup` for parsing, and the Google Sheets API via `gspread`. After a weekend of development, the script ran on a $5 per month DigitalOcean droplet, executing a loop every hour via a cron job managed through GitHub Actions.

To turn the scraped data into income, I set up a Zapier workflow that watches the sheet for new rows, formats a concise summary, and posts it to a private Discord channel where subscribers pay a one‑time $25 access fee. The Zapier trigger uses the "New Row in Google Sheet" event, the "Formatter" step creates a markdown message, and the "Discord" action posts the content. I manage subscriptions through Stripe, which handles the payment flow and delivers the access token to the channel.

The technical stack includes:

- **Language**: Python 3.11
- **Scraping**: `requests`, `BeautifulSoup`
- **Data storage**: Google Sheets API via `gspread`
- **Automation**: Zapier, GitHub Actions, cron on a $5 droplet
- **Payments**: Stripe Checkout
- **Community**: Private Discord server

Steps I followed:

1. **Define the data source** – Identify a publicly available list that updates regularly and can be accessed without violating terms of service.  
2. **Write the scraper** – Build a script that fetches the page, extracts the needed fields, and appends a new row to the sheet. Test it locally before deploying.  
3. **Set up the server** – Spin up a low‑cost virtual machine, install Python, and configure a scheduled job that runs the script hourly.  
4. **Create the automation** – In Zapier, connect the sheet trigger to a Discord message action. Add a filter to ensure only rows with a “new” flag are processed.  
5. **Monetize** – Offer a subscription that grants access to the Discord channel. Use Stripe to collect payments and automatically send the Discord role via a webhook.  
6. **Monitor and iterate** – Check the logs daily for failures, adjust the scraper when the source layout changes, and tweak the Zapier filters to reduce false positives.

I have earned a steady recurring revenue stream that covers the droplet cost and yields a profit margin of roughly 80 %. The initial setup required about 15 hours of work, after which the system runs with minimal manual intervention.

**Limitation and trade‑off**: The biggest trade‑off is the upfront time investment. While the ongoing maintenance is low, the initial development phase can be demanding, especially if the data source changes frequently. This means the side hustle may not provide immediate cash flow, but the long‑term passive nature makes it worthwhile for those who can allocate the early effort.
