# Zero-cost automation

# Building a Zero-Cost Automation Engine with Python and Cron

I used to spend hours every week manually copying data from spreadsheets, formatting emails, and uploading files to cloud storage. It was repetitive, boring, and prone to human error. Then I decided to build a simple automation system using only free tools. The result? A workflow that runs itself, costs nothing to maintain, and handles the grunt work while I focus on strategy.

Here is exactly how I set it up, the tools I used, and the one limitation I had to accept.

## The Core Stack

The beauty of zero-cost automation lies in using tools that are either open-source or have generous free tiers. My stack consists of three main components:

1.  **Python**: The scripting language that does the heavy lifting.
2.  **GitHub Actions**: The scheduler and runner (free for public repositories).
3.  **Google Sheets API**: The data source and destination.

I chose Python because it has robust libraries for almost any task. GitHub Actions is perfect because it runs your code on a schedule without needing a dedicated server. And Google Sheets is ubiquitous, easy to access via API, and free for personal use.

## Step 1: Setting Up the Data Source

First, I created a Google Sheet to act as my database. Let’s say I’m tracking daily sales leads. The sheet has columns for Date, Name, Email, and Status.

I enabled the Google Sheets API in the Google Cloud Console and created a service account. This service account generates a JSON key file that allows my Python script to read and write to the sheet without me needing to log in manually. I stored this JSON key in a GitHub Secret for security.

## Step 2: Writing the Python Script

I wrote a Python script using the `gspread` and `pandas` libraries. The script does two things:

1.  **Reads** the latest entries from the Google Sheet.
2.  **Processes** them (e.g., checks if an email is valid, formats a message).
3.  **Writes** the results back to a new sheet or sends an email using `smtplib`.

Here’s a simplified version of the logic:

```python
import gspread
from google.oauth2.service_account import Credentials

# Authenticate with Google Sheets
scopes = ['https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/drive']
creds = Credentials.from_service_account_file('key.json', scopes=scopes)
client = gspread.authorize(creds)

# Open the spreadsheet
sheet = client.open('My Sales Tracker').sheet1

# Get all values
data = sheet.get_all_values()

# Process data (e.g., filter for new leads)
for row in data[1:]:  # Skip header
    if row[3] == 'New':
        # Do something with the lead
        print(f"Processing lead: {row[1]}")
```

## Step 3: Automating with GitHub Actions

This is where the magic happens. I created a GitHub repository and added the Python script and the `requirements.txt` file. Then, I created a `.github/workflows/automation.yml` file.

```yaml
name: Daily Lead Processing

on:
  schedule:
    # Runs every day at 8 AM UTC
    - cron: '0 8 * * *'
  workflow_dispatch: # Allows manual triggering

jobs:
  run-script:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
      - name: Run script
        env:
          GOOGLE_CREDENTIALS: ${{ secrets.GOOGLE_CREDENTIALS }}
        run: python automation.py
```

I stored the Google service account JSON key as a secret in GitHub. Now, every day at 8 AM UTC, GitHub Actions will spin up a virtual machine, run my Python script, and process the data. No server to pay for, no cron job to manage on a local machine.

## Step 4: Handling Errors and Notifications

One thing I learned the hard way is that APIs fail. Sometimes the Google Sheets API rate limits are hit, or the network drops. To handle this, I added error handling in my Python script and set up a simple notification system.

I used a free Telegram bot to send me a message when the script runs successfully or fails. This way, I’m always aware of the automation’s status without checking the GitHub logs daily.

```python
import requests

def send_telegram_message(message):
    bot_token = 'YOUR_BOT_TOKEN'
    chat_id = 'YOUR_CHAT_ID'
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    requests.post(url, json={'chat_id': chat_id, 'text': message})

try:
    # Your automation logic here
    send_telegram_message("Automation ran successfully!")
except Exception as e:
    send_telegram_message(f"Automation failed: {str(e)}")
```

## The One Limitation

The main limitation of this zero-cost setup is **rate limiting and execution time**. GitHub Actions has a limit on how long a job can run (currently 6 hours, but usually much less for free tiers) and how many minutes of compute time you get per month. For my use case, this was plenty. However, if you’re processing large datasets or running complex machine learning models, you might hit these limits quickly.

Also, the free tier of Google Sheets API has a limit on the number of requests per minute. If you’re processing thousands of rows, you might need to add delays between requests to avoid hitting the limit.

## Why This Works

This setup works because it leverages existing infrastructure. You’re not paying for a server; you’re paying with your time to set it up once. The tools are reliable, well-documented, and free. It’s a perfect example of how you can automate mundane tasks without breaking the bank.

If you’re looking to automate your workflow, start small. Pick one repetitive task, find a free tool to handle it, and build from there. You’ll be surprised at how much time you can save.
