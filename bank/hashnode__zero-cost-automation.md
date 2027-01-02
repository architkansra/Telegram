# Zero-cost automation

# Running a Zero-Cost Online-Earning Automation on Free Tiers Only

I replaced a $79-per-month automation stack with a setup that costs exactly $0. It captures leads from a landing page, tags them by source, logs everything in a spreadsheet, and fires off a follow-up sequence—all without a monthly subscription. I’ve run this for my affiliate funnels and digital product downloads without entering a credit card number once.

Here is the stack I actually use, the exact steps to build it, and the one trade-off you need to accept.

## The zero-cost stack

These are the tools I use. Every one has a permanent free tier or is completely free for personal/small-scale use.

- **Google Sheets** — the database and lead log. Free.
- **Google Apps Script** — the automation engine that reads the sheet and sends webhooks. Free.
- **Make.com** — the free tier gives 1,000 operations per month, which is enough for several hundred lead touchpoints. Free.
- **Carrd** — one-page site with a form. The free basic plan works; you can also use a plain HTML file hosted on GitHub Pages if you want to avoid even the Carrd branding.
- **GitHub Pages** — free static hosting if you self-host the capture page.

Total monthly cost: $0.

## Step 1: Set up the lead log

Create a new Google Sheet. Name the tabs `Leads` and `Log`.

In the `Leads` tab, set column headers in row 1:
- A: Timestamp
- B: Email
- C: Source
- D: Product Interest
- E: Status
- F: Tag

In the `Log` tab, headers:
- A: Run Time
- B: Leads Processed
- C: Errors

This sheet is your source of truth. Every automation step reads from or writes to it.

## Step 2: Build the capture form

On Carrd, add a simple form with fields for email, source (dropdown: Twitter, LinkedIn, Organic, Paid), and product interest. Set the form to send submissions to a Google Apps Script web app URL instead of Carrd’s native email notification.

If you prefer no third-party form builder, host a basic HTML form on GitHub Pages that POSTs to the same web app URL. The form only needs three inputs and a submit button.

## Step 3: Write the Apps Script receiver

Open your Google Sheet, click Extensions > Apps Script, and replace the default code with this:

```javascript
function doPost(e) {
  try {
    var data = JSON.parse(e.postData.contents);
    var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Leads');
    var row = [
      new Date(),
      data.email || '',
      data.source || '',
      data.product || '',
      'New',
      data.tag || 'untagged'
    ];
    sheet.appendRow(row);
    return ContentService.createTextOutput(JSON.stringify({status: 'ok'})).setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService.createTextOutput(JSON.stringify({status: 'error', message: err.toString()})).setMimeType(ContentService.MimeType.JSON);
  }
}
```

Click Deploy > New deployment. Choose type: Web app. Execute as: Me. Who has access: Anyone. Copy the deployment URL.

Paste that URL into your Carrd form’s redirect/webhook field, or into the `action` attribute of your HTML form. Test by submitting one entry. It should appear in the `Leads` tab within seconds.

## Step 4: Add the Make.com automation

Create a Make.com account on the free plan. Build a scenario with these
