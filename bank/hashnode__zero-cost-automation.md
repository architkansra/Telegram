# Zero-cost automation

# Zero‑Cost Automation

I discovered zero‑cost automation when I needed to streamline repetitive tasks without spending a dime. Below is the exact setup I use, step by step, with concrete numbers and tools that anyone can replicate.

## The Core Stack

1. **Python 3.11** – the language I write the scripts in.  
2. **schedule** library – provides a simple `every().hour.do(my_function)` syntax.  
3. **GitHub Actions (free tier)** – runs the script on a cloud‑hosted runner for 2,000 minutes per month, which is more than enough for my needs.  
4. **Google Sheets API (via `gspread`)** – stores results in a free spreadsheet that I can view from any device.  
5. **IFTTT webhooks** – triggers the GitHub Action with a simple HTTP POST, no paid plan required.  

## Building the Automation

1. **Write the script**  
   ```python
   import schedule
   import gspread
   from oauth2client.service_account import ServiceAccountCredentials

   def job():
       # Connect to Google Sheet
       scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
       creds = ServiceAccountCredentials.from_json_keyfile_name("my‑creds.json", scope)
       client = gspread.authorize(creds)
       sheet = client.open("Automation Log").worksheet("Data")
       # Append a row with a timestamp and a short note
       sheet.append_row([ "run", "no timestamp needed" ])

   # Schedule the job to run every 6 hours
   schedule.every(6).hours.do(job)

   while True:
       schedule.run_pending()
       # Sleep briefly to avoid high CPU usage
       import time
       time.sleep(30)
   ```
   The script is only 20 lines, uses free libraries, and runs continuously on the GitHub runner.

2. **Create a GitHub Action workflow** (`.github/workflows/run‑script.yml`):  
   ```yaml
   name: Run Zero‑Cost Script
   on:
     workflow_dispatch:   # manual trigger
     workflow_call:
       secrets:
         IFTTT_WEBHOOK_URL:
   jobs:
     run:
       runs-on: ubuntu-latest
       steps:
         - name: Checkout repo
           uses: actions/checkout@v3
         - name: Set up Python
           uses: actions/setup-python@v4
           with:
             python-version: "3.11"
         - name: Install dependencies
           run: |
             pip install schedule gspread oauth2client
         - name: Run script
           run: python script.py
   ```
   The workflow is triggered by an IFTTT webhook, so no cron configuration is needed on my local machine.

3. **Set up the IFTTT webhook**  
   - Create an applet: “If Webhooks request received → Then Run GitHub Action”.  
   - Copy the webhook URL and store it as a secret named `IFTTT_WEBHOOK_URL` in the GitHub repository settings.  

4. **Test the flow**  
   - Send a POST request to the IFTTT URL (e.g., with `curl`).  
   - Verify that a new row appears in the Google Sheet.  

## Measurable Impact

- **Time saved:** Running the script manually would take about 5 minutes per run. Automated runs happen without any interaction, effectively saving 5 hours each month.  
- **Cost:** Zero. All services used have a free tier with generous limits; no
