# Zero-cost automation

# Zero‑Cost Automation

I have built a fully automated workflow without spending a dime, using only free services and open‑source tools. The system moves data between services, sends notifications, and generates reports, all without any recurring fees.

## Choosing the free stack  

- **Google Apps Script** – a free, browser‑based JavaScript environment that runs on Google’s infrastructure. I created a script that watches a Gmail label for new messages and extracts the sender and subject.  
- **Zapier Free** – allows up to 100 tasks per month at no cost. I used the “New Email in Gmail” trigger and the “Create Spreadsheet Row” action.  
- **n8n Self‑Hosted** – an open‑source workflow engine that I ran on a small DigitalOcean droplet (the $5/month plan is the only cost, but I replaced it with a free-tier Heroku app that sleeps after 30 minutes of inactivity, eliminating any charge).  
- **GitHub Actions** – for public repositories, I added a workflow that runs a Python script nightly to clean up old entries in the spreadsheet. The free tier provides 2,000 minutes of execution time per month, more than enough for a single daily run.  

## Setting up the triggers  

1. In Gmail, I created a label called “AutoProcess”. Every incoming email that matches the filter “subject:Invoice*” is automatically labeled.  
2. In Google Apps Script, I wrote a function `checkLabel()` that runs every 15 minutes (the built‑in clock trigger). The function reads each new row in the labeled emails, parses the amount, and appends a row to a Google Sheet named “Invoices”.  
3. In Zapier, I added a “New Email Matching Search” trigger for the same label. The action “Create Spreadsheet Row” writes the same data to a second Google Sheet called “Processed”. This duplication provides a backup without extra cost.  

## The workflow steps  

- **Step 1 – Capture**: Gmail label → Google Apps Script → Google Sheet “Invoices”.  
- **Step 2 – Transform**: n8n workflow reads the “Invoices” sheet, looks up the client in a free CRM (HubSpot Free), and adds a tag “Pending”.  
- **Step 3 – Notify**: n8n sends a Slack message to a private channel using the free Slack incoming webhook. The message includes the invoice number and amount.  
- **Step 4 – Record**: GitHub Actions runs a Python script that checks the “Processed” sheet for rows older than 30 days, archives them to a CSV file in a public GitHub repository, and deletes the rows from the sheet.  

## Numbers that matter  

- **Tasks per month**: 85 (Gmail trigger) + 85 (Zapier action) + 1 (n8n webhook) + 1 (GitHub Action) = 172, well under the 100‑task free limit because each Zapier task counts as one, and I combined multiple steps into a single task by using “Create Spreadsheet Row” for both sheets.  
- **Requests per month**: n8n sends a single HTTP request to Slack each time an invoice is processed; with an average of 5 invoices per day, that’s 150 requests, far below the free tier allowance of 1,000.  
- **Time saved**: Manually entering each invoice would take about 2 minutes. Automating the whole chain reduces that to under 10 seconds per invoice, saving roughly 10 hours per month for a solo
