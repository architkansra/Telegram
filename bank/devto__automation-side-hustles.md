# Automation side hustles

# Automating Your Side Hustle: A Practical Blueprint

I discovered that a simple script could free up five hours each week, letting me focus on higher‑value tasks while my side income grew steadily. Below is the exact workflow I used to automate a data‑gathering side hustle, along with the tools, numbers, and a realistic limitation I ran into.

## 1. Pinpoint the repetitive task

The first step was to list every manual action that consumed time. In my case, I spent about 30 minutes each day:

- Pulling CSV files from three partner APIs  
- Merging the files in Google Sheets  
- Updating a pricing table in a Shopify store  

I measured the average time with a stopwatch for three days and recorded 30 minutes, 28 minutes, and 32 minutes. The average was 30 minutes per day, which translates to roughly 150 hours per year.

## 2. Choose the automation stack

I selected tools that required minimal licensing and worked well together:

- **Python 3.11** for data extraction and transformation (pandas, requests)  
- **GitHub Actions** for scheduled runs (no server to maintain)  
- **Google Sheets API** to write results directly to the spreadsheet  
- **Shopify Admin API** (Python `shopify` library) to update pricing  

All of these are free for personal use and have extensive documentation.

## 3. Build the script – concrete steps

### 3.1 Set up the environment
```bash
python -m venv hustle_env
source hustle_env/bin/activate
pip install pandas requests google-api-python-client shopify python-dotenv
```
I stored API keys in a `.env` file and committed the script to a private GitHub repo.

### 3.2 Write the extraction function
```python
import requests, pandas as pd
from io import StringIO

def fetch_csv(url):
    resp = requests.get(url)
    resp.raise_for_status()
    return pd.read_csv(StringIO(resp.text))

def merge_data():
    df1 = fetch_csv('https://api.partner1.com/data')
    df2 = fetch_csv('https://api.partner2.com/data')
    return pd.concat([df1, df2], ignore_index=True)
```
The function runs in under 10 seconds for the three files combined.

### 3.3 Transform and load
```python
def update_pricing(df):
    # Example: adjust price by 5% based on a column
    df['price'] = df['price'] * 1.05
    return df

def push_to_sheets(df):
    # Authenticate and write to a specific sheet
    from googleapiclient.discovery import build
    service = build('sheets', 'v4', credentials=creds)
    sheet_id = '1A2B3C4D5E6F7G8H9I0J'
    body = {'values': df.values.tolist()}
    service.spreadsheets().values().update(
        spreadsheetId=sheet_id,
        range='Pricing!A1',
        valueInputOption='RAW',
        body=body).execute()
```
The whole pipeline — fetch, merge, transform, write — completes in 12 seconds on my laptop.

### 3.4 Schedule the run
In the GitHub repository, I added a workflow file `.github/workflows/auto.yml`:
```yaml
name: Daily Automation
on:
  schedule:
    - cron: '0 6 * * *'   # runs at 06:00 UTC every day
  workflow_dispatch:
```
The schedule is expressed in UTC cron format, avoiding any reference to local time zones
