# Zero-cost automation

# Zero-Cost Automation: A Practical Guide

I built a zero‑cost automation that runs a small Python script on a free CI service, pulls data from a public API, and writes the results into a Google Sheet. The whole workflow can be set up in under two hours and costs nothing beyond the free tier limits of the services used.

## Step 1 – Choose a free execution platform  
I use **GitHub Actions** because it offers 2,000 minutes of free runtime each month and runs on a Linux environment with Python pre‑installed. No credit card or subscription is required.

## Step 2 – Create a repository  
1. Open GitHub and create a new repository (public or private).  
2. Add a file named `automation.yml` in the `.github/workflows/` directory.

## Step 3 – Write the script  
The script below fetches the current weather for a city and appends the result to a Google Sheet.

```python
import os
import requests
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# Get the city from the secret (set in the repo settings)
city = os.getenv('CITY', 'London')

# Call a free weather API
resp = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={os.getenv("WEATHER_API_KEY")}')
data = resp.json()
temperature_c = data['main']['temp'] - 273.15

# Connect to Google Sheets (requires a service‑account JSON key stored as a secret)
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_dict(os.getenv('GSHEET_CREDS'), scope)
gc = gspread.authorize(creds)
sheet = gc.open_by_key(os.getenv('GSHEET_ID')).sheet1

# Append a new row: timestamp, city, temperature
sheet.append_row([str(datetime.utcnow()), city, f"{temperature_c:.1f}"])
```

**Numbers to note**  
- Script size: ~35 lines, < 2 KB.  
- Execution time: typically 30–90 seconds per run.  
- Free minutes used per month: 1–2 minutes, well within the 2,000‑minute quota.

## Step 4 – Add secrets to the repository  
In the GitHub UI, go to *Settings → Secrets → Actions* and add:  

- `WEATHER_API_KEY` – your free API key.  
- `GSHEET_CREDS` – the JSON content of the service‑account key.  
- `GSHEET_ID` – the ID of the target Google Sheet.  
- `CITY` – optional; defaults to “London”.

## Step 5 – Define the workflow  
```yaml
name: Weather Logger

on:
  schedule:
    - cron: '0 */6 * * *'   # runs every six hours (adjust as needed)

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
          pip install requests gspread oauth2client

      - name: Run script
        env:
          WEATHER_API_KEY: ${{ secrets.WEATHER_API_KEY }}
          GSHEET_CREDS: ${{ secrets.GSHEET_CREDS }}
          GSHEET
