# Zero-cost automation

# Zero-Cost Automation: Building Production Workflows Without Spending a Dollar

I've spent the last three years automating everything from invoice processing to social media scheduling without paying for a single SaaS subscription. My monthly tool bill is exactly $0. Here's how I do it, where it breaks, and what I'd do differently if I started over.

## The Stack That Costs Nothing

**Core orchestration:** n8n self-hosted on a $5/month DigitalOcean droplet (I count this as infrastructure, not tooling — you likely already have a server somewhere). If you don't, Oracle Cloud Free Tier gives you 4 ARM cores and 24GB RAM permanently free. That runs n8n, PostgreSQL, and Redis with room to spare.

**API layer:** Cloudflare Workers free tier — 100,000 requests/day, no cold starts, global edge. I use this for webhook receivers, rate-limited API proxies, and lightweight transformations.

**Data storage:** 
- PostgreSQL (on that same droplet) for relational data
- Redis for queues, caching, rate limiting
- Google Sheets API as a free, collaborative database for non-technical stakeholders — 500 requests/100 seconds per project, which handles surprising volume if you batch writes

**Monitoring:** Uptime Kuma (self-hosted) + n8n's built-in execution logs. I push critical alerts to a private Discord webhook — free, instant, searchable.

## A Real Workflow: Invoice → Notion → Accounting → Slack

This runs 40-60 times monthly for my consulting business. Zero manual steps after setup.

### Step 1: Email Trigger
n8n IMAP node watches a dedicated `invoices@` address. Filters: subject contains "Invoice" OR "Receipt", has attachment, from known vendors. Runs every 5 minutes.

### Step 2: PDF Extraction
Attachment → `pdf-parse` npm package (runs in n8n's Function node) → extracts vendor, date, amount, line items. Accuracy: ~92% on standard formats. I keep a vendor-specific regex map in a JSON config file for the weird ones.

### Step 3: Deduplication
SHA256 hash of PDF content → Redis SET with 90-day TTL. If exists, stop. Prevents double-processing when vendors resend.

### Step 4: Enrichment
Vendor name → internal Notion database (via Notion API, free personal plan) → lookup project code, category, tax treatment. Notion API rate limit: 3 requests/second. I batch with 500ms delays.

### Step 5: Dual Write
- **Notion:** Creates page in "Expenses" database with file attachment, structured properties
- **Google Sheets:** Appends row to "Accountant Export" sheet — columns: Date, Vendor, Amount, Category, Project, PDF Link (Notion public URL)

### Step 6: Notification
Slack webhook to #finance channel: "📄 New invoice: Acme Corp — $2,400 — Project: Website Redesign — [View in Notion](link)"

### Step 7: Archive
Original email → Gmail label "Processed/Invoices" → move from Inbox. n8n Gmail node handles this natively.

**Total runtime:** 15-45 seconds per invoice. **Failure rate:** ~3% (almost always PDF parsing edge cases). Failed executions sit in n8n's error queue — I review weekly, adjust regex, replay.

## The Hidden Costs Nobody Mentions

**Time to first working workflow:** ~20 hours for someone comfortable with APIs and JSON. My first invoice workflow took 6 hours. The fifth took 45 minutes.

**Maintenance tax:** API changes break things. Notion changed their property format once — broke 3 workflows. Google Sheets API deprecated v3 — 2 days of migration. I budget 2-3 hours/month for "it stopped working" investigations.

**Debugging visibility:** n8n's execution log is good but not great. No distributed tracing. When a 5-step workflow fails at step 4, you see the error but not the full context of steps 1-3 without clicking through each. I've started logging structured JSON to a dedicated PostgreSQL table for post-mortems.

**The scaling ceiling:** This stack handles ~500 executions/day comfortably. Beyond that, the single droplet becomes a bottleneck — n8n's queue worker competes with PostgreSQL for RAM. At ~1,000/day, I'd need to separate services or upgrade the droplet. That's the inflection point where $0 tooling starts costing engineering time.

## One Honest Limitation

**You become the vendor.** When Zapier goes down, you tweet. When your n8n instance OOMs at 3 AM because a vendor sent a 50MB PDF, you wake up. There's no support tier, no SLA, no "someone else fixes it."

I mitigate this with: 
- Automated daily backup of n8n workflows + PostgreSQL to Backblaze B2 (~$0.15/month)
- Health check workflow that pings every critical endpoint every 15 minutes, alerts Discord on failure
- Documentation in Notion: every workflow has a "runbook" page with common failures and fixes

But fundamentally, **you own the reliability.** If that trade-off scares you, pay for Zapier/Make/n8n Cloud. The $0 path is only cheaper if your time is cheaper than their pricing — or if you value the control more than the convenience.

## What I'd Build Next

A self-hosted n8n template marketplace. Currently I copy-paste workflow JSON between projects. A private registry with versioning, dependency tracking, and one-click deploy would save me ~4 hours/month. But that's a project, not a tool — and projects cost time, not money.

---

*Running this stack since 2021. Current uptime: 99.7% (excluding planned maintenance). Largest single workflow: 12 steps, 3 external APIs, runs 200x/day. Most fragile part: PDF parsing. Most valuable part: never asking for budget approval to automate something new.*
