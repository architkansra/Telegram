# Automation side hustles

# How I Built a $2,000/Month Automation Side Hustle Without Quitting My Job

I charge $450 to move data from a Typeform into a Google Sheet every time someone submits an application. The setup takes me about three hours. The client pays once for the build, then $50 a month so I keep the connection alive. That is the core of my automation side hustle: find a manual task a business repeats daily, connect two apps they already use, and charge for the time they get back.

Here is how I do it, what I charge, and where it breaks.

## The model that works

I do not build custom software. I glue existing tools together. My stack is intentionally boring because boring tools break less and clients already know how to log in.

- **Make.com** (formerly Integromat): the orchestration layer. I use it for 90% of builds because the visual scenario editor lets me show a client exactly how data moves.
- **Zapier**: only when a client insists on it or when I need a one-off app integration that Make does not support.
- **Airtable**: the lightweight database for lead trackers, inventory logs, and client dashboards.
- **Google Workspace**: Sheets, Docs, Gmail, and Drive as the source and destination for most data.
- **Python + Playwright**: for the rare jobs that need browser automation, like scraping a vendor portal that has no API.

## Three repeatable side-hustle offers

### Offer 1: Lead intake automation
A service business collects inquiries through Typeform or Tally. Someone on their team copies each submission into a spreadsheet and Slacks the sales rep.

I build this:
1. Typeform submission triggers a Make scenario.
2. Make creates a row in Airtable with the lead name, email, service interest, and timestamp.
3. Make sends a Slack message to the sales channel with a link to the Airtable record.
4. Make sends a Gmail confirmation to the lead using a template I draft with the client.

**Price:** $350–$600 setup, $40–$80/month maintenance.  
**Build time:** 3–5 hours.

### Offer 2: Invoice filing
A freelancer or agency downloads PDF invoices from email, renames them, and uploads them to a client folder in Google Drive or Dropbox.

I build this:
1. Gmail watches for emails from a specific sender with the subject line "Invoice."
2. Make downloads the attachment to Google Drive.
3. Make logs the filename, date, and amount in a Google Sheet.
4. Make sends a Slack notification: "Invoice from Acme Corp saved."

**Price:** $500–$900 flat.  
**Build time:** 4–6 hours.

### Offer 3: Content cross-posting
A creator publishes to an RSS feed or a blog and manually copies the link to Twitter, LinkedIn, and a newsletter.

I build this:
1. RSS feed or WordPress webhook triggers Make.
2. Make formats the post for each platform (character limits, image handling, hashtags).
3. Make posts to Twitter and LinkedIn via their APIs.
4. Make drafts the newsletter email in Mailchimp or ConvertKit but does not send it—human approval stays in the loop.

**Price:** $200–$400 setup, $30–$60/month.  
**Build time:** 2–3 hours.

## A real build, step by step

Here is the exact flow for a lead intake automation I completed last month for a landscaping company.

**Step 1: Capture the manual process.**  
I sat with the owner while she processed three submissions. She
