# Automation side hustles

# Automation Side Hustles: A Repeatable Playbook

I started my first automation side hustle with a $19 Zapier plan and a spreadsheet of 400 leads. The client paid me $500 to stop manually copying data from web forms into their CRM. That took me four hours to build and runs without me touching it.

Since then I have sold small automations to solo founders, agencies, and local service businesses. The work always follows the same shape: find a repetitive manual task, connect two tools the client already pays for, and hand them a system that works without daily attention.

## The stack I actually use

I do not build custom software for these clients. I glue existing tools together. My standard stack costs less than $100 per month in total tool fees, and most clients already own at least half of it.

- **Make** (formerly Integromat): the main workflow builder. I use it when I need multiple steps, filters, or math between apps. The free tier handles many starter automations; the Core plan covers most client work.
- **Zapier**: simpler two-step connections when the client wants to edit the workflow themselves later. Easier interface, higher price per task.
- **Airtable**: lightweight database for storing leads, inventory, or job records. Clients can view and edit it like a spreadsheet.
- **Google Sheets**: fallback when the client refuses to learn Airtable. Slower at scale, but universally understood.
- **Python**: only when I need to scrape a site or parse unstructured text that no connector handles. I keep these scripts under 100 lines so they remain maintainable.

## Three repeatable service models

I have sold the same three patterns repeatedly. Each one takes under a day to build and sells for a flat project fee plus an optional monthly maintenance retainer.

### 1. Lead enrichment and routing
A web form submission arrives. The automation looks up the company domain, appends company size and industry, scores the lead, and routes it to the right salesperson in the CRM. Slack notifies the owner if the score is above a threshold.

Tools: Typeform or Tally → Make → Clearbit or Hunter → HubSpot or Pipedrive → Slack.
Typical project fee: $600–$1,200.
Optional retainer: $100–$200 per month for monitoring and error fixes.

### 2. Content cross-posting
A client publishes a blog post or YouTube video. The automation pulls the title, URL, and thumbnail, then formats platform-specific posts for LinkedIn, X, and a newsletter. The client reviews drafts in Airtable before anything goes live.

Tools: RSS feed or YouTube API → Make → Airtable (approval queue) → LinkedIn API, X API, MailerLite.
Typical project fee: $800–$1,500.
Optional retainer: $150–$300 per month.

### 3. Invoice reconciliation
A client downloads CSVs from their payment processor and bank, then matches them by hand. The automation imports both files, matches transactions by amount and date, flags mismatches, and exports a clean summary.

Tools: Google Drive or Dropbox → Make → Google Sheets → email summary.
Typical project fee: $500–$1,000.
Optional retainer: $75–$150 per month.

## A concrete build: lead routing

Here is the exact sequence I use for a lead enrichment automation:

1. Create a Typeform that captures name, email, company, and website.
2. Connect Typeform to Make using a webhook trigger.
3. Add an HTTP module to query Clearbit with the email address. Capture company name, employee count, and industry.
