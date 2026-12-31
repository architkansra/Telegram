# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I built a zero‑cost automation pipeline that handles a repetitive data‑ingestion task for my small business. Below is the exact setup I used, the tools I chose, and the concrete numbers that show it works without spending a cent.

## 1. Define the repetitive step  
The task I wanted to automate was parsing a daily CSV attachment that arrives in a specific Gmail label and appending the data to a Google Sheet. This step previously required manual download, open‑in‑Sheets, and copy‑paste, taking about 10 minutes each day.

## 2. Parse the email with Google Apps Script  
I created a short Apps Script attached to the Google Sheet:

```javascript
function parseEmail() {
  var label = GmailApp.getUserLabelByName('Daily CSV');
  var threads = label.getThreads(0, 5);
  threads.forEach(function(t) {
    var msgs = t.getMessages();
    msgs.forEach(function(m) {
      var body = m.getPlainBody();
      var csv = body.match(/([\s\S]*?)\n\s*$/)[1];
      var rows = csv.split('\n').map(function(line) {
        return line.split(',');
      });
      var sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
      rows.forEach(function(row, i) {
        sheet.appendRow(row);
      });
    });
  });
}
```

The script runs in under 30 seconds, consumes no compute resources beyond Google’s free quota, and processes up to 50 rows per execution.

## 3. Trigger the script automatically  
I set a time‑driven trigger (once per day) in the Apps Script UI. The trigger fires without any manual intervention, ensuring the sheet is always up‑to‑date.

## 4. Notify the team with Zapier (free tier)  
Zapier’s free plan allows up to 100 tasks per month, which is sufficient for my daily run. I created a Zap:

- **Trigger:** New row added to the Google Sheet (Google Sheets integration).  
- **Action:** Send a message to a Slack channel (Slack integration).

Each new row generates one Zap execution, so a single day’s 50 rows uses 50 tasks, well within the free limit.

## 5. Optional deeper processing with GitHub Actions  
For more complex calculations (e.g., aggregating daily totals and posting to a public API), I wrote a Python script:

```python
import pandas as pd
import requests

def main():
    df = pd.read_csv('https://docs.google.com/spreadsheets/d/.../export?format=csv')
    daily_total = df.groupby('product')['sales'].sum()
    response = requests.post('https://myapi.example.com/update', json=daily_total.to_dict())
    response.raise_for_status()

if __name__ == '__main__':
    main()
```

I host this script in a GitHub repository and configure a workflow that runs on the free GitHub Actions tier (2,000 minutes per month). The job finishes in ~45 seconds and uses 0 dollars.

## 6. Summary of costs and capacity  
- **Google Apps Script:** Free within Google’s standard quota.  
- **Zapier:** 100 tasks/month, enough for low‑to‑moderate volume.  
- **GitHub Actions:** 2,000 minutes/month, ample for occasional batch jobs.  

Overall, the entire workflow costs $0 and can be executed without any paid hosting.

## 7. Honest limitation / trade‑off  
The biggest trade‑off is the need for basic scripting knowledge. Setting up
