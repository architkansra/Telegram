# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I have built a zero‑cost automation pipeline that runs without any subscription fees. The system pulls data from a public API, transforms it, and writes the result to a Google Sheet, all using free tools.

**Tools I use**

- **GitHub Actions**: free tier provides 2,000 minutes of execution time per month.  
- **cURL** and **jq**: command‑line utilities for fetching and parsing JSON.  
- **Google Apps Script**: runs inside Google Sheets and can write directly to the sheet without extra cost.  
- **IFTTT**: free plan allows simple “if this then that” triggers, such as sending an email when a new row appears.

**Step‑by‑step workflow**

1. **Create a repository** on GitHub and add a file named `fetch-data.yml` in the `.github/workflows` directory.  
2. **Define the schedule** in the YAML file using a cron expression that runs every day at 02:00 UTC. Example:
   ```yaml
   on:
     schedule:
       - cron: '0 2 * * *'
   jobs:
     extract:
       runs-on: ubuntu-latest
       steps:
         - name: Get data
           run: |
             curl -s https://api.publicdata.com/latest | jq -r '.items[] | [.id, .value] | @tsv' > data.tsv
         - name: Upload to Google Sheet
           run: |
             curl -X POST -s \
               -H "Authorization: Bearer ${{ secrets.GOOGLE_TOKEN }}" \
               -H "Content-Type: application/json" \
               -d '{"range":"Sheet1!A2:B","values":'$(cat data.tsv | tr '\n' ',' )'}' \
               https://sheets.googleapis.com/v4/spreadsheets/{{ spreadsheetId }}/values/Sheet1!A2:B?valueInputOption=RAW
   ```
3. **Generate a Google API token** with the “Sheets” scope and store it as a secret named `GOOGLE_TOKEN` in the repository settings.  
4. **Create a Google Sheet** named “Automation Log”. Open the sheet, click “Extensions → Apps Script”, and paste the following script:
   ```javascript
   function doPost(e) {
     const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Sheet1');
     const row = e.parameter.values; // expects two columns: id, value
     sheet.appendRow(row);
     return ContentService.createTextOutput('OK');
   }
   ```
   Save and deploy as a Web App, setting “Anyone, even anonymous” to “Execute the app as me”. Copy the web‑app URL and replace `{{ spreadsheetId }}` in the GitHub Action with the sheet’s ID.
5. **Test the pipeline**: trigger the workflow manually from the GitHub UI. Verify that a new row appears in the Google Sheet within a minute.

**Concrete numbers**

- The GitHub Action consumes less than 5 minutes per run, well under the free‑tier limit.  
- The Google Apps Script execution time is measured in milliseconds; no additional cost is incurred.  
- IFTTT’s free plan allows up to 5 applets, sufficient for simple email or Slack notifications.

**One honest limitation**

The free tier of GitHub Actions caps execution minutes at 2,000 per month. If the workflow needs to run more frequently or handle larger payloads, the minute count can be exceeded, forcing a switch to a paid plan or a self‑hosted runner, which introduces infrastructure costs. This trade‑off means the solution is truly zero‑cost only as long as the usage
