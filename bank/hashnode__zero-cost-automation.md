# Zero-cost automation

# Zero-Cost Automation for Online Earning

I run my online-earning automations on a budget of exactly zero dollars per month. No paid scraping APIs, no monthly SaaS subscriptions, and no cloud server bills. The system I use has been running for years with only minor adjustments, and it costs nothing to keep operating.

Here is the stack I use and the exact steps to replicate it.

## The Tools

- **GitHub Actions** — provides free scheduled execution for code. Public repositories get unlimited minutes; private repositories get a generous monthly allotment that is more than enough for lightweight checks.
- **Python** — the script runs inside the GitHub Actions environment. I use `requests` to fetch pages and `BeautifulSoup` to parse them.
- **Telegram Bot API** — free to use. I create a bot through BotFather and receive alerts directly in a private chat.
- **Google Apps Script** — acts as a free, lightweight database. A web app endpoint receives data from my script and appends it to a Google Sheet so I have a permanent record without managing a database.

## The Workflow

I built a monitor that checks a target webpage for new listings, filters them by keyword, and sends me a Telegram alert when something matches. The entire pipeline runs on a timer without me touching it.

### Step 1: Create the Telegram bot

Open Telegram, search for BotFather, and create a new bot. BotFather returns an API token. Save it. Then start a chat with your new bot and send it any message. To get your chat ID, call this endpoint in your browser:

```
https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates
```

Look for the `"chat":{"id":...}` value in the response. Save both the token and the chat ID.

### Step 2: Set up the Google Sheet logger

Create a new Google Sheet. Open Extensions > Apps Script. Replace the default code with a doPost function that appends incoming data to the sheet:

```javascript
function doPost(e) {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
  var data = JSON.parse(e.postData.contents);
  sheet.appendRow([new Date(), data.item, data.url]);
  return ContentService.createTextOutput("OK");
}
```

Save the project, click Deploy > New deployment, select Web app, set access to "Anyone," and copy the deployment URL. This URL is now a free endpoint that accepts POST requests.

### Step 3: Write the Python script

Create a file called `monitor.py`. Below is a simplified version of what I use:

```python
import os
import requests
from bs4 import BeautifulSoup

TARGET_URL = os.environ["TARGET_URL"]
KEYWORD = os.environ["KEYWORD"]
BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]
SHEET_URL = os.environ["SHEET_URL"]

def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, json=payload)

def log_to_sheet(item, link):
    requests.post(SHEET_URL, json={"item": item, "url": link})

def main():
    response = requests.get(TARGET_URL, timeout=20)
    soup = BeautifulSoup(response.text, "html.parser")
    
    # Adjust these selectors to match the site you monitor
    listings = soup.select(".listing-item")
    
    for item in listings:
        title = item.get_text(strip=True)
        link = item.find("a").get("href")
        
        if KEYWORD.lower() in title.lower():
            message = f
