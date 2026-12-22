# Automation side hustles

# How I Built Three Automation Side Hustles That Actually Pay the Bills

I've been building automation tools for clients and my own projects for six years. Most "passive income" advice is garbage. Here's what actually worked for me, the numbers behind each, and where I still lose time.

---

## The Three Hustles

### 1. Shopify App Micro-SaaS ($2,800/mo)

**What it does:** Syncs inventory between Shopify and a client's legacy ERP via scheduled jobs and webhooks. Two-person team, I handle the backend.

**Stack:** Node.js, PostgreSQL, Redis for job queues, hosted on Railway ($45/mo). Shopify CLI for local development.

**Revenue path:**
- Month 1-3: Built for one client at $3,500 project fee
- Month 4: Packaged as private app, charged same client $299/mo maintenance
- Month 6: Listed on Shopify App Store (unlisted), got 3 more installs at $199/mo
- Month 12: 14 installs, $2,800/mo recurring

**The real work:** Webhook reliability. Shopify retries failed webhooks for 48 hours with exponential backoff. My first version lost orders during a 6-hour Railway outage. Added idempotency keys and a dead-letter queue in PostgreSQL. Now 99.97% delivery rate over 18 months.

**Time commitment:** 4-6 hours/month maintenance. One major Shopify API version upgrade per year (8-12 hours).

---

### 2. Lead Gen Automation for Local Services ($1,200/mo)

**What it does:** Scrapes Google Maps for new plumbing/HVAC/electrical businesses in 12 metro areas, enriches with Hunter.io and Clearbit, pushes qualified leads to Airtable for a sales agency client.

**Stack:** Python (Playwright for scraping), n8n for workflow orchestration, Airtable as CRM, SendGrid for email sequences.

**Revenue path:**
- Built internal tool for my own freelance outreach
- Agency owner saw it, paid $1,500 to replicate for their team
- Switched to $400/mo retainer + $25/qualified lead
- Now averages 32 qualified leads/month = $1,200/mo

**The real work:** Google Maps changes their DOM structure every 3-4 months. Playwright selectors break. I spend ~3 hours/month fixing selectors. Also: Hunter.io rate limits at 500 requests/month on their starter plan. I rotate across 3 API keys ($49/mo each) to stay under radar.

**Hard limitation:** This is gray-hat. Google's ToS prohibits automated scraping. I've had 2 IPs banned in 2 years. Mitigation: residential proxy rotation ($80/mo via Bright Data), random delays 8-45 seconds between requests, user-agent rotation. Still a risk.

---

### 3. Notion Template Marketplace ($650/mo)

**What it does:** I build opinionated Notion templates for specific workflows (content calendars, client onboarding, sprint planning) and sell via Gumroad.

**Stack:** Notion (obviously), Gumroad for payments/delivery, ConvertKit for email follow-up, Figma for cover images.

**Revenue path:**
- Month 1: 3 templates, $47 total revenue
- Month 3: 8 templates, $340 (started SEO blog posts targeting "notion template for [niche]")
- Month 6: 14 templates, $650 (one "agency OS" template at $49 does 60% of revenue)

**The real work:** Template maintenance. Notion rolls out breaking changes (database layouts, formula syntax) ~2x/year. Each update cycle takes 10-15 hours across all templates. Also: Gumroad takes 10% + $0.30/transaction. On a $29 template, I net $25.80.

**Honest trade-off:** This looks passive but requires audience building. The templates only sell because I write 2 technical articles/month that rank for long-tail Notion searches. Stop writing, sales drop 40% within 60 days.

---

## The Infrastructure That Makes This Possible

**Shared tooling I built once:**
- `deploy.sh` — Railway/Render/Fly.io deployment with health checks and rollback
- `monitor.py` — Uptime checks + Slack alerts for all 3 hustles (costs $0, runs on a $5 DigitalOcean droplet)
- `invoice-automation.n8n` — Pulls Stripe/Gumroad data, generates PDFs, emails to my accountant quarterly

**Monthly fixed costs:** $287 (hosting, APIs, proxies, email, domains)
**Monthly variable:** ~$0 (no contractors, no ads)
**Net:** ~$4,363/mo before tax

---

## What Nobody Tells You

**Client concentration risk:** 68% of revenue comes from 2 clients (the Shopify app anchor client + the lead gen agency). If either churns, I lose $2,700/mo overnight. I'm actively diversifying but it's slow.

**Platform dependency:** All three hustles live on someone else's platform (Shopify, Google, Notion). Policy changes can kill revenue instantly. The Shopify app is safest — they have an official marketplace and partner program. The scraper is most vulnerable.

**Maintenance debt compounds:** Year 1 was 15 hours/month total maintenance. Year 3 is 28 hours/month. Each new feature adds surface area for breakage. I now budget 20% of revenue for "technical debt sprints" — one weekend per quarter doing nothing but upgrades and refactors.

**The tax complexity:** Three revenue streams, two countries (I moved mid-year once), mixed B2B/B2C sales. My accountant charges $2,200/year. Worth every penny.

---

## If You're Starting Today

**Don't build a SaaS.** Build a tool for one specific client, charge project fee + monthly retainer, then productize. My Shopify app started as a $3,500 custom job.

**Pick boring industries.** Plumbing, HVAC, electrical, dental, chiropractic. They have money, they're not tech-savvy, and they don't churn.

**Automate the boring parts first.** Invoicing, monitoring, deployment, backups. If you're manually running scripts, you don't have a business — you have a job.

**Track hours ruthlessly.** I use Toggl. The lead gen hustle looked like $1,
