# Automation side hustles

# Automating Your Side Hustle: A Practical Guide  

I started a side hustle that sends automated outreach emails to freelance writers. The whole system runs on a handful of tools and a short Python script, and it now handles the majority of the daily workload.

## The Core Workflow  

1. **Lead Capture** – I use a Google Form that feeds directly into a Google Sheet. The sheet acts as the source of truth for new contacts.  
2. **Data Enrichment** – A Make (formerly Integromat) scenario watches the sheet for new rows. When a row appears, it calls the Clearbit API to append the writer’s email address and company name. This step adds about 5 % more usable data per batch.  
3. **Email Generation** – The Python script runs on a free-tier AWS Lambda function. It pulls the latest 50 rows, pulls the enriched data from the sheet, and constructs a personalized email using a templated Jinja2 file. The script sends the emails via SendGrid’s API, which costs roughly $20 per month for the volume I handle (about 1,200 emails).  
4. **Tracking & Logging** – Each sent email writes a line to a separate Airtable base. The base includes columns for the writer’s name, send date, open status, and reply status. I set up an automation in Airtable that flags any email that remains unopened after 48 hours, prompting a follow‑up manually.  

## Concrete Numbers  

- **Time saved:** The manual process used to take 6 hours per week; the automated flow now averages 1 hour of oversight per week.  
- **Cost:** Google Sheet (free), Clearbit (first 100 enrichments free, then $0.50 per additional), SendGrid (free tier up to 100 emails, then $20/month), AWS Lambda (free tier covers the compute). Total monthly expense stays under $30.  
- **Throughput:** The script processes 200 new leads per day without manual intervention.  

## Steps to Replicate  

1. **Create a Google Form** that asks for the writer’s name, niche, and preferred contact method.  
2. **Link the form to a Google Sheet**; enable “Create a new spreadsheet” in the form settings.  
3. **Set up a Make scenario**:  
   - Trigger: “Watch rows added to Google Sheet.”  
   - Action 1: “HTTP request to Clearbit Enrichment API” (use the writer’s name and niche).  
   - Action 2: “Update the Google Sheet with the new email address.”  
4. **Write the Python script**:  
   - Import `boto3` for AWS Lambda, `pandas` for reading the sheet (via the Google Sheets API), and `sendgrid` for sending emails.  
   - Loop through the new rows, format the email body with placeholders like `{{first_name}}`, and send via SendGrid.  
   - Append a log entry to Airtable after each send.  
5. **Deploy the script** to AWS Lambda; set a CloudWatch event to run it daily at a fixed time (e.g., 09:00).  
6. **Create an Airtable base** with fields for tracking opens and replies; enable the “When a record matches conditions” automation to send a Slack notification for unopened emails.  

## One Honest Limitation  

The biggest trade‑off is the initial learning curve. Setting up the Python script required me to spend roughly 12 hours learning the Google Sheets API, the SendGrid client, and error‑handling for API rate limits. If you’re not comfortable with basic coding, the time investment can feel steep, and any change in the API (e.g., a new version of Clearbit) can break the flow until you update the script.

## Why It Works  

Because the system is built around services that scale automatically, the effort stays constant regardless of how many leads pour in. The automation handles the repetitive tasks, freeing me to focus on crafting the actual message and on the high‑value follow‑ups that convert leads into paid work.  

If you’re willing to invest a few hours upfront to wire these components together, the side hustle can run itself for months with minimal ongoing attention.
