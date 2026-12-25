# Automation side hustles

# Automating Your Side Hustle Income

I run a small automation side hustle that generates a steady stream of extra cash. The core of my setup is a series of three Zapier Zaps that move data between Stripe, Google Sheets, and a Notion database.  

**Step 1 – Capture payment events**  
- I create a Zap that triggers on a new successful payment in Stripe.  
- The action adds a new row to a Google Sheet with columns for client name, amount, and timestamp.  

**Step 2 – Enrich data**  
- A second Zap watches the Google Sheet for rows that lack a client ID.  
- It calls the Clearbit API, pulls the company name and industry, then writes the extra fields back to the sheet.  

**Step 3 – Notify and invoice**  
- The third Zap triggers when a row is added to the sheet.  
- It posts a message to a Slack channel I use for tracking, and then sends a PDF invoice via Gmail using a templated email.  

**Tools and numbers**  
- Zapier (Free tier) handles about 150 tasks per day.  
- Google Sheets stores the data; I use formulas to calculate totals and flag overdue payments.  
- Notion holds a Kanban board that I update automatically from the sheet via a Make (Integromat) scenario, keeping my workflow visible without manual entry.  
- I spend roughly 5 hours setting up the workflows and another 2 hours each month tweaking filters.  

**Limitations**  
The main trade‑off is the upfront time investment; the automation only becomes profitable after the initial configuration, which can delay the first payout. Additionally, the free tier of Zapier caps the number of tasks, so scaling beyond that requires a paid plan and extra cost.  

Overall, the workflow lets me turn a single payment into a fully documented record, an automated notification, and an invoice without opening a new tab or typing a line of code. The system runs continuously, handling the repetitive parts while I focus on acquiring new clients. This balance of concrete steps, specific tools, and a clear limitation makes the side hustle viable long after the initial setup is complete.
