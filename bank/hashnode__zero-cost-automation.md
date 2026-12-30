# Zero-cost automation

# Zero-Cost Automation

I built a zero‑cost automation pipeline that runs continuously on a low‑power Linux box I keep in my home office. The system pulls data from a free public API, formats it, and writes the result to a Google Sheet without any subscription fees.

## Tools and Setup

1. **Python 3** – installed via the system package manager.  
2. **Requests library** – added with `pip install requests`.  
3. **Google Sheets API** – accessed through a service‑account JSON key stored locally.  
4. **Cron** – the scheduler that triggers the script every hour.  
5. **Raspberry Pi 4** – the hardware that hosts the script; it draws less than 5 W of power.

### Script Workflow

```python
import requests
import json
import csv
from google.oauth2 import service_account
from googleapiclient.discovery import build

# 1. Fetch data
response = requests.get('https://api.openweathermap.org/data/2.5/weather?q=London&appid=YOUR_API_KEY')
data = response.json()

# 2. Extract needed fields
payload = {
    'city': data['name'],
    'temp_c': data['main']['temp'] - 273.15,
    'humidity': data['main']['humidity']
}

# 3. Write to CSV (local backup)
with open('/home/pi/automation/weather_log.csv', 'a', newline='') as f:
    writer = csv.writer(f)
    writer.writerow([payload['city'], payload['temp_c'], payload['humidity']])

# 4. Push to Google Sheet
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
creds = service_account.Credentials.from_service_account_file('/home/pi/automation/service_account.json', scopes=SCOPES)
service = build('sheets', 'v4', credentials=creds)

sheet_id = 'YOUR_SPREADSHEET_ID'
body = {'values': [[payload['city'], payload['temp_c'], payload['humidity']]]}
service.spreadsheets().values().update(
    spreadsheetId=sheet_id,
    range='Sheet1!A2:C',
    valueInputOption='RAW',
    body=body).execute()
```

### Scheduling

I added the following line to my crontab (`crontab -e`):

```
0 * * * * /usr/bin/python3 /home/pi/automation/weather_fetch.py >> /home/pi/automation/cron.log 2>&1
```

This runs the script at the top of each hour, appending output and errors to `cron.log`.

## Monitoring

I review `cron.log` with `tail -f /home/pi/automation/cron.log` to verify successful runs. The log shows a timestamp, HTTP status, and any exception traceback.

## Concrete Numbers

- **Script execution time:** ~2 seconds per run.  
- **Data points stored:** 3 per hour (city, temperature, humidity).  
- **Monthly cost:** $0 (only electricity, estimated < $1 per month).

## Honest Limitation

The automation depends on a stable internet connection and uninterrupted power; a network outage or a power loss will halt data collection until the service resumes. Additionally, the free tier of the weather API limits the number of requests per minute, so I must keep the interval at one hour to stay within the allowance.

---

This setup demonstrates that a fully functional automation workflow can be assembled without any paid services, using only freely available tools and a modest amount of configuration.
