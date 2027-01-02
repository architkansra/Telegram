# Zero-cost automation

# Zero‑Cost Automation: A Practical Blueprint  

I built a zero‑cost automation pipeline that moves data between services without paying a cent. Below is the exact setup I used, the tools I chose, and the concrete steps you can follow.

## 1. Define the workflow  

- **Trigger:** A new row is added to a Google Sheet (the sheet holds up to 5,000 rows).  
- **Action 1:** A Google Apps Script watches the sheet for the `onEdit` event.  
- **Action 2:** The script sends a POST request to a webhook URL that starts a n8n workflow.  
- **Action 3:** n8n reads the payload, looks up a mapping table stored in a second Google Sheet, and writes the result to a third sheet.  

## 2. Create the Google Sheet  

1. Open Google Sheets and create a new spreadsheet called **“Zero‑Cost Automation”**.  
2. Add a sheet named **“Input”** with columns: `ID`, `Name`, `Status`.  
3. Add a sheet named **“Mapping”** with columns: `Status`, `Result`.  
4. Populate **“Input”** with a few test rows (e.g., 100 rows).  

## 3. Write the Apps Script  

1. In the same spreadsheet, click **Extensions → Apps Script**.  
2. Replace the default code with the following (the script runs every time a cell is edited):  

```javascript
function onEdit(e) {
  const sheet = e.range.getSheet();
  if (sheet.getName() !== 'Input') return;
  const row = e.range.getRow();
  const id = sheet.getRange(row, 1).getValue();
  const name = sheet.getRange(row, 2).getValue();
  const status = sheet.getRange(row, 3).getValue();

  const payload = {
    id: id,
    name: name,
    status: status
  };

  const webhookUrl = 'https://your-n8n-instance.example.com/trigger';
  const options = {
    method: 'post',
    contentType: 'application/json',
    payload: JSON.stringify(payload)
  };

  UrlFetchApp.fetch(webhookUrl, options);
}
```

3. Save the project and give it a name like **“ZeroCostAutomation”**.  

## 4. Set up n8n (free tier)  

I run n8n in a Docker container on a free‑tier Render service (no cost). The steps are:  

1. Create a free Render account.  
2. Choose **Web Service**, set the Docker image to `n8nio/n8n`.  
3. Allocate 512 MB RAM and 1 CPU (the free tier allows this).  
4. Expose the service on a custom domain (e.g., `automation.example.com`).  
5. In the n8n UI, create a new workflow:  

   - **Node 1:** **Webhook** – set the “Response” mode to “JSON” and copy the generated URL.  
   - **Node 2:** **Google Sheets** – choose “Read” and select the **Input** sheet.  
   - **Node 3:** **IF** – check if `status`
