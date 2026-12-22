# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Mortgage

I didn't set out to build automation businesses. I set out to stop doing the same copy-paste tasks every Tuesday night.

Three years in, three different automation streams cover my mortgage payment. Here's exactly what they are, what they earn, and what nobody tells you about the maintenance burden.

## The First One: Etsy Listing Generator for Print-on-Demand Sellers

**What it does:** Takes a CSV of design titles, tags, and mockup URLs, then uses the Printful API to create draft listings in a connected Etsy shop with SEO-optimized titles, 13 tags each, and description templates.

**Stack:** Python + Flask, hosted on Railway ($5/month), PostgreSQL for job queues, Printful + Etsy OAuth APIs.

**Revenue:** $1,200–$1,800/month from 47 active subscribers at $29/month. Churn runs 8% monthly.

**The build:** Took six weekends. The hard part wasn't the API calls—it was handling Etsy's rate limits (30 requests/second, but burst-limited) and Printful's occasional 500 errors that require exponential backoff with jitter.

**One concrete detail:** I store every API response in a `raw_responses` table. When Etsy changes their error format (they do, quarterly), I can replay failed jobs without asking users to re-upload CSVs.

**The trade-off:** Subscribers expect instant listing creation. Etsy's API sometimes takes 45 seconds per listing during peak hours. I built a progress webhook that polls every 3 seconds and updates a React frontend. Users see a spinner. I see $400/month in Railway compute costs during Q4.

## The Second One: Cold Email Infrastructure Setup

**What it does:** Spins up Google Workspace accounts, warms them with automated email sequences, configures SPF/DKIM/DMARC, and hands off a ready-to-send domain to agency clients.

**Stack:** Terraform for Google Cloud, Python scripts for warmup sequences (using a dedicated SendGrid subaccount), hosted on a $40/month Hetzner VPS.

**Revenue:** $3,000–$5,000/month project-based. 12–15 clients per quarter at $350 setup + $97/month maintenance.

**The build:** Eight weekends. The Terraform modules are reusable. The warmup logic is the moat: 14-day ramp from 5 emails/day to 50, with reply-rate monitoring that pauses sending if engagement drops below 12%.

**One concrete detail:** I use a dedicated IP pool ($89/month from SendGrid) rather than shared IPs. Clients' domains never share reputation. When one client's list burns an IP, the others stay clean.

**The trade-off:** Google Workspace now requires phone verification for every new account. I can't fully automate account creation anymore. I spend 20 minutes per client on manual verification. At 15 clients/quarter, that's 5 hours of unbillable time I can't eliminate.

## The Third One: Amazon FBA Reimbursement Auditor

**What it does:** Pulls FBA inventory reports via SP-API, cross-references with inbound shipment records, identifies lost/damaged units Amazon hasn't reimbursed, and generates pre-filled case templates.

**Stack:** Node.js + TypeScript, AWS Lambda + EventBridge (scheduled daily), DynamoDB for state, S3 for report storage. Runs ~$12/month.

**Revenue:** $800–$2,200/month from 18 sellers at 15% of recovered funds, capped at $297/month per seller.

**The build:** Ten weekends. SP-API authentication is a nightmare—LWA tokens expire hourly, refresh tokens expire yearly, and the sandbox environment behaves differently than production.

**One concrete detail:** I store every reimbursement case ID with its status. When Amazon closes a case "resolved" but the money doesn't hit the disbursement report within 14 days, my system auto-reopens it with a reference to the original case. Recovers ~23% more than manual filing.

**The trade-off:** Amazon changes their report schemas without notice. Twice in the last 18 months, the `INVENTORY_EVENTS` report dropped a column my parser expected. Lambda crashed silently. I added CloudWatch alarms on error rates, but I still wake up to "your auditor missed $400" emails quarterly.

## The Meta-Layer: How I Manage All Three

**Shared infrastructure:** One GitHub organization, three repos, one CI/CD pipeline (GitHub Actions → Railway/Hetzner/AWS). Shared Python package for logging, error tracking (Sentry, $26/month), and health checks.

**Time investment now:** 4–6 hours/week maintenance. Mostly monitoring, occasional API migration, customer support.

**The honest limitation:** None of these are "passive." The Etsy tool breaks when Etsy changes their UI (not API—their frontend changes break my scraper fallback). The email tool breaks when Google changes Workspace onboarding. The Amazon tool breaks when Amazon changes report schemas.

I budget 15% of revenue for "inevitable breakage." Last year that was $4,200 in emergency dev time (me, at 2 AM) and $1,800 in infrastructure overages during API outages.

## What I'd Tell Someone Starting Today

Pick one platform where you already understand the pain points. Build for three specific people you know. Charge from day one. Expect the first version to earn $0 for 60 days.

And keep your day job until one automation covers your rent for three consecutive months. I didn't. It worked out, but the stress made the code worse.
