# Automation side hustles

# Three Automation Side Hustles I Actually Run (And What They Pay)

I started automating other people's busywork because I was tired of doing my own. Two years in, the automations became the business. Here are three that still work, with real numbers.

## 1. Lead enrichment for local service businesses

A roofer or dentist gets a name and phone number. I turn that into a full profile: company, revenue estimate, social profiles, review count, and a personalized first line for outreach.

**The stack:** Apify for scraping, Clay for waterfall enrichment, OpenAI for the first line, delivered as a CSV or pushed into their CRM via Make.com.

**Pricing:** $0.35–$0.80 per lead depending on volume. One client sends me 600 leads a month, which is roughly $300/month for about four hours of my time total.

**The honest part:** Enrichment data decays fast. A lead list from eight months ago is worth maybe 60% of a fresh one. I build refresh cycles into every contract so I'm not reselling stale data.

## 2. Invoice and receipt reconciliation

Small agencies and freelancers lose hours chasing receipts. I built a pipeline that watches a Gmail label, extracts line items with a vision model, matches them against bank transactions pulled via Plaid, and drops a categorized spreadsheet into Google Drive every Sunday.

**The stack:** Gmail API, Plaid, GPT-4o for extraction, Make.com for orchestration, Google Sheets output.

**Pricing:** $150/month flat per client. Five clients is $750/month. Setup takes about a weekend per client because every bank labels transactions differently.

**The honest part:** This one breaks silently. A bank changes its CSV format and suddenly two weeks of data is miscategorized. I now run a weekly sanity check: total expenses this month versus last. If the delta is over 30%, something broke.

## 3. Social listening for niche B2B brands

I monitor Reddit, X, and a handful of industry forums for mentions of a client's product category, then draft a response the founder can post manually. I do not auto-post. Auto-posting kills trust and gets accounts banned.

**The stack:** Apify scrapers on a cron, a filtering step in Python, Claude for draft replies, delivered as a daily digest in Slack.

**Pricing:** $400/month per client. I cap it at six clients because the drafts need a human read before sending, and that read is the value.

**The honest part:** This is the least passive of the three. It looks automated from the outside, but the judgment call on whether to reply is still mine every morning.

## What I'd tell someone starting

Pick one workflow you already do manually for yourself. Automate that first, on your own data, with no client. If it saves you four hours a week, someone will pay you to do it for them. If it doesn't save you time, it's not a business yet.

The tools matter less than the boring parts: error handling, retries, logging, and a way to know when something failed. Most of my code is defensive. The "smart" part is a few lines calling an API.

Start with Make.com or n8n, not a custom backend. Move to code only when you hit a wall the no-code tool can't solve. I wasted three months building a service in Python that Make.com handled in an afternoon.
