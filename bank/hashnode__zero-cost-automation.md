# Zero-cost automation

# Zero‑Cost Automation

I’ve built a reliable zero‑cost automation pipeline that runs entirely on free tools, and it works just as well months later as it did when I first set it up. Below is the exact setup I use, with concrete steps, the tools I rely on, and the one trade‑off I accept to keep everything free.

## The Core Workflow

1. **Google Sheet as the data hub**  
   I keep a simple Google Sheet with three columns: *Trigger*, *Action*, *Payload*. Each row represents a single automation rule. The sheet is the only “database” I need, and it’s completely free.

2. **Google Apps Script to watch the sheet**  
   I write a short Apps Script that runs on a timed trigger (every 5 minutes). The script reads any new rows added to the sheet, extracts the fields, and calls the appropriate API. No external server is required; the script runs on Google’s free infrastructure.

3. **IFTTT for service‑to‑service hooks**  
   For each *Action* that involves a third‑party service (e.g., posting to Twitter, sending a Discord message, creating a calendar event), I create a corresponding applet in IFTTT. The free tier allows unlimited applets, so I can chain as many actions as the sheet permits.

4. **GitHub Actions for code‑centric tasks**  
   When the payload requires a small script (e.g., a Python snippet that formats a report), I store the script in a GitHub repository. A GitHub Actions workflow is triggered by the Apps Script via a simple `curl` request to the GitHub API. The workflow runs on GitHub’s free minutes allowance, which is more than enough for the lightweight jobs I run.

5. **n8n self‑hosted on my laptop**  
   For any workflow that needs a visual drag‑and‑drop interface (e.g., parsing JSON, looping over rows), I run n8n locally. Because it’s open source, there’s no subscription fee, and it consumes only the resources of my own machine. I start n8n with the command `n8n start` and keep it running in the background.

## Concrete Steps I Follow

- **Create the Google Sheet**  
  Open Google Sheets → *Blank spreadsheet* → name it “Automation Rules”. Add headers in row 1: *Trigger*, *Action*, *Payload*. Fill rows with the desired automation definitions.

- **Write the Apps Script**  
  In the sheet, click *Extensions* → *Apps Script*. Paste the following snippet (adjusted for your needs):

  ```javascript
  function pollSheet() {
    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const sheet = ss.getSheetByName('Sheet1'); // adjust name if needed
    const data = sheet.getDataRange().getValues();
    const headers = data[0];
    const rows = data.slice(1); // skip header

    rows.forEach(row => {
      const [trigger, action, payload] = row;
      if (!trigger || !action) return; // skip incomplete rows

      // Example: if trigger is "new row", just continue; real triggers are handled by time‑driven loops
      // For demonstration, we call a webhook for each row
      const options = {
        method: 'post',
        contentType: 'application/json',
        payload: JSON.stringify({ trigger, action, payload })
      };
      UrlFetchApp.fetch('https://ifttt.com/trigger/your_event', options);
    });
  }

  // Set a time‑driven trigger to run every 5 minutes
  function createTrigger() {
    ScriptApp.newTrigger('pollSheet')
      .timeBased()
      .every
