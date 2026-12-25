# Automation side hustles

# Automation Side Hustles I've Actually Run (And What Each Paid)

I started automating things to save my own time: Excel macros, then shell scripts, then full pipelines. At some point I realized the same skills other people needed were sitting on my hard drive unused. This is a breakdown of the automation side hustles I've run, with real numbers, so you can decide which fits your skills and tolerance for maintenance.

## The three categories that actually pay

Almost every paid automation gig I've done falls into one of three buckets:

1. **Workflow glue** — connecting apps that don't talk to each other (Zapier, Make, n8n).
2. **Browser automation / RPA** — driving a website or desktop app a human currently clicks through manually.
3. **Custom scripts** — Python (or Node) doing data transformation, scraping, or scheduled jobs.

Each has a different income ceiling, different fragility, and different client relationship. I'll go through them in order of how I'd recommend starting.

## 1. Workflow glue (best entry point)

This is connecting SaaS tools: form submission → CRM → Slack notification → email sequence. The tools are visual, clients understand them, and you can deliver in an afternoon.

**Real example:** A real estate agent was copying leads from a Facebook Lead Form into a Google Sheet, then texting himself. I built a Make.com scenario: lead form → Airtable (with dedup on phone number) → SMS via Twilio → Slack ping to his assistant. Setup fee: $400. Monthly maintenance retainer: $80/mo for break-fix and small changes.

Time spent: about 7 hours including a 45-minute onboarding call. The retainer is the part that matters long-term — more on that below.

**Tools:** Make.com (my preference over Zapier for complex logic), Zapier (easier to hand off to non-technical clients), Airtable, Google Sheets, Twilio, Slack webhooks.

**Pricing rule I follow:** charge a setup fee that covers your time at a rate you'd be happy with, then a small monthly retainer. Never do pure hourly for small glue work — clients will micromanage the minutes.

## 2. Browser automation / RPA

This is where a real human currently logs into a portal, downloads files, clicks through 8 screens, and copies numbers into a spreadsheet. You replace that with a script.

**Real example:** A small accounting firm had a staff member spend 4 hours every Monday downloading invoice PDFs from a supplier portal and renaming them by vendor + date. I wrote a Playwright script that logged in, navigated to the invoices section, filtered by "last 7 days," downloaded each PDF to a dated folder, and wrote a manifest CSV. Delivered as a scheduled task on a cheap VPS. Setup fee: $600. No retainer — I charged $150 for each "portal update" fix.

**Tools:** Playwright (my default now; far more reliable than Selenium for modern SPAs), Puppeteer, Python with `playwright` async API, a cheap $5/mo VPS or a GitHub Actions cron.

**The honest caveat:** this category is fragile. The moment the supplier redesigns their portal, your script breaks. I only take these gigs when the client has a stable portal and agrees to pay per-fix. If you price them as "set and forget," you'll end up doing free support calls at 10pm.

## 3. Custom Python scripts

Highest ceiling, highest skill requirement. Data extraction, transformation, scheduled reporting, API integrations that don't have no-code connectors.

**Real example:** A logistics company received 200+ PDF delivery notes per week from a partner. A clerk was reading each one and typing weight, date, and reference number into a spreadsheet. I built a pipeline: watch a folder → extract text with `pdfplumber` → parse fields with regex → validate against a known reference list → append to a Google Sheet via API → move the PDF to an archive folder. Setup fee: $1,200. Took about 18 hours including the regex edge cases (which is where all the time goes).

**Tools:** `pdfplumber`, `pandas`, `requests`, `schedule` or cron, Google Sheets API, Docker for deployment if the client wants it self-hosted.

**Where the time actually goes:** the happy path takes 2 hours. The edge cases — malformed PDFs, duplicate references, missing fields, encoding issues — take the other 16. Price accordingly, and build a "rejected rows" log so the client can see what failed
