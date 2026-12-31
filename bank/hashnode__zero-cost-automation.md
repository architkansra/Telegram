# Zero-cost automation

# Zero‑Cost Automation

I have built a fully automated workflow without spending a single dollar. Below is the step‑by‑step setup that anyone can replicate, using only free tools.

## 1. Define the task

I needed to pull new leads from a public CSV file on a partner’s website, extract the email address, and add each record to a Google Sheet for later outreach.

## 2. Create the data source

- I used **wget** to download the CSV file directly from the URL.  
- The command `wget -O leads.csv https://example.com/leads.csv` stores the file locally.

## 3. Parse and clean the data

- I wrote a short **Python 3** script (no external libraries) that reads the CSV, removes empty rows, and writes a clean version to `clean_leads.csv`.  
- The script processes 500 rows in under 2 seconds on my laptop.

## 4. Automate the upload to Google Sheets

- I opened **Google Apps Script** (free with a Google account) and created a function `importLeads()`.  
- The function uses `SpreadsheetApp.openById('SPREADSHEET_ID')` to open the target sheet, then reads `clean_leads.csv` from a public URL (hosted on GitHub) and appends each row with `sheet.appendRow([email, name, ...])`.  
- I set a **time‑driven trigger** to run the script every hour. The trigger itself is free and runs without any additional cost.

## 5. Notification step

- Inside the same script, I added `MailApp.sendEmail('my@email.com', 'New leads imported', 'X rows added')` to get an email each time the job finishes.  
- This gives me immediate feedback without needing to check the sheet manually.

## 6. Monitoring and error handling

- I wrapped the main logic in a `try…catch` block. If the download fails, the script writes the error to a log file in Google Drive, so I can troubleshoot later.  
- The log file is updated automatically, keeping a history of successes and failures.

## 7. Tools and costs

| Tool | Free tier limits | My usage |
|------|------------------|----------|
| wget | Unlimited (local) | 1 download per hour |
| Python 3 | Unlimited (local) | 500 rows per run |
| Google Apps Script | 100 MB storage, 90 min execution per day | < 5 min per run |
| GitHub (public repo) | Unlimited public storage | 1 MB CSV file |
| Email (Gmail) | 500 k messages/month | < 10 messages per day |

All components are free, so the total monthly cost is **$0**.

## 8. One honest limitation

The biggest trade‑off is the **hourly trigger cadence**. Because the free time‑driven trigger can only run once per hour, I miss any changes that occur more frequently. If I need sub‑hourly updates, I would have to resort to a paid service or a self‑hosted server, which introduces cost.

## 9. Summary of steps

1. Download the source CSV with `wget`.  
2. Clean the data using a lightweight Python script.  
3. Host the cleaned file on a public URL (GitHub).  
4. Write a Google Apps Script that reads the file and appends rows to a Google Sheet.  
5. Set a hourly trigger for the script.  
6. Add an email notification for completion.  
7. Log any errors to a Drive file for later review.
