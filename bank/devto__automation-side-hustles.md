# Automation side hustles

# Three Automation Side Hustles I Actually Run (And What They Pay)

The first automation I sold was a Google Apps Script that copied Typeform submissions into a Google Sheet and posted a summary to a Slack channel. I charged $150. It took me four hours to build, and the client paid me within two days of delivery. That was the moment I stopped treating automation as a hobby and started treating it as a service.

Over time, I narrowed my side hustle down to three repeatable offerings. Each one solves a boring, repetitive problem that small business owners are willing to pay to remove. Here is how I build them, what I charge, and where the catches are.

## 1. The Lead Router

Small businesses often collect leads through a form, but someone still has to copy-paste those leads into a CRM or email them to a salesperson. I automate that hand-off.

**Tools:** Typeform (or Tally), Google Sheets, Google Apps Script, Slack incoming webhooks.

**Steps:**
1. Build a form that captures name, email, company, and budget.
2. Connect the form to a Google Sheet as the destination.
3. Write an Apps Script trigger that fires on every new form submission.
4. In the script, append the row to a "Leads" tab, then send a formatted message to a Slack channel using the webhook URL.
5. Add a second tab that logs whether the lead was contacted, so the client has a lightweight CRM without paying for Salesforce.

**Pricing:** $250 flat setup fee. Optional $40/month for monitoring and minor tweaks.

## 2. The Invoice Follow-Up Bot

Freelancers and agencies often forget to chase unpaid invoices. I built a script that scans a spreadsheet of outstanding invoices and sends polite reminder emails automatically.

**Tools:** Google Sheets, Gmail API (via Apps Script), Google Calendar for date tracking.

**Steps:**
1. Maintain a sheet with columns: client email, invoice number, amount due, due date, last reminder sent, status.
2. Write an Apps Script that runs daily at 9:00 AM.
3. The script filters rows where `due date < today` and `status != paid`.
4. It sends a Gmail draft using the GmailApp service, cc’ing the business owner.
5. After sending, it updates the "last reminder sent" column so the same client does not get spammed twice in one week.

**Pricing:** $350 setup fee. $60/month if I host the script and monitor delivery errors.

## 3. The Scheduled Social Cross-Poster

Some clients want the same short update posted to LinkedIn, X (Twitter), and a Facebook page without logging into three accounts every morning. I wrote a scraper-style bot that handles the publishing.

**Tools:** Python, Playwright, AWS Lambda (or a $6/month VPS), environment variables for credentials.

**Steps:**
1. Store the text and optional image URL in a JSON file or Airtable base.
2. Write a Python script using Playwright to launch a headless browser, log into each platform with session cookies, and publish the post.
3. Wrap the script in a Lambda function triggered by CloudWatch Events, or run it via cron on a small VPS.
4. Add error logging to a file or SNS topic so I know immediately if a login selector changes.
5. Rotate session cookies monthly to avoid triggering platform security flags.

**Pricing:** $500–$800 depending on how many platforms. $80/month for hosting and maintenance.

## How I Find Clients

I do not run ads. I post screenshots of the output (with client names blurred) on my personal site and in niche Slack communities where small
