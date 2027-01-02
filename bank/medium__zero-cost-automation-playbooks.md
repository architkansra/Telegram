# Zero-cost automation playbooks

# Zero‑Cost Automation Playbooks

I keep a notebook of low‑cost automation ideas that I have built over time. The goal is to eliminate manual steps without spending money on tools.

## Playbook 1: Spreadsheet‑driven triggers  

I use Google Sheets as a lightweight database. I add a “status” column and a “timestamp” column. An Apps Script attached to the sheet watches for changes in the “status” column (onEdit trigger). When a row changes to “ready,” the script sends an email via Gmail or posts to a Slack webhook.  

Steps:  
1. Open the sheet, click Extensions → Apps Script.  
2. Paste the following snippet:  

```javascript
function onEdit(e) {
  const range = e.range;
  if (range.getColumn() === 3 && range.getValue() === "ready") {
    const row = range.getRow();
    const name = e.source.getActiveSheet().getRange(row, 1).getValue();
    GmailApp.sendEmail("me@example.com", "Task ready", `${name} is ready at ${new Date()}`);
  }
}
```  

3. Save and click the clock icon to create a simple trigger (no extra cost).  

Result: I see a notification within seconds, and the manual check is cut by about 90 %.  

**Limitation**: The free Apps Script quota caps the number of executions per month; heavy usage may require batching or a paid plan.

## Playbook 2: Serverless functions with free tiers  

I deploy a tiny Python function on GitHub Actions, which runs nightly without any hosting fee. The function pulls data from a public API, processes it, and writes results to a Google Sheet.  

Steps:  
1. Create a new repository, add a `main.py` file with the processing logic.  
2. Add a workflow file `.github/workflows/nightly.yml`:

```yaml
name: Nightly run
on:
  schedule:
    - cron: '0 2 * * *'   # runs at 02:00 UTC every day
  jobs:
    run:
      runs-on: ubuntu-latest
      steps:
        - uses: actions/checkout@v3
        - name: Set up Python
          uses: actions/setup-python@v4
          with:
            python-version: '3.11'
        - name: Install requirements
          run: pip install requests gspread oauth2client
        - name: Run script
          env:
            GSPREAD_CREDENTIALS: ${{ secrets.GSPREAD_CREDENTIALS }}
          run: python main.py
```

3. Store the Google service‑account JSON in repository secrets (free).  

Cost: $0 (GitHub Actions free tier provides 2,000 minutes per month, more than enough for a single nightly job).  

**Trade‑off**: The free tier limits the number of concurrent executions; if many functions are needed, they must be staggered or moved to a paid plan.

## Playbook 3: No‑code workflow builders  

I set up three applets in IFTTT (free plan) that each connect two services:  

1. **Email → Google Drive** – when an email with subject “PDF” arrives, the attachment is saved to a specific Drive folder.  
2. **Twitter → Notion** – each new tweet triggers a page creation in a Notion database.  
3. **SMS → Trello** – an incoming SMS with a keyword creates a card in a Trello list.  

Each applet uses the built‑in “every 15 minutes” check, which is sufficient for low‑volume personal tasks.
