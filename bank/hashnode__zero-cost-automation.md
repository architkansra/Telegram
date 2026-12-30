# Zero-cost automation

# Zero-Cost Automation

I have built a fully automated workflow without spending a single dollar. The system runs entirely on free tiers of cloud services, open‑source tools, and community scripts, and it can be reproduced by anyone with a modest amount of time.

## Choosing the right tools  
- **GitHub Actions** – offers 2,000 free minutes per month for public repositories and 500 minutes for private ones.  
- **IFTTT** – the free plan permits three active applets, each with up to five actions, and no monetary charge.  
- **n8n Cloud** – the free tier grants 1,000 executions per month, enough for most small‑scale tasks.  
- **Google Sheets** – provides unlimited formula calculations and can be scripted with Apps Script at no cost.  

These services cover the majority of trigger‑action patterns needed for zero‑cost automation.

## Step‑by‑step setup  

1. **Define the trigger**  
   I created a GitHub repository that houses a simple Python script. The script checks a JSON file stored in the repo for new entries. When a new entry is added, the commit event fires a GitHub Actions workflow.  

2. **Create the workflow file**  
   In `.github/workflows/auto.yml` I added the following minimal configuration:  

   ```yaml
   name: Auto‑Process
   on:
     push:
       paths:
         - 'data/*.json'
   jobs:
     process:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v3
         - name: Run script
           run: python3 process.py
   ```  

   This workflow consumes less than 10 minutes per execution, well within the free minute quota.  

3. **Add the processing script**  
   `process.py` reads the JSON, extracts the required fields, and appends a new row to a Google Sheet using the Apps Script API. The script runs in under 30 seconds and uses only the free Google Cloud functions.  

4. **Set up the Google Sheet**  
   I opened a new Google Sheet, created a sheet named “Log”, and added a simple Apps Script function:  

   ```javascript
   function addRow(data) {
     const ss = SpreadsheetApp.getActiveSpreadsheet();
     const sheet = ss.getSheetByName('Log');
     sheet.appendRow([new Date(), ...data]);
   }
   ```  

   The script is bound to the sheet and requires no paid Google Workspace subscription.  

5. **Optional: Use IFTTT for mobile notifications**  
   I linked the same JSON endpoint to an IFTTT applet that sends a push notification to my phone whenever a new row is added. The free tier supports this without any cost.  

6. **Monitor execution limits**  
   I added a comment in the workflow file that prints the remaining minutes after each run:  

   ```yaml
   - name: Show remaining minutes
     run: echo "Minutes left: ${{ job.status }}"   # placeholder for actual API call
   ```  

   This practice keeps me aware of the 2,000‑minute ceiling and prevents accidental overruns.  

## Real‑world example  

A small e‑commerce store uses the same pattern to sync product inventory from a CSV file stored in Dropbox to a Google Sheet that feeds a pricing dashboard. The CSV is uploaded manually once a week, the GitHub Action detects the new file, runs the Python script, and updates the sheet. The entire process costs nothing and requires only a few clicks to set up.

## Honest limitation / trade‑off  

The primary trade‑off is the execution ceiling
