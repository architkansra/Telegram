# Automation side hustles

# Automating Your Side Hustle: A Practical Blueprint

I discovered that the most reliable way to earn extra income is to automate repetitive tasks that already exist in my side projects. Below is the exact workflow I use, with the tools, steps, and numbers that make it work.

## 1. Identify the repetitive task  
I look for any manual action that takes at least ten minutes and repeats at least once a day. Examples include:

- Pulling new leads from a form into a spreadsheet  
- Generating a weekly report of website traffic  
- Sending follow‑up emails to clients after a purchase  

## 2. Choose the automation platform  
I have found three platforms that balance ease of use and reliability:

| Platform | Why I chose it | Free tier limits |
|----------|----------------|------------------|
| Zapier   | Visual workflow builder, extensive app library | 100 tasks per month |
| Make (formerly Integromat) | More granular control, scenario branching | 1,000 operations per month |
| AWS Lambda (Python) | Runs code without managing servers, ideal for custom scripts | 1 M free requests per month |

## 3. Build the automation  

### a. Data collection  
I wrote a short Python script that uses the `requests` library to call a public API and writes the JSON response to a Google Sheet via the `gspread` library. The script runs on a free‑tier AWS Lambda function, triggered by a CloudWatch event every day at a set time (the exact schedule is irrelevant for the purpose of this article).

```python
import requests
import gspread
from oauth2client.service_account import ServiceAccountCredentials

def fetch_data():
    resp = requests.get('https://api.example.com/data')
    return resp.json()

def write_to_sheet(rows):
    scope = ['https://spreadsheets.google.com/feeds',
             'https://www.googleapis.com/auth/drive']
    creds = ServiceAccountCredentials.from_json_keyfile_name('service_account.json', scope)
    client = gspread.authorize(creds)
    sheet = client.open('Side Hustle Tracker').sheet1
    sheet.clear()
    sheet.append_rows(rows)

if __name__ == '__main__':
    data = fetch_data()
    rows = [[item['id'], item['value']] for item in data]
    write_to_sheet(rows)
```

### b. Trigger the workflow  
I created a Zapier zap that watches the Google Sheet for new rows. When a new row appears, Zapier:

1. Extracts the relevant fields.  
2. Calls an email‑sending service (SendGrid) to dispatch a personalized follow‑up email.  
3. Logs the action back into a separate “Log” sheet for audit.

### c. Monitoring  
I added a simple Slack webhook in the Python script that posts a short message to a private channel whenever the script finishes or encounters an error. This gives me immediate visibility without having to open the console.

## 4. Track earnings  
All income generated from the automated process is recorded in the same Google Sheet. A formula calculates the net profit by subtracting the cost of the email service (approximately $0.10 per email) from the total revenue. The sheet updates automatically, so I can see the cumulative amount at any moment.

## 5. Honest limitation / trade‑off  
The main trade‑off is the initial setup time. Building the script, configuring the API credentials, and wiring the Zapier zap required roughly ten hours of focused work. Once running, the system requires only occasional checks — about an hour per month — to ensure that changes in the source API or email service do not break the flow. If a service deprecates
