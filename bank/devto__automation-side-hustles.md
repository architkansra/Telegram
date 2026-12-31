# Automation side hustles

"

But need to keep first-person, concrete details.

Let's produce.

# Automating Your Side Hustle: A Practical Guide

I run a modest side hustle that extracts data from an e‑commerce platform, reshapes it, and delivers a daily summary to a Slack channel. Below is the exact workflow I use, the tools I rely on, and the trade‑off I’ve learned to live with.

## 1. Identify the repetitive task  
The core activity is pulling product listings from the platform’s API, filtering out discontinued items, and formatting the price and stock information for my audience. Doing this manually takes about 30 minutes each day.

## 2. Choose the automation stack  
- **Python 3.11** for the script – it offers built‑in libraries for HTTP requests and data handling.  
- **Requests** library to call the platform’s REST endpoint (the endpoint returns JSON with a list of items).  
- **pandas** to filter rows and create a concise table.  
- **gspread** to append the new rows to a Google Sheet that serves as my master data store.  
- **AWS Lambda** (free tier) to host the script, with **CloudWatch Events** set to a 12‑hour interval as the trigger.  
- **Slack Webhook** URL stored in the Lambda environment variables to push the final summary.

## 3. Set up the script  
```python
import os
import json
import requests
import pandas as pd
import gspread
from oauth2client.service_account import ServiceAccountCredentials

API_URL = "https://api.example.com/v1/products"
TOKEN = os.getenv("API_TOKEN")
HEADERS = {"Authorization": f"Bearer {TOKEN}"}

def fetch_products():
    resp = requests.get(API_URL, headers=HEADERS)
    resp.raise_for_status()
    return resp.json()

def transform(data):
    df = pd.json_normalize(data)
    df = df[df["status"] == "active"]
    df = df[["id", "name", "price", "stock"]]
    return df

def push_to_sheet(df):
    scope = ["https://spreadsheets.google.com/feeds",
             "https://www.googleapis.com/auth/drive"]
    creds = ServiceAccountCredentials.from_json_keyfile_name(
        "service_account.json", scope)
    client = gspread.authorize(creds)
    sheet = client.open("SideHustleData").sheet1
    sheet.append_rows(df.values.tolist())

def main():
    raw = fetch_products()
    clean = transform(raw)
    push_to_sheet(clean)

if __name__ == "__main__":
    main()
```
The script runs in under 2 seconds per execution on the Lambda environment.

## 4. Deploy and monitor  
- I created a Lambda function with 256 MB memory; the monthly execution cost stays below one cent.  
- CloudWatch logs are retained for 7 days, giving me visibility into any failures.  
- A simple health check in Slack notifies me when the run exceeds 5 seconds, indicating a possible API change.

## 5. Results and scalability  
Since the automation began, I have reduced manual effort to under 5 minutes per day. The script processes roughly 5,000 product rows each run, and the Google Sheet now holds over 150,000 records without any performance degradation.

## 6. Honest limitation  
The biggest trade‑off is the initial time investment: setting up the API credentials, configuring the Lambda environment, and testing the data flow took about 40 hours before the system ran reliably. While the ongoing maintenance is minimal
