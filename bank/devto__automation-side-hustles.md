# Automation side hustles

# Automating a Side Hustle

I built a small automation side hustle that now brings in a steady stream of extra cash. The core of the business is a Python script that runs on a cheap cloud VM and a Make.com scenario that connects three services.

**Step 1 – Capture triggers**  
I set up a Stripe webhook that fires whenever a payment is successful. The webhook URL points to a tiny Flask endpoint hosted on a $5‑per‑month DigitalOcean droplet. The endpoint records the transaction ID and amount in a Google Sheet via the Google Sheets API.

**Step 2 – Generate deliverables**  
A second Make.com scenario watches the Google Sheet for new rows. When a row appears, it pulls the customer’s email from a Airtable base, creates a PDF invoice with the python‑docx library, and stores the file in a Dropbox folder. The scenario runs 150 times per day, which translates to about 5 hours of manual work saved each week.

**Step 3 – Notify and archive**  
The same scenario sends a Slack message to a private channel and adds a tag “processed” to the row. All steps are logged in a separate Google Sheet that I review once a month to verify that no invoices were missed.

**Numbers that matter**  
- 30 invoices processed per week  
- 6 hours of manual entry eliminated  
- $150 monthly revenue after platform fees  
- 2 hours of initial setup time  

**Tool list**  
- DigitalOcean droplet (Ubuntu 22.04) – $5/mo  
- Python 3.11 with Flask and requests libraries  
- Google Sheets API (free tier)  
- Make.com (formerly Integromat) – free plan up to 1,000 operations per month  
- Dropbox Business – $12/mo for 2 TB storage  
- Slack free tier for notifications  

**One honest limitation**  
The biggest trade‑off is maintenance: if Stripe changes its webhook payload or Dropbox updates its API, the script can break and I must intervene within a day to avoid missed invoices. This means I spend a few hours each month monitoring logs and updating code, which reduces the “set‑and‑forget” appeal.

Overall, the automation side hustle shows that a modest amount of scripting combined with visual workflow tools can create a reliable, low‑maintenance income stream. The key is to pick services with stable APIs, keep the code simple, and allocate a small buffer of time each month for updates.
