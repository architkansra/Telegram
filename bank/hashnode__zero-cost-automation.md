# Zero-cost automation

# Zero-Cost Automation: A Hands-On Guide

I have built a fully zero‑cost automation pipeline that handles a repetitive task for me without any recurring fees. The entire setup runs on tools that are freely available, and I can describe each step with concrete numbers and tools so you can replicate it exactly.

## Choose the right language and environment  
I use Python 3.11 because it is installed on virtually every Linux/macOS machine and has a tiny footprint. The script is less than 50 lines, so it can be edited directly in the terminal with `nano` or any lightweight editor.

## Define the task  
My task is to pull the latest headline from a public RSS feed and append it to a Google Sheet column. The RSS URL is static, and the sheet already exists, so no creation cost is involved.

## Write the script  
```python
import feedparser
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# RSS parsing
feed = feedparser.parse('https://rss.example.com/feed')
title = feed.entries[0].title

# Google Sheets auth
scope = ['https://spreadsheets.google.com/feeds',
         'https://www.googleapis.com/auth/drive']
creds = ServiceAccountCredentials.from_json_keyfile_name('service_account.json', scope)
client = gspread.authorize(creds)
sheet = client.open('AutomationLog').worksheet('Headlines')
sheet.append_row([title])
```
The script uses two free libraries: `feedparser` (installed via `pip install feedparser`) and `gspread` (installed via `pip install gspread`). The Google service‑account JSON file is obtained once from the Google Cloud console at no charge.

## Schedule the script  
On my Linux machine I add a crontab entry:

```
0 * * * * /usr/bin/python3 /home/user/automation/rss_to_sheet.py >> /home/user/automation/cron.log 2>&1
```

This runs the script at minute 0 of every hour, ensuring the headline is captured continuously. The cron daemon is part of the OS, so there is no extra cost.

## Triggering from a phone (optional)  
If I want to run the script manually when I’m away from my laptop, I expose a tiny HTTP endpoint using Flask:

```python
from flask import Flask, request
app = Flask(__name__)

@app.route('/run', methods=['POST'])
def run():
    # Re‑use the same logic as above
    ...

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
```

I can fire a POST request from the IFTTT app on my phone, which forwards the request to my home network via a free ngrok tunnel (the basic plan is unlimited for personal use). This adds flexibility without any subscription.

## One honest limitation  
The only trade‑off is that the script must keep a device powered on and connected to the internet to execute on schedule. If the laptop is shut down or loses network connectivity, the headline may not be recorded until the machine is back online. This means I have to accept a small reliability dip in exchange for zero monetary cost.

## Summary of concrete steps  
1. Install Python and `pip install feedparser gspread`.  
2. Create a Google service‑account JSON file and share the target sheet with the service‑account email.  
3. Write the Python script shown above and save it as `rss_to_sheet.py`.  
4. Add the cron line to run the script hourly.  
5. (Optional) Deploy the Flask endpoint and set up an IFTTT applet to trigger it remotely.  

All components are freely
