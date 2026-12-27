# Zero-cost automation

# Zero‑Cost Automation

I built a zero‑cost automation pipeline that moves data between services without paying for any software. The system runs on a free tier of IFTTT, a self‑hosted n8n instance, and a Python script executed by GitHub Actions.

## Setup Steps  

1. **Create a trigger** – I add a new row to a Google Sheet whenever I need an automated action. The sheet is the only external service that requires a free Google account.  

2. **Expose a webhook** – In IFTTT I set up a “Webhooks” applet that fires when the Google Sheet row is added. The free plan allows up to three applets, which is sufficient for this simple trigger.  

3. **Write the processing script** – I use a short Python script (≈30 lines) that reads the new row, formats the data, and posts it to a Telegram channel via the Telegram Bot API. The script runs on GitHub Actions, which provides 2,000 free minutes per month for public repositories; my workflow consumes less than 5 minutes each run.  

4. **Chain actions with n8n** – I host n8n Community Edition on a low‑cost VPS (the base plan is free for personal use). The n8n workflow pulls the JSON payload from the webhook, transforms it, and calls the Python script via a “Shell Command” node.  

5. **Verify execution** – Each time the script finishes, I receive a Telegram message confirming the number of rows processed. In a typical month I see about 150 successful runs, each handling 5–10 rows.  

## Tools and Numbers  

- **Google Sheet** – free, unlimited rows for personal use.  
- **IFTTT Webhooks** – free tier, 3 applets, 5 triggers.  
- **Python 3.11** – runs on GitHub Actions, 0 USD cost.  
- **n8n Community Edition** – self‑hosted, 0 USD (VPS cost covered by existing personal subscription).  
- **Telegram Bot API** – free, unlimited messages for personal accounts.  

## Honest Limitation  

The IFTTT free tier caps the number of applets and triggers, so I cannot combine more than three separate services in a single chain without upgrading. This trade‑off means I must keep the workflow simple; adding a fourth service would require a paid plan or a different free service that does not integrate directly with IFTTT.

## Why It Works  

All components are freely available, and the only recurring resource is the time I spend maintaining the script. Because the script is idempotent and the webhook fires only on new rows, there is no risk of duplicate processing. The system can be replicated for any similar need — just replace the Google Sheet with another free trigger source and adjust the script accordingly.
