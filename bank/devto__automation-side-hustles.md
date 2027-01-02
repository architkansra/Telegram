# Automation side hustles

# Automation Side Hustles

I have turned repetitive digital tasks into a steady side income by building small automated services. Below is the workflow I follow, the tools I use, the numbers I see, and the trade‑off I manage.

## Identify a repeatable task  
The first step is to find a manual process that takes at least 30 minutes per day and involves data movement, notifications, or simple web interactions. Examples include:

- Pulling daily sales numbers from a CSV and updating a Google Sheet.  
- Sending follow‑up emails to new leads from a form.  
- Posting a short social media update using a content calendar.  

## Choose the right toolset  
I match the task to a platform that balances ease of use and control:

| Task type | Preferred tool | Why |
|-----------|----------------|-----|
| Data extraction & transformation | Python (pandas, schedule) + Google Sheets API | Full control, can handle large datasets |
| No‑code workflow automation | Make (formerly Integromat) | Visual builder, many integrations, free tier sufficient |
| Web interaction (login, scraping) | Python + Selenium or Playwright | Handles dynamic pages, can be scheduled |
| Email follow‑ups | Gmail API + Python script or Zapier Email step | Direct integration, reliable delivery |

## Build the automation (step‑by‑step)  

1. **Define the trigger** – schedule a cron‑like job (e.g., every 6 hours) or watch a folder for new files.  
2. **Write the script** – I start with a Python file that imports the needed libraries, reads the source data, performs the transformation, and writes the result to the target location. Example snippet:  

```python
import pandas as pd
import schedule
import time
from googleapiclient.discovery import build

def update_sheet():
    df = pd.read_csv('sales_raw.csv')
    df['total'] = df['quantity'] * df['price']
    service = build('sheets', 'v4', credentials=creds)
    request = service.spreadsheets().values().update(
        spreadsheetId='1A2B3C4D5E6F7G8H9I0J',
        range='Data!A2:C',
        valueInputOption='RAW',
        body={'values': df[['date','quantity','price','total']].values.tolist()}
    )
    request.execute()

schedule.every(6).hours.do(update_sheet)
while True:
    schedule.run_pending()
    time.sleep(30)
```

3. **Test in a sandbox** – run the script manually with a small dataset, verify the output, and handle errors with try/except blocks.  
4. **Deploy** – host the script on a low‑cost VPS (e.g., DigitalOcean droplet $5/month) or use a serverless option (AWS Lambda free tier). Set up a simple systemd service or a cron job to keep it alive.  
5. **Monitor** – add a Slack webhook or email alert that fires when the script fails, so I can intervene before a client notices.

## Pricing and client acquisition  
I charge a flat monthly fee based on the volume of data or number of contacts processed. Typical rates:

- **Data sync**: $25 per month for up to 10 k rows, $50 for 25 k rows.  
- **Email follow‑up automation**: $30 per month for 500 leads, $60 for 1 k leads.  

I acquire clients through:

- Posting a short case study on a niche forum (e.g., a marketing subreddit) with screenshots of the workflow
