# Automation side hustles

# Three Automation Side Hustles I Run With Python and Google Sheets

I started selling small automations after I built one to handle my own freelance invoicing. The first version was a 40-line Python script that pulled time entries from a CSV, calculated totals, and emailed a PDF to my client. It took me two hours to write and saved me four hours every month. When I showed it to another freelancer, they offered to pay me to build the same thing for their business. That was the moment I realized people will pay for boring problems solved reliably.

Here are the three automation side hustles I have run, including the exact tools, time investment, and pricing I used.

## 1. Lead list cleanup and enrichment

Small businesses often export messy spreadsheets from LinkedIn, trade shows, or old CRMs. The data has duplicates, missing email addresses, and inconsistent job titles. I built a script that accepts a CSV, deduplicates rows, validates email formats, and appends publicly available company details.

**Tool stack:** Python, pandas, Google Sheets API, an email verification API, GitHub Actions  
**Time to build first version:** 8 hours  
**What I charged:** $350 per list of up to 2,000 rows  

**Steps:**
1. Accept a CSV export from the client.
2. Load it with pandas and remove exact duplicate rows.
3. Run each email through a verification API to catch bounces.
4. Append company name and industry where the field is blank.
5. Output a clean Google Sheet and share it with the client.

I scheduled the script with GitHub Actions so it could re-run whenever the client dropped a new file into a specific folder.

## 2. Cross-posting content from RSS to social media

Creators often publish to a blog and then manually copy links to Twitter, LinkedIn, and a newsletter. I automated the hand-off so a new blog post triggers posts across channels without manual copy-pasting.

**Tool stack:** Make (formerly Integromat), RSS feed, Twitter API, LinkedIn API, SendGrid  
**Time to build first version:** 5 hours  
**What I charged:** $250 setup plus $50 per month for monitoring  

**Steps:**
1. Connect the client's blog RSS feed as the trigger.
2. Map the post title, URL, and featured image to each platform.
3. Format the text differently for Twitter (short) and LinkedIn (longer).
4. Send a notification email to the client after each successful run.
5. Add an approval step so nothing posts without a human click.

This one runs on a schedule and checks for new items every 15 minutes.

## 3. Invoice payment reminders

Freelancers hate chasing late invoices. I built a system that reads unpaid invoices from a spreadsheet or accounting export and sends polite reminder emails on day 7, day 14, and day 30.

**Tool stack:** Google Apps Script, Gmail API, Google Sheets  
**Time to build first version:** 4 hours  
**What I charged:** $200 setup plus $75 per month  

**Steps:**
1. Import unpaid invoices into a Google Sheet with columns for client email, amount, due date, and last reminder sent.
2. Write a Google Apps Script that checks the due date against today's date.
3. Send a templated email when the invoice is 7, 14, or 30 days overdue.
4. Log the reminder date in the sheet so the same client is not emailed twice.
5. Add a menu item in the sheet so the user can run it manually or on a timer.

## How to get your first client

Pick one boring task you already do yourself.
