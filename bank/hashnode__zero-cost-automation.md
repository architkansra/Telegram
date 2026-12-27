# Zero-cost automation

# Zero‑Cost Automation

I built a zero‑cost automation pipeline that handles three repetitive tasks for my small business. Below is the exact setup, the tools I used, and the one trade‑off I accept.

## 1. Identify the repetitive tasks  
I listed the chores that take more than 10 minutes each day:

- Pull the latest sales numbers from a Google Sheet and write them to a CSV file.  
- Send a daily summary email to my team.  
- Sync new photos from my phone to a Dropbox folder.

## 2. Choose a free automation platform  
I used **GitHub Actions** for the scripted steps and **IFTTT** for the web‑service triggers. Both are free for personal use and require no credit card.

- **GitHub Actions**: I created a public repository to host the workflow files. The free tier gives 2,000 minutes of execution time per month and unlimited public workflow runs.  
- **IFTTT**: I linked my Google Sheet, Gmail, and Dropbox accounts. The free plan allows 5 applets, each with up to 3 actions.

## 3. Write the Python script  
I wrote a single script called `daily_sync.py`. It does the following:

1. Reads the Google Sheet using the `gspread` library (service‑account key stored as a secret).  
2. Converts the sheet data to a CSV string.  
3. Writes the CSV to the local `output/` directory.  
4. Sends an email via Gmail’s SMTP server, attaching the CSV.  
5. Calls the Dropbox API to upload the CSV file.

The script runs in under 30 seconds on a standard GitHub runner.

```python
import gspread
import csv
import smtplib
import dropbox
from email.message import EmailMessage

# Authenticate
gc = gspread.service_account(filename="service_account.json")
sh = gc.open_by_key("YOUR_SHEET_ID")
worksheet = sh.get_worksheet(0)

# Pull data
rows = worksheet.get_all_records()
with open("output/sales.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

# Email
msg = EmailMessage()
msg["Subject"] = "Daily Sales Summary"
msg["From"] = "you@example.com"
msg["To"] = "team@example.com"
msg.set_content("Attached is the latest sales CSV.")
with open("output/sales.csv", "rb") as f:
    msg.add_attachment(f.read(), maintype="text", subtype="csv", filename="sales.csv")
with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login("you@example.com", "YOUR_APP_PASSWORD")
    server.send_message(msg)

# Dropbox upload
dbx = dropbox.Dropbox("YOUR_ACCESS_TOKEN")
with open("output/sales.csv", "rb") as f:
    dbx.files_upload(f.read(), "/Automation/sales.csv", mode=dropbox.DropboxMode.overwrite)
```

## 4. Set up the GitHub Actions workflow  
I added a file `.github/workflows/daily.yml` with a manual trigger:

```yaml
name: Daily Sync

on:
  workflow_dispatch:

jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: "3.11"
      - name: Install dependencies
        run
