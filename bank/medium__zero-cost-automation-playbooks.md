# Zero-cost automation playbooks

# The Zero-Cost Automation Stack I Actually Run (And Where It Breaks)

I run a small service business with no employees and no software budget. Every recurring task either gets automated or gets dropped. Over the past three years I have tested roughly forty automation tools and settled on a stack that costs me nothing in cash and about four hours a week in maintenance. This is the exact playbook.

## The Four Layers That Matter

I think about automation in four layers: triggers, logic, actions, and verification. Miss verification and you will not trust the system. Miss logic and you will build brittle chains that break on the first edge case.

**Layer 1 — Triggers.** A trigger is the event that starts everything. In my stack, triggers come from three places: Gmail labels, Google Calendar events, and new rows in a Google Sheet. I do not use complex webhook infrastructure. Webhooks are powerful and they are also the first thing that breaks at 2 AM when a payload format changes. Gmail labels and sheet rows are boring, and boring is what you want at 2 AM.

**Layer 2 — Logic.** This is where most people overcomplicate things. My logic layer is Google Apps Script. It is free, it runs on Google's servers, it has access to every Google Workspace API, and it does not require me to host anything. I have a single script file with about 2,400 lines of JavaScript that handles nine distinct workflows. Is it elegant? No. Does it run? Yes.

**Layer 3 — Actions.** Actions are the things that actually happen: sending an email, creating a task, appending a row, posting a message. I route actions through three tools:

- **Google Apps Script** for anything inside Google Workspace (Gmail, Sheets, Calendar, Drive)
- **IFTTT** free tier for simple external integrations (Slack, Trello, Dropbox)
- **n8n self-hosted** on a free Oracle Cloud instance for anything requiring conditional branching or API calls to services without native integrations

**Layer 4 — Verification.** Every automation writes a log row to a single "Audit" Google Sheet with a timestamp, workflow name, status, and error message. A separate script reads that sheet every morning at 7 AM and emails me a summary. If anything shows status "error," I fix it before starting real work. This is the layer most people skip, and it is the reason most people abandon automation after the first failure.

## Playbook 1: Lead Intake to First Response

**The problem:** A potential client fills out a contact form on my site. The form goes to my email. I used to check email manually and respond within a few hours. Now the response goes out in under ninety seconds.

**The stack:**

1. Form submission (Tally, free tier) sends an email to a dedicated Gmail address with a subject line starting with "LEAD:"
2. A Gmail filter auto-labels it "NewLead" and skips the inbox
3. Apps Script runs every five minutes, searches for unread messages labeled "NewLead"
4. Script parses the email body for name, email, and project description using regex (not AI — regex is free and deterministic)
5. Script creates a row in "Leads" sheet with the parsed data and a timestamp
6. Script sends a templated reply email from my Gmail account with a Calendly link and a brief qualification question
7. Script labels the original email "Processed" so it is not picked up again

**Time saved:** About four minutes per lead. With twelve to fifteen leads per week, that is roughly an hour weekly.

**Failure mode:** If someone's email has a different format (some forms send HTML, some send plain text), the regex misses fields. My fix is a fallback: if parsing fails, the script sends me a Slack message via IFTTT with the raw email and I handle it manually. This happens about once a month.

## Playbook 2: Invoice Follow-Up

**The problem:** Chasing unpaid invoices is the most demoralizing task in freelancing. I used to do it manually and hated every second.

**The stack:**

1. When I send an invoice (via Google Doc template), I add a row to "Invoices" sheet with client name, amount, due date, and status "Sent"
2. A daily Apps Script checks all rows where status is "Sent" and due date is within three days
3. For invoices three days before due: script sends a polite reminder email
4. For invoices one day past due: script sends a firmer follow-up
5. For invoices seven days past due: script sends a final notice and flags the row red
6. Every action logs to the Audit sheet

**Time saved:** About thirty minutes per week. More importantly, it removed the emotional labor entirely. The script does not feel awkward about asking for money. I did.

**Failure mode:** One client replied to an automated follow-up saying "I already paid this, check your bank." The script had no way to know. I added a "Paid" status column and a manual step: when payment hits my bank, I mark the row "Paid" and the script stops. This is a two-second action per invoice. Full automation here would require bank API access, which I do not have for free. This is the honest trade-off.

## Playbook 3: Content Pipeline

**The problem:** I write articles for my own site and need a consistent publishing rhythm without spending money on a CMS subscription.

**The stack:**

1. I write drafts in Google Docs inside a "Drafts" folder
2. An Apps Script runs every Sunday evening and checks for docs with status "Ready" in the document properties
3. For each ready doc, the script:
   - Extracts the title and body
   - Creates a new file in my site's GitHub repo via the GitHub API (free)
   - Triggers a GitHub Pages build
   - Moves the Google Doc to an "Published" folder
   - Logs the URL in a "Content Log" sheet
4. IFTTT posts the URL to my Slack channel so I can share it manually on social

**Time saved:** About twenty minutes per article in manual file management.

**Failure mode:** GitHub API rate limits are generous (5,000 requests per hour) but if I batch-publish multiple articles at once, I have hit the limit. My fix is sequential processing with a two-second delay between API calls. It is slow but it has
