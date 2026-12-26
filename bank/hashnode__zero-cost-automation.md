# Zero-cost automation

# Zero-Cost Automation

I’ve built a handful of zero‑cost automations that run entirely on free services. Below is the exact setup I use, with the tools, steps, and the single trade‑off I’ve learned to live with.

## 1. Google Sheet → Email Notification

1. **Create a new Google Sheet** and add a header row (e.g., `Timestamp`, `Name`, `Message`).  
2. Open **Extensions → Apps Script**.  
3. Paste the following script:

```javascript
function onEdit(e) {
  const sheet = e.range.getSheet();
  if (sheet.getName() !== 'Sheet1') return; // only act on the first sheet
  const row = e.range.getRow();
  const name = sheet.getRange(row, 2).getValue();
  const message = sheet.getRange(row, 3).getValue();

  GmailApp.sendEmail('myemail@example.com',
    'New entry: ' + name,
    message);
}
```

4. Save the project and **click the clock icon** to add a trigger: choose `onEdit`, event type **From spreadsheet**, event **On edit**.  
5. The script runs automatically whenever a new row is added; no cost, no manual step.

**Tools:** Google Sheets, Google Apps Script, Gmail (free tier).  

**Limitation:** The free Gmail quota caps outbound messages, so I keep the volume low — only one notification per entry.

## 2. IFTTT → Discord Webhook

1. Sign up for **IFTTT** (free account).  
2. Create a new **Applet**:  
   - **If**: *Google Sheets* → *New row added in spreadsheet*.  
   - **Then**: *Discord* → *Send a message to a channel*.  
3. Paste the Discord webhook URL you obtain from the channel settings.  
4. Map the sheet columns to the message format (e.g., `{{Name}} says {{Message}}`).  

**Tools:** IFTTT, Discord webhook.  

**Trade‑off:** The free IFTTT plan limits you to three active applets. I combine several triggers into a single applet to stay within that limit, which reduces flexibility but keeps everything cost‑free.

## 3. GitHub Actions → CSV Export

1. Fork a public repository that provides a JSON API (e.g., a weather feed).  
2. Add a new file `.github/workflows/export.yml` with this content:

```yaml
name: Export Data
on:
  schedule:
    - cron: '0 0 * * *'   # runs once daily
jobs:
  export:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: pip install requests
      - name: Run script
        run: python fetch_and_save.py
      - name: Upload artifact
        uses: actions/upload-artifact@v3
        with:
          name: csv-export
          path: data.csv
```

3. `fetch_and_save.py` contains:

```python
import requests, csv, os

url = "https://api.publicservice.com/v1/data"
resp = requests.get(url)
data = resp.json()

with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "value", "timestamp"])
    for item in data["items"]:
        writer.writerow([item["id"], item["value"], item["timestamp"]])

#
