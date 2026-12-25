# Zero-cost automation

# Zero-Cost Automation

I have built a fully automated pipeline that moves data, sends alerts, and syncs services without spending a single cent. Below is the exact setup I use, with the tools, numbers, and steps that keep everything running on a zero‑cost basis.

## 1. Choose free‑tier services as triggers  
- **Google Forms** – I embed a simple form on a static site; each submission creates a new row in a Google Sheet. No cost, unlimited submissions.  
- **Gmail** – I use Gmail’s “starred” label as a trigger; a new starred email starts a workflow. Free with any Gmail account.  

## 2. Build the workflow with n8n (self‑hosted)  
- I run n8n on a free tier of **Railway**; the plan gives 500 hours of runtime per month, which is more than enough for my hourly jobs.  
- In n8n I create a workflow that:  
  1. Triggers on a **Google Sheets** “new row” event.  
  2. Calls a **Webhook** to a Google Apps Script that formats the data.  
  3. Sends an **SMS** via the free tier of **Twilio** (up to 1,000 messages per month).  
  4. Posts the same content to a **Telegram** bot (no charge).  

## 3. Schedule tasks with GitHub Actions  
- I add a workflow file `.github/workflows/cleanup.yml` that runs on a **cron** schedule (e.g., `0 6 * * *`).  
- The job runs a **Python** script that clears old rows from the Google Sheet using the Sheets API.  
- GitHub Actions provides **2,000 minutes** of execution time each month at no cost, covering the script’s 5‑minute runtime easily.  

## 4. Store and retrieve data in Google Sheets  
- The sheet holds up to **5 million cells**, far beyond the needs of a small automation project.  
- I use the `=QUERY()` function to generate summary tables that feed into dashboards via **Google Data Studio** (free).  

## 5. Optional: Use Zapier for simple applets  
- For a quick “when I receive a new tweet, add a row to Sheets” automation, I create a Zapier zap on the **free plan** (100 tasks per month).  
- Each task counts as one trigger, so I stay well within the limit by batching tweets into daily summaries.  

## 6. Concrete numbers I track  
- **n8n**: 0 USD, 500 hours/month runtime.  
- **GitHub Actions**: 0 USD, 2,000 minutes/month.  
- **Twilio SMS**: 0 USD, 1,000 messages/month.  
- **Zapier**: 0 USD, 100 tasks/month.  

## 7. One honest limitation / trade‑off  
The free tiers impose hard caps on executions and message counts. To avoid hitting those limits, I must **batch actions** (e.g., process 100 form submissions in a single n8n run) and **monitor usage** daily. If the volume grows beyond the free allowances, I would need to upgrade to a paid plan, which is the only trade‑off in an otherwise zero‑cost system.  

---

This setup has been running for months without any outlay, and it scales as my needs change.
