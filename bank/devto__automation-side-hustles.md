# Automation side hustles

# How I Built Three Automation Side Hustles That Actually Pay Rent

I've been building automation tools for clients since 2019. The first two years were a mess of undercharging, scope creep, and learning which problems people actually pay to solve. This is what works now.

## The Three Models

### 1. Niche Data Pipeline Services

**What it is:** Extract, transform, and load data from messy sources into clean formats for businesses that don't have engineering bandwidth.

**Real example:** A regional HVAC distributor needed daily inventory feeds from 12 manufacturer portals into their ERP. Each portal had different auth, rate limits, and data schemas. I built a Python pipeline with Airflow that handles retries, schema normalization, and alerts on failures.

**Stack:** Python, Airflow (self-hosted on a $20 DigitalOcean droplet), PostgreSQL, Slack webhooks for alerts.

**Pricing:** $2,500–$4,000 setup + $300–$600/month maintenance. The monthly covers monitoring, schema changes when manufacturers break their APIs, and quarterly health reviews.

**Time to first dollar:** 6 weeks from cold outreach to signed contract.

**Where I find clients:** Industry-specific Slack communities, not Upwork. HVAC distributors hang out in different places than dental practices.

### 2. Browser Automation for Repetitive Workflows

**What it is:** Playwright/Puppeteer scripts that replace manual clicking in web apps that lack APIs.

**Real example:** A property management company needed to pull tenant ledger screenshots from AppFolio, Yardi, and Buildium every month for 47 properties. No APIs exposed the data they needed. I built a headless browser suite that logs in, navigates, captures PDFs, renames files by property/unit/date, and drops them in a shared Drive folder.

**Stack:** Playwright (TypeScript), GitHub Actions for scheduling, Google Drive API for delivery.

**Pricing:** $1,800–$3,200 per workflow. Most clients have 2–4 workflows. I charge per workflow, not per hour.

**Maintenance reality:** Browser automation breaks when UI changes. I include 3 hours of fixes per quarter in the price. Beyond that, it's $150/hr. I've had one client where a vendor redesign broke things monthly—that one I moved to a retainer.

### 3. Internal Tool Micro-SaaS

**What it is:** Build a tool for one client, then generalize and sell seats to their competitors.

**Real example:** Built a Shopify app for a client that auto-generates SKU barcodes, prints them via Zebra printers, and syncs inventory counts back. They paid $8,000 for the custom build. I kept the IP, spent 40 hours generalizing it, and now sell it at $97/month to 23 other merchants.

**Stack:** Remix (React), Shopify App Bridge, PostgreSQL on Railway, Stripe Billing.

**Numbers:** $2,231 MRR after 14 months. Churn is 3.2% monthly—mostly merchants closing shop, not switching tools.

**The catch:** You need a client willing to let you own the IP. I put this in the MSA upfront: "Contractor retains rights to generalize and resell non-client-specific logic." Two clients refused. I walked from one, negotiated a higher fee on the other.

## The Outreach That Works

Cold email template I've refined over 200 sends:

```
Subject: {Company} — manual {process} taking X hrs/week?

Hi {Name},

Saw you're hiring for {role} — guessing the {process} workload is growing.

I build automation that handles {specific painful step} for companies like {similar client}. Last one saved ~15 hrs/week and eliminated the copy-paste errors that were causing {specific downstream problem}.

Happy to share a 2-min Loom of how it works for {their industry}. No sales pitch — just the demo.

Worth a look?
```

**Response rate:** 18% reply, 6% book calls, 2% close. Volume matters. I send 15–20/week.

## Pricing Lessons Learned the Hard Way

| Mistake | Cost | Fix |
|---------|------|-----|
| Hourly billing | Capped income, misaligned incentives | Fixed-fee per workflow + monthly maintenance |
| No maintenance clause | Free support forever | 3 hrs/quarter included, then $150/hr |
| Undercharging first client | $1,200 for 80 hrs work | Minimum $2,500 setup fee, non-negotiable |
| No IP clause | Can't resell | Standard MSA clause, walk if they refuse |

## One Honest Limitation

**Browser automation is fragile.** A vendor changes a CSS class, adds a captcha, or moves a button — and your script fails at 2 AM. I've built monitoring (screenshots on failure, Slack alerts), but you're still on call. The micro-SaaS model avoids this because you control the whole stack. The data pipeline model avoids it because APIs are stable. Browser automation pays well *because* it's painful to maintain. Factor that into your pricing and your life.

## Tools I Actually Use Daily

- **Playwright** — browser automation, TypeScript first-class support
- **Airflow** — orchestration, self-hosted on cheap VM
- **Railway** — PostgreSQL + deployments, simpler than AWS for this scale
- **n8n** — visual workflows for clients who want to tweak things themselves
- **Loom** — async demos close deals faster than live calls
- **Linear** — issue tracking, clean enough that clients can see progress

## What I'd Tell My 2019 Self

Charge more. Specialize faster. Write the MSA before the first call. Build one thing really well for one industry, then sell it repeatedly. The generalist automation freelancer caps at ~$8k/month. The specialist who owns IP in a vertical builds assets.

---

*Currently running all three models. The micro-SaaS is the only one that scales without my hours. The other two pay the mortgage while it grows.*
