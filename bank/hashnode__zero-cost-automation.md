# Zero-cost automation

# Zero‑Cost Automation: How to Streamline Workflows Without Spending a Dime

I’ve spent years chasing the dream of “automation without the price tag.” The truth is, you can build powerful, repeatable processes using free tools, a little scripting, and a lot of creativity. Below is my tried‑and‑true recipe for turning mundane tasks into automated workflows that run on a shoestring budget.

---

## 1. Identify the Repetitive Task

Start with a clear picture of what you want to automate. Pick something that:
- **Reoccurs at least once a week.**
- **Takes more than 10 minutes to complete.**
- **Has a consistent input and output format.**

*Example:* Every Friday I export a CSV of sales data from an e‑commerce platform, clean it, and email a dashboard to my manager. The whole process takes about 45 minutes.

---

## 2. Map the Workflow Step‑by‑Step

Write down each manual action in order. For the sales‑data example:

1. Log into the platform and download the CSV.
2. Open the file in a spreadsheet program.
3. Remove duplicate rows, correct typos, and calculate totals.
4. Save the cleaned file.
5. Attach it to an email and send it.

This list becomes the blueprint for automation.

---

## 3. Choose Free Tools That Fit

| Step | Tool | Why It Works |
|------|------|--------------|
| 1 | **Google Drive** (or **Dropbox**) | Stores files online, triggers available via Zapier’s free plan. |
| 2 | **Google Sheets** | Built‑in formulas and scripting (Apps Script). |
| 3 | **Google Apps Script** | Free, JavaScript‑based, integrates with Sheets. |
| 4 | Same as Step 2 | No extra cost. |
| 5 | **Gmail** + **Google Apps Script** | Send emails programmatically. |

*Alternative stack*: If you prefer command‑line tools, use **Python** (free) with **pandas** for data wrangling, and **smtplib** for emailing.

---

## 4. Build the Automation

### 4.1. Google Sheets + Apps Script

1. **Upload** the raw CSV to a folder in Google Drive.
2. In the folder, set a **Google Apps Script** trigger:  
   ```javascript
   function onOpen(e) {
     // Runs when the sheet is opened
   }
   ```
3. Write a script that:
   - Reads the CSV file.
   - Uses `SpreadsheetApp.getActiveSpreadsheet()` to clean data (e.g., `removeDuplicates()`, `replaceText()`).
   - Saves the cleaned sheet to a new file.
4. Add another function to send an email:
   ```javascript
   function sendReport() {
     var file = DriveApp.getFileById('cleanedFileId');
     var email = "manager@example.com";
     GmailApp.sendEmail(email, "Weekly Sales Report", "See attached.", {
       attachments: [file.getAs(MimeType.CSV)],
       name: "Auto‑Reporter"
     });
   }
   ```
5. Set a **time‑based trigger** (e.g., Friday 9 AM) to run `sendReport()` automatically.

### 4.2. Python Alternative

```python
import pandas as pd
import smtplib
from email.message import EmailMessage

# Load CSV
df = pd.read_csv('sales_raw.csv')

# Clean data
df = df.drop_duplicates()
df['Total'] = df['Qty'] * df['Price']

# Save cleaned file
df.to_csv('sales_cleaned.csv', index=False)

# Email
msg = EmailMessage()
msg['Subject'] = 'Weekly Sales Report'
msg['From'] = 'auto@example.com'
msg['To'] = 'manager@example.com'
msg.set_content('Please find the cleaned sales data attached.')

with open('sales_cleaned.csv', 'rb') as f:
    msg.add_attachment(f.read(), maintype='text', subtype='csv', filename='sales_cleaned.csv')

with smtplib.SMTP('smtp.gmail.com', 587) as s:
    s.starttls()
    s.login('auto@example.com', 'app_password')
    s.send_message(msg)
```

Run the script with a simple cron job (`0 9 * * 5`) to execute every Friday at 9 AM.

---

## 5. Test, Iterate, and Document

1. **Run the workflow once manually** to catch errors.
2. **Check logs** (Apps Script has a built‑in logger; Python scripts can write to a log file).
3. **Adjust thresholds** (e.g., duplicate removal logic) until the output matches the manual process.
4. **Document the steps** in a Markdown file so you or a teammate can replicate the setup later.

---

## 6. One Honest Limitation

**Scalability vs. Reliability.** Free tools often come with quotas (e.g., Google Apps Script has a 6‑minute execution limit per run). If your data grows beyond those limits, the automation will fail or need to be split into smaller chunks. In that case, you’ll either need to upgrade to a paid plan or switch to a more robust, albeit free‑tier‑limited, cloud platform.

---

## 7. Final Thoughts

Zero‑cost automation is entirely achievable when you:

- Break down the task into discrete, repeatable steps.
- Leverage cloud services that offer generous free tiers.
- Write scripts that handle errors gracefully.
- Schedule runs automatically.

The result? A reliable, hands‑off workflow that frees up at least 30 minutes a week for more strategic work—without adding to your budget. Happy automating!
