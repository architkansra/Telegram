# Zero-cost automation

# Zero‑Cost Automation

I have built a zero‑cost automation pipeline that moves data between services without paying a cent. The whole system runs on free tiers and self‑hosted scripts, so it can be set up and left running indefinitely.

## Tools I use
- **Google Sheets** – a spreadsheet that stores the data I need to process.
- **Google Apps Script** – the built‑in JavaScript environment for Google Workspace; it is free and can run on a schedule or respond to webhooks.
- **IFTTT** – the free “If This Then That” service that can fire a webhook when an event occurs (e.g., a new email, a new RSS item).
- **Python 3** with the **requests** and **BeautifulSoup** libraries – for fetching and parsing web pages.
- **GitHub Actions** – the free CI/CD platform that can execute a script on a schedule or on a webhook event.

## Step‑by‑step setup

1. **Create the destination spreadsheet**  
   - Open Google Sheets and make a new sheet.  
   - Name the first tab “Data”.  
   - In the script editor (Extensions → Apps Script), add a new file called `process.js`.

2. **Write the processing function**  
   ```javascript
   function fetchAndAppend(url) {
     const response = UrlFetchApp.fetch(url);
     const html = response.getContentText();
     const soup = parse(html); // custom parser using regex or Cheerio
     const rows = extractRows(soup);
     const sheet = SpreadsheetApp.getActive().getSheetByName('Data');
     rows.forEach(row => sheet.appendRow(row));
   }
   ```
   - The `parse` and `extractRows` functions are straightforward regex or BeautifulSoup calls that you can write in the same script file.
   - This function receives a URL, pulls the page, extracts the needed rows, and appends them to the sheet.

3. **Expose the function as a webhook**  
   - In the Apps Script editor, click “Deploy” → “New deployment”.  
   - Choose “Web app”, set “Execute as” to “Me” and “Who has access” to “Anyone”.  
   - Deploy and copy the generated URL. This URL is the endpoint that IFTTT will call.

4. **Create the trigger with IFTTT**  
   - In IFTTT, create a new Applet.  
   - For the “If” part, select a service that provides events (e.g., Gmail → “New email match”).  
   - Set the filter to the keyword or sender you care about.  
   - For the “Then” part, choose “Webhooks” → “Make a web request”.  
   - Enter the Apps Script URL, set the method to “POST”, and add any required headers (e.g., a secret token).  
   - Save the Applet. Now every time the condition is met, IFTTT will POST the payload to your script.

5. **Automation for periodic runs (optional)**  
   - In Google Apps Script, set a time‑driven trigger (e.g., every hour).  
   - The trigger calls `fetchAndAppend` with a predefined URL that returns a static JSON feed.  
   - This ensures the sheet is refreshed without any manual intervention.

6. **Python fallback for complex parsing**  
   - If the page structure is too irregular for Apps Script, write a small Python script:  
     ```python
     import requests, bs4
     def fetch(url):
         r = requests.get(url)
         return bs4.BeautifulSoup(r.text, 'html.parser')
     # Parse, extract,
