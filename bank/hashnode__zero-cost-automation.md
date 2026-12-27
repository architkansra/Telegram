# Zero-cost automation

# Zero-Cost Automation: Building a Self-Running Business Without Spending a Dime

I used to think that automation required a monthly subscription to Zapier or Make, or at least a small budget for a VPS to run a cron job. I was wrong. You can build a robust, self-running system that handles lead capture, content distribution, and basic customer communication without spending a single cent on software.

The key isn’t finding a cheaper tool; it’s stitching together free-tier APIs and open-source logic. Here is exactly how I built my automated workflow, the specific tools I use, and the one trade-off you have to accept.

## The Core Stack

My automation relies on three free pillars: **GitHub Actions** for logic, **Google Sheets** as the database, and **Telegram** for notification. All three have generous free tiers that are sufficient for small-to-medium volume automation.

### 1. The Trigger: GitHub Actions
I use GitHub Actions not just for code deployment, but as a scheduler. It runs a Python script on a schedule (e.g., every 6 hours) or when a specific event occurs. Since I already use GitHub for version control, this incurs no extra cost.

### 2. The Database: Google Sheets
Instead of paying for a database, I use a Google Sheet. It’s accessible via API, easy to read, and free. I structure it with columns for `Lead Name`, `Email`, `Source`, and `Status`.

### 3. The Output: Telegram Bot
I create a free Telegram bot using BotFather. It sends me a message whenever a new lead comes in, or when a task is completed. This is my "alert system."

## Step-by-Step Implementation

### Step 1: Set Up the Google Sheet and API
1. Create a new Google Sheet.
2. Go to **Extensions > Apps Script**.
3. Enable the **Google Sheets API** in the Google Cloud Console.
4. Create a service account and download the JSON key file.
5. Share the Google Sheet with the service account email address.

### Step 2: Write the Python Script
I write a simple Python script that does the following:
1. Connects to the Google Sheets API using the service account credentials.
2. Checks for new rows in the sheet.
3. If new rows are found, it formats a message and sends it to the Telegram bot via the Telegram Bot API.

Here’s a simplified version of the script:

```python
import gspread
from telegram import Bot

# Initialize Google Sheets client
gc = gspread.service_account(filename='path/to/your/credentials.json')
sh = gc.open_by_key('your_sheet_id')
worksheet = sh.sheet1

# Initialize Telegram bot
bot = Bot(token='your_telegram_bot_token')

# Get all rows from the sheet
rows = worksheet.get_all_records()

# Loop through rows and send notifications
for row in rows:
    if row.get('Status') != 'Notified':
        message = f"New Lead: {row['Name']} from {row['Source']}"
        bot.send_message(chat_id='your_chat_id', text=message)
        # Update status to 'Notified'
        worksheet.update_cell(row['Row Number'], 4, 'Notified')
```

### Step 3: Configure GitHub Actions
Create a `.github/workflows/automation.yml` file in your repository:

```yaml
name: Lead Automation

on:
  schedule:
    - cron: '0 */6 * * *' # Runs every 6 hours
  workflow_dispatch: # Allows manual trigger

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
          pip install gspread python-telegram-bot
      - name: Run automation script
        env:
          GOOGLE_CREDENTIALS: ${{ secrets.GOOGLE_CREDENTIALS }}
          TELEGRAM_TOKEN: ${{ secrets.TELEGRAM_TOKEN }}
        run: python automation.py
```

## The Trade-Off: Manual Maintenance

The biggest limitation of this zero-cost approach is that you are responsible for maintaining the connections. If Google changes its API, or if your GitHub Actions quota is exceeded, you need to step in and fix it. There is no customer support to call. You are the support team.

## Why This Works

This system is resilient because it uses widely adopted, stable APIs. It’s not reliant on a single vendor’s ecosystem. If Google Sheets goes down, you can switch to a CSV file in GitHub, and the logic remains the same.

## Conclusion

You don’t need to pay for automation to start. By leveraging GitHub Actions, Google Sheets, and Telegram, you can build a powerful, self-running system that scales with your effort, not your budget. The only cost is your time to set it up and maintain it.

Start small. Automate one task. Then another. Soon, you’ll have a fully automated workflow that runs while you sleep.
