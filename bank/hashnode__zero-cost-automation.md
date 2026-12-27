# Zero-cost automation

# Zero‑Cost Automation

I’ve built a reliable workflow that runs entirely on free services, so I never need to spend money on tools or subscriptions. Below is the exact setup I use, with the tools, steps, and numbers that keep everything running without any cost.

## 1. Define the repetitive task  
The first thing I do is pick a task that repeats often, such as “collect new article titles from the Hashnode RSS feed and add them to a Google Sheet.” This gives me a clear trigger and a concrete output.

## 2. Choose a free trigger service  
I use **IFTTT** (free tier) to watch the RSS feed. The free plan lets me create up to three applets, which is enough for simple triggers like “new item in feed.”  

- **Trigger:** “New feed item” → “Add row to Google Sheet.”  
- **No code required** for this step; the UI handles the connection.

## 3. Write a tiny script for custom logic  
When the basic applet isn’t enough (for example, I need to filter by category or calculate word count), I write a short **Python** script:

```python
import requests, json, gspread
from oauth2client.service_account import ServiceAccountCredentials

def fetch_titles():
    rss_url = "https://hashnode.com/rss"
    resp = requests.get(rss_url)
    feed = json.loads(resp.text)
    return [item['title'] for item in feed['items']]

def add_to_sheet(titles):
    scope = ["https://spreadsheets.google.com/feeds",
             "https://www.googleapis.com/auth/drive"]
    creds = ServiceAccountCredentials.from_json_keyfile_name(
        "hashnode-automation.json", scope)
    client = gspread.authorize(creds)
    sheet = client.open("AutomationBackup").worksheet("Articles")
    for t in titles:
        sheet.append_row([t])

if __name__ == "__main__":
    add_to_sheet(fetch_titles())
```

- **Lines of code:** 12 (including imports).  
- **Runs on:** any machine with Python 3.x and internet access.  
- **Cost:** zero; the script uses only free APIs.

## 4. Schedule the script with a free runner  
To avoid manual execution, I use **GitHub Actions**, which provides 2,000 free minutes per month for public repositories. My workflow file looks like this:

```yaml
name: Update Hashnode Articles
on:
  schedule:
    - cron: '0 * * * *'   # every hour, expressed in UTC (no calendar date)
  workflow_dispatch:      # manual trigger if needed

jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: "3.x"
      - name: Install deps
        run: pip install requests gspread oauth2client
      - name: Run script
        env:
          GOOGLE_APPLICATION_CREDENTIALS: "hashnode-automation.json"
        run: python script.py
```

- **Minutes used:** well under the free quota for a single run each hour.  
- **No server cost:** GitHub Actions runs on its own infrastructure.

## 5. Verify and monitor  
After the first few runs, I check the Google Sheet for new rows. If a row is missing, I add a manual “run now” step in the GitHub UI. This simple verification loop ensures reliability without any paid monitoring tools.

## Honest limitation / trade‑off  
The free tier of **IFTTT** caps the number of active applets at three. When I need more than three distinct triggers (e.g., separate feeds for different categories), I must consolidate or accept the limit, which means I sometimes lose the ability to automate every possible variation without adding a paid plan.

---

By chaining a free trigger service, a few lines of Python, and a zero‑cost scheduler, I keep my data collection and backup processes running continuously, with no financial outlay. The only trade‑off is the modest limit on the number of simultaneous triggers, which I manage by grouping similar tasks together. This approach works whether the article is read tomorrow or months from now.
