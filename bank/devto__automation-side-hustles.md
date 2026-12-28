# Automation side hustles

# Automating Your Side Hustle Income

I started by picking a niche where repetitive data collection could be turned into a revenue stream. The first step was to locate a public API that supplied the information I needed. I found a product‑listing API that returned JSON objects for each item, and I wrote a small Python 3.11 script that called the endpoint every hour, parsed the JSON with the `requests` library, and filtered out irrelevant fields.

Next, I needed a place to store the data. I used a Google Sheet as a lightweight database, connecting it to the script via the `gspread` library and a service‑account token. The script appended each new record to the sheet, creating a growing log that could be accessed by anyone with the link.

To turn the data into income, I set up an affiliate funnel. I used Make (formerly Integromat) to watch the Google Sheet for new rows, then triggered an email campaign through MailerLite that included a short review and a unique affiliate link for each product. The automation flow looked like this:

1. **Watch Google Sheet** – Make scenario runs every 15 minutes.  
2. **Create Draft Email** – Populate a MailerLite template with product title, image URL, and affiliate link.  
3. **Send Email** – Schedule the email to go out to the subscribed list automatically.  

With a list of 2,000 subscribers, the click‑through rate settled around 2 %, which translated to roughly $200 per month in affiliate commissions after a few weeks of consistent posting.

I also experimented with a passive‑ad model. By feeding the same Google Sheet into an Airtable base, I could generate a simple HTML table that I embedded on a low‑maintenance WordPress site using a WP‑Automate plugin. The site displayed the latest listings, and each impression generated ad revenue through Google AdSense. That side of the business earned an additional $30 per month with virtually no extra effort.

**Concrete steps I followed**

- Identify a data source that updates regularly (API, RSS, public database).  
- Write a script (Python, Node, or Bash) to pull the data on a schedule (cron, GitHub Actions, or a cloud function).  
- Store the data in a cloud spreadsheet or simple database (Google Sheets, Airtable, Notion).  
- Build an automation workflow (Zapier, Make) that reacts to new entries and triggers a monetization method (email, ad, product sale).  
- Test the flow with a small sample, then scale the subscriber or traffic base.  

**Honest limitation**

The biggest trade‑off is the upfront time investment. Setting up the data pipeline, the spreadsheet integration, and the email automation took about 15 hours before any revenue materialized. Once running, the system required only occasional maintenance — like updating API keys or tweaking the email copy — but the initial effort is a real barrier for beginners.
