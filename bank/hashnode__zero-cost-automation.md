# Zero-cost automation

# Zero-Cost Automation: My Hands-On Guide

I have built a zero‑cost automation system that runs my daily tasks without paying for any SaaS subscription. The entire workflow lives on free tiers of public services and a handful of open‑source tools, and it can be reproduced with only a few minutes of setup.

**Step 1 – Create a trigger source**  
I use a Google Sheet as a lightweight database. The sheet contains three columns: `ID`, `Task`, and `Status`. Whenever I need a new job to run, I add a row with a unique ID and set `Status` to “pending”. The sheet’s URL is the only piece of information the automation needs to watch.

**Step 2 – Deploy the workflow engine**  
I run n8n on a free Render.com instance. The free tier grants 1,000 execution minutes per month and unlimited nodes, which is sufficient for my light usage. After creating a free Render account, I connect the GitHub repository that holds my n8n workflow definition, enable the service, and obtain the public URL for the workflow.

**Step 3 – Connect the trigger**  
Inside n8n, I add a “Google Sheets” node set to “Watch Spreadsheet”. I specify the sheet ID and the worksheet name. The node polls the sheet every five minutes (the shortest interval allowed by the free plan) and emits an item for each new row where `Status` equals “pending”.

**Step 4 – Define the processing logic**  
From the “Watch Spreadsheet” node, I chain a “Function” node that parses the `Task` field. The function builds a JSON payload and passes it to an “HTTP Request” node. The request targets a webhook URL provided by a free ngrok tunnel that forwards to a local Python script running on my laptop. The script reads the payload, performs the required work (for example, sending an email via a free SMTP service), and writes a confirmation back to the sheet by updating the `Status` column to “completed”.

**Step 5 – Automate the cycle**  
To ensure the workflow runs even when no new rows appear, I add a “Cron” node set to “every hour”. The cron node simply triggers the same “Watch Spreadsheet” node, forcing n8n to evaluate pending items on a regular schedule. This eliminates the need for manual clicks while staying within the free execution budget.

**One honest limitation**  
The free tier of n8n caps the total number of execution minutes per month. Heavy workloads that require many API calls or long-running processes can quickly exhaust this limit, forcing me to either throttle the workflow or accept occasional missed runs. This trade‑off means I must monitor the usage dashboard and occasionally pause non‑essential tasks.

By chaining a free Google Sheet, a self‑hosted n8n instance, a ngrok tunnel, and a tiny local script, I have a fully functional zero‑cost automation pipeline that can be replicated by anyone willing to invest a few minutes of initial configuration. The system scales with the limits of the free services, and the only ongoing cost is the time spent maintaining the simple spreadsheet and checking the execution minutes dashboard.
