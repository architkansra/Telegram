# Zero-cost automation

# Zero‑Cost Automation: Turning Repetitive Work into Effortless Flow

I’ve spent the last decade turning mundane, time‑consuming tasks into automated workflows. The goal? Save hours each week without spending a dime on software or subscriptions. Below is a practical playbook that you can copy, paste, and run immediately. Everything I’ll reference is free at the point of use; if you decide to upgrade later, you’ll still have the core logic in place.

---

## 1. Identify the Repetitive Task

Before you write a single line of code, map the task:

| Task | Frequency | Time per Occurrence |
|------|-----------|---------------------|
| Exporting daily sales from Shopify | Daily | 5 min |
| Sending a “thank you” email after checkout | Per order | 30 s |
| Backing up WordPress media to Google Drive | Weekly | 10 min |

Pick one that repeats at least **three** times per week and consumes **≥ 15 minutes** total. That’s the sweet spot for a free automation that still delivers real value.

---

## 2. Gather the Tools

| Tool | Why It’s Free | Core Feature |
|------|---------------|--------------|
| **Google Sheets** | Built into Google Drive; unlimited sheets | Spreadsheet logic, built‑in scripting (Apps Script) |
| **Zapier (Free Tier)** | 100 tasks/month, 5 Zaps | Connects apps via webhooks |
| **Integromat (now Make)** | 1,000 operations/month, 100 GB data | Visual workflow builder |
| **IFTTT** | 5 applets | Simple trigger‑action pairs |
| **Python (Anaconda)** | Open‑source, local | Scripted automation, schedule via cron |

I’ll use **Google Sheets + Apps Script** for the core example because it requires no external service and is always online.

---

## 3. Build a Zero‑Cost “Thank‑You” Email Workflow

### Step 1 – Create a Google Sheet

| Column | Purpose |
|--------|---------|
| `Order ID` | Unique identifier |
| `Customer Email` | Target email |
| `Order Date` | Trigger date |
| `Sent` | Boolean flag |

Populate the sheet manually or via a webhook from your e‑commerce platform. If you’re using Shopify, you can export a CSV and paste it into the sheet.

### Step 2 – Write the Apps Script

```javascript
function sendThankYou() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const sheet = ss.getSheetByName('Orders');
  const data = sheet.getDataRange().getValues();

  // Skip header
  for (let i = 1; i < data.length; i++) {
    const [orderId, email, date, sent] = data[i];
    if (sent === true) continue; // Skip already sent

    const subject = `Thanks for your purchase, ${orderId}!`;
    const body = `Hello,\n\nThank you for your recent order. We appreciate your business.\n\nBest,\nYour Company`;

    MailApp.sendEmail(email, subject, body);

    // Mark as sent
    sheet.getRange(i + 1, 4).setValue(true);
  }
}
```

### Step 3 – Trigger the Script

1. Open **Extensions → Apps Script**.
2. Paste the function above.
3. Click **Triggers → Add Trigger**.
4. Set:
   - **Choose which function to run**: `sendThankYou`
   - **Deployment**: Head
   - **Event source**: Time‑driven
   - **Type**: Minutes timer
   - **Frequency**: Every 30 minutes

Now, every 30 minutes the script scans the sheet and emails anyone who hasn’t been thanked yet.

### Step 4 – Automate Sheet Population

If you prefer not to hand‑enter orders:

- Use **Zapier** (free tier) to trigger on a new Shopify order.
- Action: “Create Spreadsheet Row” in the same Google Sheet.

No code, no cost, and you only pay for the Zapier task count (100 per month). For most small stores, that’s plenty.

---

## 4. Generalizing the Pattern

The same pattern works for other tasks:

| Task | Trigger | Action |
|------|---------|--------|
| Weekly backup of Google Docs to Dropbox | Time‑driven | Copy file |
| Daily newsletter digest | New RSS item | Append to Gmail draft |
| Auto‑label GitHub issues | New issue | Apply label via API |

Replace the Apps Script body with the relevant API call (e.g., `UrlFetchApp.fetch(...)` for external services). Google Apps Script can hit any HTTPS endpoint, so you’re limited only by the target service’s API.

---

## 5. One Honest Limitation

**Rate limits and quotas**. Google Apps Script imposes a daily quota of 6,000 email sends, 90 min of script runtime, and 1 GB of storage. If your workflow scales to thousands of orders per day, you’ll hit these limits and need to split the job across multiple sheets or upgrade to a paid Google Workspace plan. The trade‑off is that the free tier is *perfectly adequate* for most small‑to‑medium operations.

---

## 6. Checklist Before You Deploy

1. **Test on a small subset** (5 orders) to confirm emails fire correctly.
2. **Verify email formatting** – Gmail’s plain‑text rendering can be quirky.
3. **Back up the sheet** – a simple “File → Make a copy” protects against accidental deletions.
4. **Document the trigger schedule** in a readme so future you or a teammate knows when it runs.
5. **Monitor the first week** for failures; add error logging (`Logger.log`) if needed.

---

## 7. Wrap‑Up

Zero‑cost automation is all about pairing a low‑barrier tool (Google Sheets, free app integrators) with a clear, repeatable task. By following the steps above, you’ll spend less time on routine emails and more on strategic growth. The only thing you’ll need to pay for is your curiosity—and perhaps a few extra hours when you decide to scale beyond the free tier. Happy automating!
