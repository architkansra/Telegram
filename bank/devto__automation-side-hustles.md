# Automation side hustles

# Automating Your Side Hustle Income

I have built a side hustle that runs mostly on automation, and I can share the exact tools and steps I use. The core of my setup is a Python script hosted on GitHub Actions that pulls product data from a Shopify store via the API, processes it in Google Sheets, and triggers a Zapier webhook that posts to a Discord channel. The script runs in about three minutes, processes roughly 200 product listings, and saves me roughly four hours each week.

**Step 1 – Choose a trigger.** I use a scheduled GitHub Action that runs every 24 hours. The cron expression is `0 6 * * *`, which means the job fires at 6 AM UTC. No calendar dates are needed; the interval is fixed.

**Step 2 – Pull data.** The Python code uses the `requests` library to call the Shopify Admin API endpoint `/admin/api/2024-04/products.json`. I paginate through results, storing each product’s ID, title, price, and inventory status in a Google Sheet via the `gspread` library. The sheet is the single source of truth for my pricing dashboard.

**Step 3 – Transform and enrich.** In the same script I add a price‑adjustment rule: if inventory is below 10, the price is increased by 5 %. The calculation is a one‑line Pandas operation, and the updated values are written back to the sheet.

**Step 4 – Notify.** A Zapier “Webhooks by Zapier” trigger watches the Google Sheet for changes. When a row is updated, Zapier sends a Discord webhook message that includes the product title and new price. I have a Discord channel named `#price‑alerts` where the messages appear instantly.

**Step 5 – Monitor and maintain.** I set up a simple Slack notification in GitHub Actions that fires if the script fails. The notification includes the error traceback, so I can fix the issue within a few hours. The whole pipeline costs me about eight hours to configure initially, then roughly an hour each month for updates when Shopify changes its API.

The biggest trade‑off is the upfront time investment. Setting up the automation can take eight to ten hours before you see any recurring savings, and you must revisit the workflow whenever the source API changes. This effort is a necessary cost for a hands‑off income stream, but it pays off once the system runs reliably on its own.
