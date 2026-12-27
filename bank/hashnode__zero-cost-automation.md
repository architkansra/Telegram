# Zero-cost automation

# Zero‑Cost Automation: My Hands‑On Guide

I built a zero‑cost automation system that moves data, sends alerts, and syncs files without spending a cent. Below is the exact setup I used, the tools I chose, and the concrete steps I followed.

## Tools and Services I Use

- **GitHub Actions (free tier)** – runs a Python script on a schedule.  
- **Google Apps Script (free)** – creates a webhook that posts to a Telegram bot.  
- **IFTTT (free plan)** – connects a Google Sheet to a Discord channel.  
- **Telegram Bot API** – receives the posted message and forwards it.  
- **Python 3.11** – the language for the core script.  
- **cron syntax** – defines the execution rhythm inside GitHub Actions.  

## Step‑by‑Step Implementation

1. **Create a GitHub repository** that contains a single file called `automation.py`.  
2. **Write the script** (≈ 45 lines) that:  
   - Reads the latest row from a Google Sheet (via the Google Sheets API).  
   - Formats a short message.  
   - Sends the message to a Telegram chat using the Bot API.  
3. **Set up a Telegram bot**:  
   - Talk to @BotFather, create a new bot, and copy the token.  
   - Note the chat ID where you want the messages to appear.  
4. **Add the script to the repo** and commit.  
5. **Configure a GitHub Actions workflow** (`.github/workflows/auto.yml`) with the following content:  

   ```yaml
   name: Daily Automation
   on:
     schedule:
       - cron: '0 6 * * *'
   jobs:
     run:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v3
         - name: Set up Python
           uses: actions/setup-python@v4
           with:
             python-version: '3.11'
         - name: Install dependencies
           run: pip install requests
         - name: Run automation script
           env:
             TELEGRAM_TOKEN: ${{ secrets.TELEGRAM_TOKEN }}
             CHAT_ID: ${{ secrets.CHAT_ID }}
           run: python automation.py
   ```

   - The `cron` entry triggers the job once every day at 06:00 UTC.  
   - The token and chat ID are stored as repository secrets, so no credentials appear in the code.  

6. **Create a Google Sheet** with a single column titled “Data”.  
   - Populate it manually or via other free tools (e.g., a simple form).  
7. **Add a Google Apps Script** that runs on a simple trigger:  

   ```javascript
   function postToTelegram() {
     var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Sheet1');
     var row = sheet.getRange('A2').getValue(); // assumes the latest entry is in row 2
     var message = 'New entry: ' + row;
     var url = 'https://api.telegram.org/bot' + TELEGRAM_TOKEN + '/sendMessage';
     var payload = {
       chat_id: CHAT_ID,
       text: message
     };
     UrlFetchApp.fetch(url, {
       method: 'post',
       payload: payload
     });
   }
   ```

   - Save the script, enable the “On open” trigger, and grant the required permissions.  
   - The script writes the new row’s value to the same Google Sheet, which the Python script reads each day.
