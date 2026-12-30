# Automation side hustles

# Automation Side Hustles

I built a side hustle that runs a Python script to pull data from a public API, formats it in a Google Sheet, and triggers a Fiverr gig via Zapier. The script executes 100 times each day, handling 500 rows per run, which translates to roughly 15,000 rows processed monthly. My monthly revenue averages $275 after deducting the $15 fee for the API plan and the $10 Zapier starter plan.

**Step‑by‑step workflow**

1. **Identify a repetitive task** – I chose to collect product listings from an e‑commerce API that updates hourly.  
2. **Write the data‑pull script** – Using Python 3.11 and the `requests` library, I wrote a function that fetches JSON, extracts the fields I need, and writes the result to a Google Sheet via the Sheets API.  
3. **Set up the automation trigger** – I created a Zapier workflow that watches the Google Sheet for new rows. When a row appears, Zapier sends an email to a Fiverr gig offering a “quick data cleanup” service.  
4. **Monetize the output** – Each completed gig earns $5, and I typically fulfill 5–6 gigs per week, which covers the $15 monthly cost and adds profit.  
5. **Iterate and scale** – I added a Make.com scenario to parallel‑process multiple API calls, increasing daily volume to 200 runs and boosting monthly earnings to about $500.

**Tools and numbers I rely on**

- Python 3.11, `requests`, `pandas` for data cleaning  
- Google Sheets API (free tier)  
- Zapier Starter plan ($10/month)  
- Make.com Basic plan ($9/month)  
- Fiverr gig pricing ($5 per order)  

**One honest limitation**

The biggest trade‑off is the upfront time investment. Building a reliable script took me roughly 12 hours of debugging before it ran without errors, which delayed my first payout. Once the pipeline is stable, the ongoing maintenance is minimal, but any API change can require a quick rewrite, adding occasional bursts of work.

If you have a repetitive task that consumes a few hours each week, a small script combined with a no‑code automation platform can turn that time into a steady side income without needing a full‑time commitment. The key is to pick a task with consistent demand and to keep the code simple enough to maintain with minimal ongoing effort.
