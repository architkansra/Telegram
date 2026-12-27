# Zero-cost automation

## Zero‑Cost Automation  

I discovered a way to automate repetitive tasks without spending a dime.  

### Choose a trigger  
I set up a Google Sheet that receives new form responses. The sheet is linked to a Google Apps Script that fires a webhook whenever a new row appears. No cost is incurred because the script runs on Google’s free infrastructure.  

### Build the workflow with a no‑code platform  
I use n8n, which I self‑host on a small DigitalOcean droplet (the $5‑per‑month plan is optional; the droplet can run on a free tier from a cloud provider that offers a free tier). In n8n I created 12 workflows:  

- **Workflow A**: When the webhook is called, it parses the row, extracts the email address, and calls a free SendGrid API to add the address to a mailing list.  
- **Workflow B**: It posts a Slack message to a private channel, using the free Slack incoming webhook.  
- **Workflow C**: It writes a summary row back to the Google Sheet, using the free Google Sheets API.  

Each workflow runs up to 100 times per day, which is well within the free usage limits of the underlying services.  

### Add a lightweight script for heavy lifting  
I wrote a Python script that pulls a CSV file from a public bucket, transforms the data, and pushes the result to an Airtable base via its API. The script is triggered by a GitHub Actions workflow that runs on the free tier (2,000 minutes per month). A typical run processes 5,000 rows in under 30 seconds and consumes less than 5 minutes of compute time.  

### Connect third‑party services with free tiers  
- **Twilio**: I use the free trial credit to send SMS alerts when a critical event occurs. Each alert costs less than a cent, staying within the free credit.  
- **Zapier**: The free plan allows 100 tasks per month; I stay well below that by batching actions.  

### Monitor and maintain  
I set up UptimeRobot with 50 free checks to verify that the webhook endpoint and the script endpoint remain reachable. Alerts are sent to my email, which is monitored through a free Gmail filter.  

### One honest limitation  
The free tier of n8n imposes a 1,000‑execution limit per month on the self‑hosted instance; if I exceed this, the workflow stops until the next month. To avoid hitting the limit, I schedule batch runs during low‑traffic periods and keep each execution short. This trade‑off means I cannot run high‑frequency, real‑time processes without paying for a higher‑tier plan.  

### Why it works  
All components rely on free tiers or self‑hosted open‑source tools, so there is no recurring subscription cost. The system scales by adding new workflows or extending existing ones without adding expense.  

I have saved roughly 12 hours of manual data entry each week, and the automation continues to run without any direct financial outlay. The only constraint is the execution quota of the free tier, which I manage by careful batching and timing.
