# Automation side hustles

# Automation Side Hustles

I discovered a side hustle that runs on simple automation tools, and it has been generating steady extra income.  

**Step 1 – Choose a trigger**  
I set up a Zapier workflow that watches a Stripe webhook for successful payments. The trigger fires each time a payment is confirmed.  

**Step 2 – Capture data**  
The Zap adds a new row to a Google Sheet that contains the transaction ID, amount, and date. I configured the sheet to hold up to 5,000 rows, which is more than enough for my current volume.  

**Step 3 – Notify**  
The same Zap sends a Slack message to a private channel so I can see the new entry instantly.  

**Step 4 – Process the numbers**  
I wrote a Python script that runs on a free‑tier AWS Lambda. The script reads the new row, applies a 5 % commission calculation, and writes the result back to the sheet. The script uses pandas for data handling and takes about 2 seconds to finish per row.  

**Step 5 – Automate the run**  
The Lambda is scheduled to run every 5 minutes, picking up any rows that have not yet been processed.  

**Tools I use**  
- Zapier (free plan) for the workflow builder  
- Stripe for payment processing  
- Google Sheets for data storage  
- Slack for real‑time alerts  
- AWS Lambda (free tier) for the Python script  
- pandas for data manipulation  

**Result**  
With this setup I handle roughly 200 transactions each month, and the automation saves me about 4 hours of manual data entry per month.  

**Limitation**  
The main trade‑off is that the Python script requires occasional maintenance; a change in Stripe’s API fields can break the script, and fixing it typically takes 30 minutes of my time.  

Overall, this automation side hustle shows that a few well‑chosen tools can turn a simple payment notification into a reliable, low‑maintenance income stream.
