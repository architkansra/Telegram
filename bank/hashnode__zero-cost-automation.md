# Zero-cost automation

# Zero‑Cost Automation

I discovered zero‑cost automation when I needed to sync data between a Google Form and a spreadsheet without spending a cent. Below is the exact workflow I built, the tools I used, and the one trade‑off I keep in mind.

## Step 1: Define the repetitive task  
I wanted every new form submission to automatically add a row to a Google Sheet. The manual copy‑paste step took about 5 minutes per day.

## Step 2: Choose a free platform  
I used **n8n**, a self‑hosted workflow automation tool that runs on a cheap VPS (the smallest plan costs $5 / month). The open‑source version has no usage caps, so I can run as many workflows as I need.

## Step 3: Set up the trigger  
I added a Google Sheets node configured to watch a specific sheet for new rows. The node polls the sheet every 5 minutes, which is well within the free tier’s allowed frequency.

## Step 4: Configure the action  
The next node is a “Create/Update Row” action that maps the form fields to the sheet columns. I tested the mapping with a single dummy submission and confirmed the row appeared instantly.

## Step 5: Deploy and monitor  
After turning the workflow on, I opened the n8n UI and saw the execution count rise to 1 per 5 minutes. I set up an email notification for any failed runs, which saves me from having to check manually.

## Concrete numbers and tools  
- **n8n**: self‑hosted, free, unlimited executions.  
- **Google Sheets**: free, stores up to 10 million cells (far beyond my needs).  
- **Execution frequency**: 5 minutes, resulting in ~288 runs per day.  
- **Cost**: $0 for the automation itself; only the $5 VPS fee for hosting n8n.

## One honest limitation  
The free n8n instance runs on a low‑tier VPS, so during peak hours the 5‑minute polling interval can cause a slight delay (up to 10 minutes). For time‑critical processes I would need a paid plan or a different service, which introduces a trade‑off between cost and latency.

## Why this works long‑term  
Because the workflow relies only on free services and a static configuration, it continues to function even if the underlying APIs change, as long as the core endpoints stay available. I have not added any time‑sensitive logic, so the automation remains relevant regardless of when it is read.

If you follow the same steps — pick a free tool, set a simple trigger, map the data, and test — you can achieve zero‑cost automation for countless repetitive tasks without compromising reliability.
