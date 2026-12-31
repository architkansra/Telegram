# Automation side hustles

# Automation Side Hustles

I run a small automation side hustle that generates a steady supplemental income by linking repetitive tasks to low‑cost cloud services.

**Workflow example**  
I created a Zapier workflow that triggers when a new entry is submitted through a Typeform questionnaire. The zap adds a row to a Google Sheet, then uses a Filter step to check the “urgent” flag. If the flag is set, the workflow calls a Gmail action to send a personalized email with an invoice PDF attached. The invoice is generated automatically from a PDF template stored in Google Drive, and the payment link is created via Stripe. Each completed form results in a $15 invoice, and I handle roughly 30 forms per week, netting $450 in revenue.

**Tools and numbers**  
- **Zapier**: free tier for up to 100 tasks per month; I stay within this limit by consolidating steps.  
- **Google Sheets**: used as a lightweight database; I keep the sheet under 5,000 rows to avoid performance issues.  
- **Stripe**: charges 2.9 % + 30¢ per transaction; for a $15 invoice the fee is $0.54, leaving $14.46 net per sale.  
- **Make.com** (formerly Integromat) is another option; I tested it for a data‑scraping scenario that pulls public API data every 15 minutes, stores results in Airtable, and then triggers a Notion page update. The scenario costs $9 per month on the paid plan.  

**Steps to replicate**  
1. Identify a repetitive task that clients are willing to pay for (e.g., form processing, data extraction, report generation).  
2. Choose a no‑code automation platform that offers a free tier; sign up and connect the required apps (Typeform → Google Sheets → Gmail → Stripe).  
3. Build the workflow: trigger → action (add row) → condition (filter) → action (send email with invoice).  
4. Create a simple invoice template in Google Docs, link it to the workflow so the PDF is generated automatically.  
5. Test the entire chain with a dummy submission; verify that the email arrives, the invoice is correct, and the Stripe payment link works.  
6. Publish the form link on relevant forums, LinkedIn groups, or niche subreddits; track conversions in the Google Sheet.  

**Limitation / trade‑off**  
The main limitation is the upfront time investment required to design and debug the automations; if a workflow fails, troubleshooting can take several hours, which may offset the short‑term earnings for newcomers.  

By focusing on high‑value, low‑complexity tasks and leveraging free or inexpensive cloud services, the side hustle can be launched with minimal overhead and scaled as demand grows.
