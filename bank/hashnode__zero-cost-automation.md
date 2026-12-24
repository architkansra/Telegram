# Zero-cost automation

# Zero-Cost Automation for Online Earnings: My Free-Tool Stack

I once paid $49 a month for a workflow platform before I mapped out exactly which tasks actually needed paid features. The answer was almost none. I rebuilt the entire system using free tiers, open-source tools, and a few scripts, and it has run for months without a single invoice.

Here is how I set up zero-cost automation, the specific tools I use, and where the trade-offs show up.

## The Core Stack

I rely on four free layers:

1. **Google Apps Script** — free with a Google account. It reads and writes Google Sheets, sends Gmail, and triggers on time or form submissions.
2. **GitHub Actions** — 2,000 free minutes per month for private repositories, unlimited for public ones. It runs scheduled jobs and can call APIs.
3. **Make.com** — free tier allows 1,000 operations per month. It connects apps without writing glue code.
4. **Telegram Bot API** — completely free. I use it for instant alerts when automation events happen.

For storage and logic, I use a Google Sheet as the database and a Notion free workspace as a lightweight CRM. Hosting for any small webhooks or landing pages goes on GitHub Pages or Netlify’s free tier.

## A Concrete Workflow Example

I automate lead follow-up for a niche affiliate site. The process runs end to end at zero cost:

**Step 1: Capture**  
A Google Form collects visitor emails and interests. Responses land in a linked Google Sheet.

**Step 2: Instant alert**  
An Apps Script bound to the sheet triggers on every new form submission. It formats the lead details and sends a message to my private Telegram bot. I get notified within seconds without checking email.

**Step 3: Enrichment and scheduling**  
A GitHub Action runs once per day. It pulls new rows from the sheet via the Google Sheets API, checks a public directory for matching merchant programs, and writes the best-fit offer URL into a second sheet column. The action uses a personal access token and finishes in under two minutes.

**Step 4: Follow-up sequence**  
A Make scenario watches the enriched sheet. If a lead has not been emailed and three days have passed since capture, Make sends a Gmail draft through the Gmail module. The scenario marks the row as “contacted” so it does not run again.

Total monthly cost: $0. Total operations: roughly 400 form submissions, 300 Make operations, and 60 GitHub Action minutes. All comfortably inside free limits.

## Specific Numbers I Track

- **Form submissions per month:** ~400  
- **Make operations used:** ~300 of 1,000  
- **GitHub Actions minutes used:** ~60 of 2,000  
- **Telegram alerts sent:** one per lead, zero cost  
- **Time to build the first version:** one afternoon, plus one evening to debug the API auth

## The Honest Limitation

Free tiers have hard ceilings, and they are silent until you hit them. If a month brings more than 1,000 Make operations, the scenario pauses until the next cycle. Leads captured during the pause sit untouched unless I manually intervene. I accept that trade-off because the cost is zero, but I do not rely on this system for time-critical campaigns where a missed follow-up means lost revenue.

## How to Start Without Spending Money

1. Create a Google Form and connect it to a new Google Sheet.  
2. Open Apps Script from the sheet (Extensions > Apps Script), write a simple `onFormSubmit` function, and connect it to a Telegram bot token
