# Zero-cost automation

# Zero‑Cost Automation: How I Turned Repetitive Tasks Into Free, Reliable Workflows

When I first started building automated workflows, the idea that I could keep everything running without spending a dime felt almost like a prank. I spent hours digging through forums, trialing tools, and writing scripts until I finally mapped out a system that keeps my daily tasks humming while my bank balance stays untouched. Below is a step‑by‑step guide that you can copy, paste, and tweak for your own projects—no paid subscriptions required.

---

## 1. Identify the Repetition

The first rule of automation is to find the task that takes up the most of your time and is also 100 % rule‑based. For me, that was:

- Pulling daily sales reports from my e‑commerce platform
- Sending a thank‑you email to every customer
- Updating a Google Sheet with order details

I logged each step, noting the input (the order ID), the action (download PDF, send email, write row), and the output (stored file, email sent, sheet updated). This inventory gives you a clear picture of what needs to be automated.

---

## 2. Choose Free, Reliable Tools

| Task | Tool | Why it’s free | Key Feature |
|------|------|---------------|-------------|
| **Trigger** | **IFTTT** or **Zapier Free Plan** | Both offer 5–5Zaps/month; enough for most personal workflows | Simple “if‑this then that” logic |
| **Script** | **Google Apps Script** | Built into Google Workspace, no cost | Runs JavaScript, can interact with Sheets, Docs, Gmail |
| **Data Storage** | **Google Sheets** | Free with Google account | Structured, easy to read/write |
| **Email** | **Gmail** | Free | Can send via Apps Script |
| **File Storage** | **Google Drive** | 15 GB free | Store PDFs, CSVs, etc. |

*Trade‑off:* Free tiers limit the number of executions per month. If you hit the ceiling, you’ll need to either spread the workload or consider a low‑cost paid plan. For most hobbyists, the free quota is ample.

---

## 3. Build the Workflow

### Step 1 – Trigger: New Order in Shopify

1. Open **IFTTT** and create a new applet.
2. Set the trigger: *“New order”* from the Shopify service.
3. Configure the trigger to fire whenever an order is marked *“Paid.”*

### Step 2 – Action: Run a Google Apps Script

1. In Google Drive, create a new **Google Apps Script** file.
2. Paste the following skeleton:

```javascript
function onNewOrder(e) {
  // e is the event object from IFTTT
  const orderId = e.order_id;
  const customerEmail = e.customer_email;

  // 1. Download receipt PDF
  const receiptUrl = `https://shop.example.com/orders/${orderId}/receipt`;
  const receiptBlob = UrlFetchApp.fetch(receiptUrl).getBlob();
  const file = DriveApp.createFile(receiptBlob);
  file.setName(`Receipt_${orderId}.pdf`);

  // 2. Append to Google Sheet
  const ss = SpreadsheetApp.openById('YOUR_SPREADSHEET_ID');
  const sheet = ss.getSheetByName('Orders');
  sheet.appendRow([orderId, new Date(), customerEmail, file.getUrl()]);

  // 3. Send thank‑you email
  GmailApp.sendEmail(
    customerEmail,
    'Thank you for your purchase!',
    'Your order is confirmed. Please find your receipt attached.',
    {attachments: [file]}
  );
}
```

3. Save the script and publish it as a **web app**:
   - `Deploy > New deployment`
   - Choose “Web app”
   - Set “Execute as” → **Me**
   - Set “Who has access” → **Anyone (even anonymous)**

4. Copy the web app URL.

### Step 3 – Hook IFTTT to the Script

1. Back in IFTTT, add the second action: **Webhooks → Make a web request**.
2. Paste the Apps Script URL into the *URL* field.
3. Set *Method* to **POST**.
4. In *Body*, add a JSON payload matching the script’s expected event object, e.g.:

```json
{
  "order_id":"{{OrderID}}",
  "customer_email":"{{CustomerEmail}}"
}
```

5. Save the applet.

---

## 4. Test Everything

1. Place a dummy order on your Shopify store.
2. Verify that:
   - A PDF appears in Google Drive.
   - A new row is appended in the Google Sheet.
   - The customer (or you) receives an email with the PDF attached.

If any step fails, check the Apps Script execution logs (`View > Logs`) and the IFTTT history panel.

---

## 5. Scale with Minimal Tweaks

Once the core workflow is stable, you can expand:

- **Add a Slack notification**: Add a second IFTTT action to post a message to a Slack channel.
- **Export to CSV nightly**: Use Apps Script’s `Utilities.formatDate` to trigger a daily export via a simple time‑based trigger (`Edit > Current project triggers`).
- **Integrate with a CRM**: Use Zapier’s free plan to push data from Sheets into HubSpot or Airtable.

---

## 6. Honest Limitation

The biggest constraint of a zero‑cost setup is the **execution limit**. Google Apps Script allows 6,000 script‑execution units per day; IFTTT offers 5 applets per month on its free tier. If you exceed these limits, the workflow will pause until the next cycle. The trade‑off is that you either have to batch tasks more efficiently or pay a small fee to lift the cap. For most small‑scale operations, however, the free quota covers everyday needs.

---

## 7. Final Thoughts

Zero‑cost automation is more than a budget trick—it's a mindset. By choosing open‑source or free tools that integrate smoothly, you can keep your workflow running without any financial outlay. The key is to start small, test rigorously, and iterate. Once you’re comfortable, the same principles apply to larger projects: automate the repetitive, free your time, and keep the cost at zero.
