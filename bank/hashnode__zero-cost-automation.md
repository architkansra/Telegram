# Zero-cost automation

# Zero-Cost Automation: My Free-Tool Stack for Online Earnings

I automate parts of my online earning system using only free tools. I have not paid for a subscription to run these workflows. The setup relies on combining services with generous free tiers so that data moves between them without manual copying.

Here is the stack I use and the exact workflow I built with it.

## The tools

- **Google Forms** — intake form with unlimited submissions.
- **Google Sheets** — destination for form responses; acts as the database.
- **Google Apps Script** — free serverless scripting environment attached to the sheet.
- **Airtable free plan** — stores up to 1,000 records per base; used as a lightweight CRM.
- **GitHub Actions free tier** — runs scheduled jobs on public repositories within the monthly compute allowance.
- **Make free tier** — connects apps with up to 1,000 operations per month.

None of these require a credit card to start.

## The workflow: form lead to outreach task

I use this to capture inbound interest and turn it into a follow-up task without touching the data twice.

**Step 1: Build the intake.**  
Create a Google Form with fields for name, email, website, and budget range. Set the response destination to a new Google Sheet. Every submission lands as a new row.

**Step 2: Add the watcher script.**  
Open the sheet, go to Extensions > Apps Script, and paste a script that triggers on form submit. The script reads the new row, formats a short message, and sends a POST request to Airtable’s API to create a record in a leads base. It also sends an email notification to me using GmailApp. The entire script is under 60 lines and runs on Google’s servers for free.

**Step 3: Schedule the cleanup.**  
I use a GitHub Actions workflow file that runs once daily. It checks the Airtable base for records older than seven days with no status update and moves them to a "cold" view. This keeps the active base under the 1,000-record free limit.

**Step 4: Route approved leads.**  
When I change a record’s status to "approved" in Airtable, a Make scenario watches for that change. It sends the lead’s details to my email drafts folder and logs the handoff in a separate sheet. I review and send the outreach manually.

## Numbers I track

- Form submissions: unlimited on the free tier.
- Airtable records: capped at 1,000 per base, which is why the daily cleanup matters.
- Make operations: 1,000 per month on the free plan; my scenario uses roughly 40 per month.
- Apps Script execution time: stays well under the daily free quota because each trigger processes one row.
- Setup time: about two hours the first time; under ten minutes to duplicate for a new offer.

## The honest limitation

Free tiers mean you do not get priority support, and if a service changes its free limits or bans your account, the automation breaks with no recourse. I keep a manual spreadsheet backup of all leads so a single platform change cannot erase the pipeline.

## How to start

Pick one repetitive task in your earning system—form intake, link tracking, or social posting—and map the data movement between two free tools. Build the trigger first, test it with one submission, then add the second tool. Expand only after the first connection runs without errors for a full cycle.
