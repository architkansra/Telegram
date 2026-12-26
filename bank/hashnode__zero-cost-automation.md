# Zero-cost automation

# Zero-Cost Automation

I built a fully zero‑cost workflow that moves data from a Google Form into a Discord channel, all without spending a cent. The solution relies only on free services and a few lines of code, and it can be adapted to many other use cases.

## What I used

- **Google Forms** – to collect entries (free)
- **Google Sheets** – automatically stores each form response (free)
- **Google Apps Script** – runs on the sheet and sends HTTP requests (free, included with Google Workspace)
- **Discord webhook** – receives the posted message (free)
- **GitHub Actions** – runs a daily cleanup script (free for public repositories)

## Step‑by‑step setup

1. **Create the form and sheet**  
   Build a Google Form with the fields you need. The form automatically creates a linked Google Sheet that records each submission in a new row.

2. **Add a Discord webhook**  
   In Discord, go to *Server Settings → Integrations → Webhooks → New Webhook*. Copy the webhook URL; you’ll need it in the script.

3. **Write the Apps Script**  
   Open the linked Google Sheet, click *Extensions → Apps Script*. Replace the default code with the following:

   ```javascript
   function onFormSubmit(e) {
     const sheet = e.range.getSheet();
     const row = e.range.getRow();
     const values = sheet.getRange(row, 1, 1, sheet.getLastColumn()).getValues()[0];
     
     const payload = {
       content: `New entry from ${row}:\n${values.join('\n')}`
     };
     
     const options = {
       method: 'post',
       contentType: 'application/json',
       payload: JSON.stringify(payload)
     };
     
     UrlFetchApp.fetch('YOUR_DISCORD_WEBHOOK_URL', options);
   }
   ```

   - Replace `YOUR_DISCORD_WEBHOOK_URL` with the URL you copied.
   - Save the project and click the clock icon to add a trigger: choose `onFormSubmit` as the event source, set to *From spreadsheet* → *On form submit*.

4. **Test the flow**  
   Submit a test entry in the Google Form. Within seconds, the corresponding message appears in the Discord channel.

5. **Add a daily cleanup (optional)**  
   If you need to prune old rows, create a new repository on GitHub (public). Add a file `.github/workflows/cleanup.yml` with this content:

   ```yaml
   name: Daily cleanup
   on:
     schedule:
       - cron: '0 0 * * *'   # runs once per day
   jobs:
     cleanup:
       runs-on: ubuntu-latest
       steps:
         - name: Checkout
           uses: actions/checkout@v3
         - name: Run script
           run: |
             curl -s https://raw.githubusercontent.com/yourusername/yourrepo/main/cleanup.js | node
   ```

   The `cleanup.js` script (written in Node.js) can delete rows older than a certain number of days using the Google Sheets API. Because the script runs on GitHub Actions, there is no cost.

## Concrete numbers and tools

- **Google Apps Script**: 100 % free, no execution limits for simple triggers.
- **Discord webhook**: unlimited messages, no charge.
- **GitHub Actions**: 2,000 minutes of runtime per month for public repos – more than enough for a daily job.
- **Tasks per month**: The entire flow performs a single HTTP POST per form submission. With the free tier, you can handle up to 1,000 submissions per month without hitting any quota
