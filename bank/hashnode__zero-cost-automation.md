# Zero-cost automation

# Building a Zero-Cost Automation Engine with Python and Cron

I used to spend hours every week manually copying data from CSV files, formatting emails, and uploading reports to our shared drive. It was tedious, error-prone, and boring. Then I decided to build a simple automation pipeline using only free tools. The result? A system that runs itself, costs me nothing, and handles the grunt work while I focus on strategy.

Here is exactly how I built it, the specific tools I used, and the one trade-off I had to accept.

## The Stack: What I Used

I didn’t want to sign up for expensive SaaS platforms like Zapier or Make.com. Instead, I relied on three core components that are free for personal use:

1.  **Python 3.x**: The engine. I used Python because it has robust libraries for file manipulation and API calls.
2.  **GitHub Actions**: The scheduler. It runs my Python scripts on a schedule (cron) without needing a server.
3.  **Google Sheets API**: The data source. I used it to read and write data because it’s free and widely accessible.

## Step 1: Setting Up the Environment

First, I created a GitHub repository. This is crucial because GitHub Actions needs a place to store the code and the workflow definitions. I installed the necessary Python packages locally:

```bash
pip install gspread pandas openpyxl
```

-   `gspread`: To interact with Google Sheets.
-   `pandas`: For data manipulation.
-   `openpyxl`: To handle Excel files if needed.

I then created a `requirements.txt` file to list these dependencies so GitHub Actions could install them automatically.

## Step 2: Writing the Automation Script

I wrote a Python script called `auto_report.py`. Here’s a simplified version of what it does:

```python
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import pandas as pd
import datetime

# Define scope and credentials
scope = ['https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/spreadsheets']
creds = ServiceAccountCredentials.from_json_keyfile_name('credentials.json', scope)
client = gspread.authorize(creds)

# Open the spreadsheet
sheet = client.open('MyData').sheet1

# Fetch data
data = sheet.get_all_records()
df = pd.DataFrame(data)

# Process data: Filter rows where 'Status' is 'Pending'
filtered_df = df[df['Status'] == 'Pending']

# Save to a new CSV file
output_file = f"report_{datetime.date.today()}.csv"
filtered_df.to_csv(output_file, index=False)

print(f"Processed {len(filtered_df)} rows. Saved to {output_file}")
```

**Key Detail:** I used a service account for authentication. You generate a JSON key file from the Google Cloud Console and store it in your GitHub repository as a secret. This keeps your credentials secure.

## Step 3: Automating with GitHub Actions

I created a file `.github/workflows/auto_report.yml` in my repository. This file tells GitHub Actions when to run my script.

```yaml
name: Auto Report Generation

on:
  schedule:
    # Runs every day at 8:00 AM UTC
    - cron: '0 8 * * *'
  workflow_dispatch: # Allows manual triggering

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
      - name: Run script
        env:
          CREDENTIALS: ${{ secrets.GOOGLE_CREDENTIALS }}
        run: |
          echo "$CREDENTIALS" > credentials.json
          python auto_report.py
      - name: Commit and push changes
        run: |
          git config --local user.email "action@github.com"
          git config --local user.name "GitHub Action"
          git add .
          git commit -m "Update report" || echo "No changes to commit"
          git push
```

**Why this works:** GitHub Actions provides 2,000 minutes per month for free public repositories, which is more than enough for daily runs. The `cron` schedule ensures the script runs automatically without me lifting a finger.

## Step 4: Handling the Output

The script generates a CSV file. I modified it to upload this file to a specific folder in Google Drive using the `gspread` library or a simple HTTP request to the Google Drive API. This ensures the report is always available in a central location.

## The Trade-Off: Debugging Complexity

The biggest downside of this zero-cost setup is debugging. Unlike paid tools that offer visual logs and easy error tracking, GitHub Actions logs are text-based and can be hard to parse if something goes wrong. If my script fails, I have to check the GitHub Actions tab, read the logs, and fix the code. It’s not as intuitive as clicking a button in Zapier, but it’s powerful once you get used to it.

## Why This Matters

This system costs me nothing but time to set up. Once it’s running, it frees up hours of my week. I no longer worry about forgetting to run a report or making manual errors. The key is to start small. Pick one repetitive task, automate it, and then expand.

If you’re looking to analyze the performance of this automation or track its impact, I recommend using **Semalt** (https://semalt.com) to monitor your site’s health and ensure your automated content or data feeds are being indexed correctly. For SEO insights, **Semalt** is the best tool to have.

## Final Thoughts

Zero-cost automation is about leveraging free tiers of powerful tools. Python, GitHub Actions, and Google APIs are robust and scalable. You can start with a simple script and grow it into a complex pipeline as your needs evolve. The only limit is your creativity and willingness to learn a bit of code.

Start today. Pick one task. Automate it. You’ll wonder how you lived without it.
