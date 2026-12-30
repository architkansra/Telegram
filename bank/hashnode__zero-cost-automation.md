# Zero-cost automation

# Zero‑Cost Automation: Build Your Own Workflow Without Paying a Cent

I built a fully automated pipeline that runs on free services, moves data between platforms, and requires no subscription fees. Below is the exact setup I used, with concrete tools, numbers, and steps that you can replicate.

## 1. Capture new form responses in Google Sheets  
- Create a Google Form and link it to a new Google Sheet.  
- In the Sheet, open **Extensions → Apps Script**.  
- Add the following function:

```javascript
function onEdit(e) {
  const sheet = e.range.getSheet();
  if (sheet.getName() === "Form Responses 1") {
    const row = e.range.getRow();
    const values = sheet.getRange(row, 1, 1, sheet.getLastColumn()).getValues()[0];
    const payload = JSON.stringify({ name: values[1], email: values[2] });
    const options = {
      method: "post",
      contentType: "application/json",
      payload: payload,
      muteHttpExceptions: true
    };
    UrlFetchApp.fetch("https://maker.ifttt.com/trigger/new_form_response/with/key/YOUR_IFTTT_KEY", options);
  }
}
```

- Save and **run → Deploy as web app** (set “Execute the app as: Me” and “Who has access: Anyone”).  
- The script fires automatically on each edit, sending a JSON payload to an IFTTT webhook.

## 2. Forward the data to a free messaging channel  
- Sign up for a free IFTTT account.  
- Create a new **Applet**:  
  - **If This** → “Webhooks” → “Receive a web request” → event name “new_form_response”.  
  - **Then That** → “Slack” → “Send a message”.  
- Paste your Slack webhook URL (free) into the Slack action.  
- Each form submission now appears instantly in a Slack channel.

## 3. Schedule a daily cleanup script on a free cloud host  
- Open a free Replit account and start a new **Python** repl.  
- Add the `requests` library (free).  
- Write a script that runs once per day to archive old rows:

```python
import requests, time

def archive():
    # Example: move rows older than 30 days to an "Archive" sheet
    # (replace with your own logic)
    pass

if __name__ == "__main__":
    while True:
        archive()
        time.sleep(86400)  # 24 hours
```

- Click **Settings → Export as ZIP**, then enable the **“Always On”** option (free tier allows a single always‑on process).  
- The script stays alive and runs the `archive` function each day without any cost.

## 4. Optional: Scrape a public data page on a schedule  
- Use **GitHub Actions** (free minutes) to run a Python script nightly:  

```yaml
name: Daily Scrape
on:
  schedule:
    - cron: '0 6 * * *'   # runs at 06:00 UTC every day
jobs:
  scrape:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.9'
      - name: Install deps
        run: pip install requests beautifulsoup4
      - name: Run scraper
        run: python scrape.py
```

- The script pulls the latest numbers from a public table, stores
