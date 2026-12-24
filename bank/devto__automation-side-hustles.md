# Automation side hustles

# Automating Your Side Hustle

I have built a small automation side hustle that runs a Python script on a cheap cloud VM. The script pulls product data from a public API, formats it into a CSV, and pushes it to a Google Sheet that feeds a simple Shopify store via the Storefront API. I run the script on a 10‑minute cron schedule, which costs about $5 a month for the VM and $0 for the free tier of the API.

To handle client outreach, I use a Make.com scenario that watches the Google Sheet for new rows, then sends a personalized email through Gmail using a template that includes the product name and a discount code. The email sequence runs automatically, and I have set up a reply‑to address that forwards questions to my personal inbox. This system has helped me close an average of three sales per week, each bringing in roughly $120 of revenue.

The tools I rely on are:
- Python 3.11 with the requests and pandas libraries
- DigitalOcean Droplet (1 GB RAM) for hosting
- Google Sheets as a lightweight database
- Make.com for workflow automation
- Gmail API for sending emails

My daily routine is simple. I spend about an hour each morning reviewing the spreadsheet for any anomalies, then let the automation run the rest of the day. I charge a flat $50 setup fee for new clients and a $20 monthly maintenance retainer, which covers minor tweaks and monitoring.

A concrete example of the workflow: when a new product is added to the API, the Python script appends a row to the sheet, the Make.com scenario detects the change, and an email is dispatched within five minutes. I track conversion rates in a separate Airtable base, updating it manually once a week.

One honest limitation is the upfront time investment. Setting up the script, configuring the API keys, and testing the email flow took me roughly 12 hours of focused work before the system ran smoothly. While the ongoing maintenance is low, the initial effort can be a barrier for someone looking for immediate cash flow.

Overall, automation lets me run a side business with minimal daily attention, freeing time for other projects while still generating a steady supplemental income.
