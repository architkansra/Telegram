# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I have built a system that moves data, triggers notifications, and runs reports without spending a cent. Below is the exact workflow I use, the tools I rely on, and the trade‑off I accept to keep everything free.

## Tools I Use

| Purpose | Free Tool | How I Access It |
|---------|-----------|-----------------|
| Data storage | Google Sheets | Free with a personal Google account |
| Scripting | Python 3 (any recent version) | Run locally or on a free cloud container |
| Trigger automation | GitHub Actions | Free tier includes unlimited public repositories and 2,000 minutes per month for private repos |
| Notification | Discord webhook | Free Discord server, webhook URL created in server settings |
| Optional UI | Notion (free personal plan) | Free account provides API access for simple read/write operations |

All of these services are free for typical personal or small‑team usage and require no credit card.

## Step‑by‑Step Setup

1. **Create a Google Sheet**  
   - Open Google Sheets, make a new spreadsheet, and add a tab called “Data”.  
   - In cell A1, type “Timestamp”. In B1, type “Value”.  
   - Share the sheet with the email address of the Google service account you will create later (e.g., `my-bot@mydomain.com`).  

2. **Set Up a Python Script**  
   - Install Python on your machine or in a free cloud container (e.g., Railway, Render, or Fly.io).  
   - Install the libraries: `pip install gspread oauth2client requests`.  
   - Write a script that:  
     a. Authenticates with Google using a service‑account JSON key (downloaded from the Google Cloud console).  
     b. Opens the “Data” tab and reads the latest row.  
     c. Sends the “Value” field to a Discord webhook URL via an HTTP POST request.  

3. **Create a Discord Webhook**  
   - In Discord, go to Server Settings → Integrations → Webhooks → New Webhook.  
   - Copy the webhook URL; you will paste it into the Python script.  

4. **Write a GitHub Action Workflow**  
   - In your GitHub repository, add a file `.github/workflows/automation.yml`.  
   - Content of the workflow (example):  

     ```yaml
     name: Daily Automation
     on:
       schedule:
         - cron: '0 6 * * *'   # runs at 06:00 UTC every day
     jobs:
       run:
         runs-on: ubuntu-latest
         steps:
           - name: Checkout code
             uses: actions/checkout@v3
           - name: Set up Python
             uses: actions/setup-python@v4
             with:
               python-version: '3.11'
           - name: Install dependencies
             run: |
               pip install gspread oauth2client requests
           - name: Run script
             env:
               GOOGLE_APPLICATION_CREDENTIALS: ${{ secrets.GOOGLE_CREDS }}
               DISCORD_WEBHOOK: ${{ secrets.DISCORD_WEBHOOK }}
             run: python3 automate.py
     ```  

   - Add the Google service‑account JSON as a secret named `GOOGLE_CREDS`.  
   - Add the Discord webhook URL as a secret named `DISCORD_WEBHOOK`.  

5. **Test the Workflow**  
   - Push a commit to the repository.  
   - In the Actions tab, watch the “Daily
