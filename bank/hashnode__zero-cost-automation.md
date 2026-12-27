# Zero-cost automation

# Zero‑Cost Automation

I’ve built a fully automated workflow that runs without any monetary outlay, using only free services and a few lines of code. The system continuously watches an RSS feed, extracts new article titles, logs them in a Google Sheet, and notifies me via email. Below is the step‑by‑step setup, the exact tools I used, and the one trade‑off I accept.

## Tools and Services (all free)

- **Google Sheets** – a spreadsheet that stores the article data. No cost, unlimited rows for personal use.  
- **Google Apps Script** – the JavaScript‑based scripting environment attached to Sheets; runs on Google’s servers for free.  
- **IFTTT** – the free tier allows three active applets and up to 100 actions per month, which is sufficient for a single notification channel.  
- **RSS2Email** – a lightweight web service that can send an email when a new item appears in an RSS feed; no payment required.  

## Step‑by‑Step Implementation

### 1. Create the Google Sheet
1. Open Google Sheets and start a new spreadsheet.  
2. Add the following column headers in row 1:  
   - **A:** Title  
   - **B:** URL  
   - **C:** Date Added (auto‑filled)  
   - **D:** Processed (Y/N)  

### 2. Write the Apps Script
1. In the sheet, click **Extensions → Apps Script**.  
2. Delete any starter code and paste the script below:

```javascript
function checkRSS() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
  const feedUrl = 'https://example.com/rss'; // replace with your feed URL
  const response = UrlFetchApp.fetch(feedUrl);
  const xml = response.getContentText();
  const doc = XmlService.parse(xml);
  const items = doc.getRootElement().getChild('channel').getChildren('item');

  const existingTitles = sheet.getRange('A2:A' + sheet.getLastRow()).getValues().flat();
  items.forEach(item => {
    const title = item.getChildText('title');
    if (existingTitles.indexOf(title) === -1) {
      const url = item.getChildText('link');
      sheet.appendRow([title, url, new Date(), 'N']);
    }
  });
}
```

3. Save the project (any name).  
4. Click the clock icon (Triggers) → **Add Trigger** → select `checkRSS`, choose **Time‑driven**, and set **Day timer** → **Midnight to 1 am** (or any interval you prefer). The trigger runs automatically without any cost.

### 3. Set Up Email Notification via IFTTT
1. Create a new applet on IFTTT: **If** new row added in Google Sheets (choose the spreadsheet and the “Title” column) → **Then** send an email via Gmail (or any other free email service you have linked).  
2. In the “That” action, select “Send me an email” and customize the subject line, e.g., “New article: {{Title}}”.  

### 4. Optional: RSS2Email Direct Notification
If you prefer a direct email without IFTTT:
1. Sign up for RSS2Email (free).  
2. Add the same feed URL.  
3. Set the delivery address to your preferred email.  
4. The service checks the feed every hour at no charge.

## How It Works in Practice

- The Apps Script runs once per day (or whatever interval you set).  
- It fetches the RSS XML, par
