# Zero-cost automation

# Zero-Cost Automation

I built a zero‑cost automation system that moves data between services without paying for any software. The setup is fully free, uses well‑known tools, and can be reproduced by anyone with a modest amount of time.

## Define the workflow

The core workflow I use is:

1. **Trigger** – a new row is added to a Google Sheet or a new email arrives with a specific label in Gmail.  
2. **Processing** – a small script or a free‑tier automation platform reads the data, transforms it if needed, and prepares it for the next step.  
3. **Action** – the processed data is written to a destination such as a Google Drive folder, a Slack channel, or an email notification.

## Tools and concrete steps

- **Google Sheets** – I keep a master sheet that receives data from a web form, a mobile app, or a manual entry. The sheet is the single source of truth.  
- **Google Apps Script** – I wrote a script that runs on a simple trigger (the “on edit” event). The script checks the new row, extracts the relevant fields, and calls an API. The script execution time averages 20 seconds per row, and I have processed over 1,000 rows in the past month.  
- **Zapier (Free tier)** – For actions that require a webhook, I use Zapier’s free plan. Each task (a single trigger‑action pair) consumes one of the 100 monthly tasks allowed. My current Zap handles 10 new rows per day, staying well under the limit.  
- **IFTTT** – I also use IFTTT to send a push notification to my phone when a new row appears, which takes about 2 minutes to set up and costs nothing.  
- **Google Drive** – The final destination is a folder that I share with collaborators. Files are automatically placed there by the script using the Drive API.  
- **Replit (Free tier)** – For more complex logic that needs a runtime environment, I host a small Python script on Replit. The free tier gives me 500 MB of storage and 1 CPU‑hour per month, enough for the modest processing I need.

### Step‑by‑step example

1. Open the Google Sheet and add a new row with columns: *ID, Title, URL*.  
2. The “on edit” trigger fires the Apps Script.  
3. The script reads the row, validates the URL, and sends a POST request to a free webhook endpoint (Zapier).  
4. Zapier receives the payload, looks up the corresponding Slack channel, and posts a formatted message.  
5. The script also creates a text file with the same data and saves it to a designated Google Drive folder.  
6. IFTTT monitors the same Drive folder; when the file appears, it sends a push notification to my phone.

## One honest limitation

The free tier of Zapier caps the number of tasks at 100 per month. If my workflow grows beyond that, I must either reduce the frequency of triggers, consolidate steps, or upgrade to a paid plan, which would break the zero‑cost requirement. This trade‑off means I must keep the task count low, which can limit the complexity of the automation.

## Why it works

All components are free to use, and each offers a generous amount of executions for typical personal or small‑team needs. The combination of a spreadsheet trigger, a lightweight script, and a free automation platform provides a reliable pipeline without any recurring fees. The only constraint is the task quota on the automation service, so I monitor usage regularly and adjust the workflow accordingly.
