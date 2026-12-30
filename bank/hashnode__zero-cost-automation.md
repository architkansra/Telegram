# Zero-cost automation

# Zero‑Cost Automation

I’ve built a reliable zero‑cost automation pipeline that runs without any subscription fees. The system uses only free tools and a handful of well‑defined steps, so it can be reproduced by anyone with a modest amount of technical comfort.

## The Tools I Use

| Tool | Why It’s Free | What I Do With It |
|------|---------------|-------------------|
| **GitHub** (public repository) | Unlimited private repositories for free, includes CI/CD runner | Host the automation script and the workflow definition |
| **GitHub Actions** | 2,000 compute minutes per month at no charge for public repos | Execute the script on a schedule |
| **Python 3.11** | Open‑source interpreter, no cost | Write the automation logic |
| **Requests** library | MIT‑licensed, no fee | Call external APIs |
| **Google Sheets** | Free tier of Google Workspace | Store data that the script updates or reads |

## Step‑by‑Step Setup

1. **Create a public GitHub repository**  
   I named mine `zero-cost-automation`. The repository is public so the free GitHub Actions minutes are available.

2. **Add a Python script** (`automation.py`)  
   The script does three concrete things:  
   - Fetches a JSON feed from a public API (e.g., a weather endpoint).  
   - Parses the data and writes the relevant fields into a Google Sheet using the `gspread` library.  
   - Appends a short log entry to a local text file for audit purposes.  

   Example snippet (numbers are illustrative):
   ```python
   import requests, gspread
   from oauth2client.service_account import ServiceAccountCredentials

   # 1. Retrieve data
   resp = requests.get('https://api.example.com/public-data')
   data = resp.json()                     # 150 records per request

   # 2. Write to Google Sheet
   scope = ['https://spreadsheets.google.com/feeds',
            'https://www.googleapis.com/auth/drive']
   creds = ServiceAccountCredentials.from_json_keyfile_name('service_account.json', scope)
   client = gspread.authorize(creds)
   sheet = client.open('Automation Log').sheet1
   sheet.append_row([data['timestamp'], data['value']])   # 2 columns per row

   # 3. Log locally
   with open('run.log', 'a') as f:
       f.write(f'Run completed at {data["timestamp"]}\n')
   ```

3. **Add a GitHub Actions workflow** (`.github/workflows/automation.yml`)  
   The workflow triggers once per day and runs the script for a maximum of 2 minutes:
   ```yaml
   name: Daily Automation

   on:
     schedule:
       - cron: '0 0 * * *'   # runs once every 24 hours

   jobs:
     run:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v3
         - name: Set up Python
           uses: actions/setup-python@v4
           with:
             python-version: '3.11'
         - name: Install dependencies
           run: |
             python -m pip install --upgrade pip
             pip install requests gspread oauth2client
         - name: Run automation script
           run: python automation.py
           timeout-minutes: 2
   ```

4. **Create the Google Sheet and service account**  
   - In Google Cloud Console, enable the Google Sheets API.  
   - Create a service account, download the JSON key, and place it in the repo as `service_account.json`.
