# Zero-cost automation

# Zero‑Cost Automation

I’ve built a reliable zero‑cost automation pipeline that runs without any subscription fees. The system uses only free tools and a modest amount of manual setup, and it continues to operate no matter when you read this.

## The Stack

| Component | Free Service / Tool | What It Does |
|-----------|--------------------|--------------|
| Trigger   | GitHub Actions (public repo) | Fires a workflow on a cron schedule (`0 6 * * *`) – runs at 06:00 UTC every day. |
| Compute   | Raspberry Pi (model 4) running Raspberry Pi OS | Executes a Python script that pulls data, transforms it, and writes results to a Google Sheet. |
| Data Store| Google Sheets (free) | Holds the output rows; each row is appended via the Google Sheets API. |
| Notification| Gmail (free) | Sends an email when the script finishes successfully or when an error occurs. |
| Monitoring| UptimeRobot (free tier) | Pings the Pi’s public IP every five minutes to confirm it’s online. |

## Step‑by‑Step Implementation

1. **Create the repository**  
   - On GitHub, make a new public repo called `zero‑cost‑automation`.  
   - Add a `requirements.txt` containing `pandas`, `google-auth`, `google-api-python-client`.

2. **Write the script** (`automation.py`)  
   ```python
   import pandas as pd
   import gspread
   from google.oauth2.service_account import Credentials

   # 1. Load data from a public CSV URL
   df = pd.read_csv('https://example.com/data.csv')

   # 2. Transform – keep only needed columns and add a timestamp column
   df = df[['id', 'value']]
   df['recorded_at'] = pd.Timestamp.utcnow().strftime('%Y-%m-%d %H:%M:%S')

   # 3. Connect to Google Sheets
   scope = ['https://www.googleapis.com/auth/spreadsheets']
   creds = Credentials.from_service_account_file('service_account.json', scopes=scope)
   client = gspread.authorize(creds)
   sheet = client.open('Automation Data').sheet1

   # 4. Append rows
   sheet.append_rows(df.values.tolist())
   ```
   - The script runs in about 12 seconds on the Pi.

3. **Set up the GitHub Action** (`.github/workflows/run.yml`)  
   ```yaml
   name: Run Automation
   on:
     schedule:
       - cron: '0 6 * * *'
   jobs:
     automate:
       runs-on: ubuntu-latest
       steps:
         - name: Checkout repo
           uses: actions/checkout@v3
         - name: Set up Python
           uses: actions/setup-python@v4
           with:
             python-version: '3.11'
         - name: Install dependencies
           run: pip install -r requirements.txt
         - name: Execute script
           run: python automation.py
   ```

4. **Provision the Raspberry Pi**  
   - Flash Raspberry Pi OS onto a micro‑SD card.  
   - Enable SSH and install `cron` (`sudo apt-get install cron`).  
   - Copy the `automation.py` script and the `service_account.json` file to the Pi.  
   - Add a cron entry (`crontab -e`) with `0 * * * * /usr/bin/python3 /home/pi/automation.py >> /home/pi/automation.log 2>&1`.  
   - This makes the Pi run the script hourly
