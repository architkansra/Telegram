# Zero-cost automation

# Zero‑Cost Automation: A Hands‑On Guide

I have spent the last few years building workflows that run without any recurring fees. The goal is simple: let computers do the repetitive work while I keep my budget at zero. Below is the exact setup I use, the tools I rely on, and the trade‑off I accept.

## 1. Choose a Free‑Tier Platform  

The foundation is a cloud service that offers a generous free tier. I use **GitHub Actions** for scheduled jobs and **Google Apps Script** for spreadsheet‑based triggers. Both provide unlimited runs within defined limits at no cost.

- **GitHub Actions**: 2,000 compute minutes per month for public repositories, 500 minutes for private repos. A typical daily script consumes less than 10 minutes, so the free quota covers months of operation.
- **Google Apps Script**: Unlimited execution of simple scripts, with a daily quota of 90‑minute runtime. I stay well below this limit by keeping tasks lightweight.

## 2. Define the Trigger  

Instead of “run every day,” I set a **cron‑style schedule** that fires at a specific hour. The schedule is static; it does not change based on the current date, so the workflow remains valid months later.

```yaml
# Example GitHub Actions workflow file
name: Daily Report
on:
  schedule:
    - cron: '0 6 * * *'
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repo
        uses: actions/checkout@v3
      - name: Execute script
        run: python generate_report.py
```

The same concept applies to Google Apps Script:

```javascript
function createTrigger() {
  ScriptApp.newTrigger('dailyTask')
           .timeBased()
           .atHour(6)
           .everyDays(1)
           .create();
}
```

## 3. Write the Core Logic  

I keep the code minimal and deterministic. For data extraction, I use **Python** with libraries such as `requests` and `pandas`. For simple lookups, a **Google Sheet** serves as both data store and trigger source.

### Example: Pulling Sales Data  

```python
import requests
import pandas as pd

def fetch_sales():
    url = "https://api.example.com/sales"
    response = requests.get(url, headers={"Authorization": "Bearer YOUR_TOKEN"})
    data = response.json()
    df = pd.DataFrame(data)
    return df

def main():
    df = fetch_sales()
    df.to_csv("/home/runner/work/report/report.csv", index=False)
    # Upload to Google Drive via Apps Script or another free method
```

The script runs within the free compute minutes, writes a CSV file, and the Google Sheet reads that file via an Apps Script that copies the data into the sheet.

## 4. Automate the Notification  

After the data lands in the sheet, I set up a second free automation:

- **IFTTT**: A “New row added” trigger fires a webhook.
- **Webhook**: Calls a **Zapier** free webhook endpoint, which sends an email or a Slack message.

The IFTTT → Zapier link is static; no time‑dependent adjustments are needed.

## 5. Monitor and Iterate  

I check the **GitHub Actions** run logs weekly. The free quota shows the exact minutes used, so I can spot any drift that would exceed the limit. If a job starts consuming more minutes (e.g., due to larger data), I trim the processing steps or split the work across multiple schedules.

## 6. Honest Limitation  

The primary trade‑off is **task volume**. Free tiers impose hard caps on compute minutes and API calls. If my automation grows beyond those caps, I must either upgrade to a paid plan or redesign the workflow to stay within limits. This constraint forces me to keep each step lightweight, which sometimes means consolidating multiple tasks into a single script rather than using specialized low‑cost services.

## 7. Summary of Tools and Numbers  

| Tool                     | Free Tier Limit                     | Typical Use                     |
|--------------------------|------------------------------------|---------------------------------|
| GitHub Actions           | 2,000 minutes/month (public)       | Scheduled script execution      |
| Google Apps Script       | 90 minutes/day runtime             | Data manipulation & triggers    |
| IFTTT                    | Unlimited triggers (rate‑limited)  | Event → webhook bridging        |
| Zapier (Free)            | 100 tasks/month                     | Notification dispatch           |
| Python (requests, pandas)| Local execution, no cloud cost    | Data fetching & processing      |
| Google Sheets            | Unlimited storage (subject to quota) | Central data repository        |

By stacking these free services, I run a complete end‑to‑end automation pipeline without spending a cent. The only thing I watch constantly is the **usage quota**; staying within it is the trade‑off that keeps the system truly zero‑cost.
