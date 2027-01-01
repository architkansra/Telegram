# Automation side hustles

# Building Automation Side Hustles That Actually Pay the Bills

I started my first automation side hustle three years ago with a Python script that scraped job boards and reformatted listings for a niche recruiting newsletter. It made $400 the first month. Last month that same system—now with email automation, Stripe billing, and a small content team—cleared $3,200.

The gap between those numbers wasn't luck. It was learning which automation problems people actually pay for, and which ones just look cool on GitHub.

## The Market Reality

Most developers approach this backwards. They build a clever tool, then hunt for buyers. I did this twice. Both failed.

What works: find a repetitive, high-value workflow in a specific industry, then automate the painful middle part.

Three categories that consistently convert:

**Data extraction and normalization** — Real estate agents pulling MLS data into their CRM. E-commerce sellers syncing supplier catalogs across Shopify, Amazon, and WooCommerce. Insurance brokers standardizing carrier quotes. These aren't sexy problems. They're expensive ones.

**Report generation** — Marketing agencies spending 15 hours a week copying GA4, Search Console, and Meta Ads data into client decks. Property managers compiling maintenance logs, vacancy rates, and rent rolls for owners. One client paid me $2,800 to automate a report that took their analyst two full days every month.

**Workflow bridges** — Connecting tools that don't talk to each other. A landscaping company using Jobber for scheduling, QuickBooks for invoicing, and Google Sheets for crew tracking. They paid $1,500 setup plus $300/month to eliminate double-entry.

## My Current Stack

After testing dozens of combinations, this is what I actually ship:

**Core automation:** n8n self-hosted on a $6 DigitalOcean droplet. Handles complex logic, retries, webhooks, and costs pennies compared to Zapier's per-task pricing. I've run workflows with 50+ steps processing 10,000+ executions monthly without hitting limits.

**Browser automation:** Playwright with Python. More reliable than Selenium, handles modern SPAs, and the debugging tools actually help. I use it for sites without APIs—government portals, legacy CRMs, supplier dashboards.

**Scheduling and monitoring:** Cronicle (free, self-hosted) for job orchestration. Healthchecks.io ($16/month for 100 checks) for alerting when workflows go silent. UptimeRobot for the public-facing endpoints.

**Billing:** Stripe Billing with metered pricing for usage-based automations. One client processes ~40,000 records monthly; they pay $0.008 per record plus a $200 base. Predictable for them, scales for me.

**Delivery:** Most clients want a Google Sheet, Airtable base, or daily email. I build a simple admin panel with Streamlit so they can re-run, adjust parameters, and see logs without bugging me.

## A Real Project Breakdown

Last quarter I built a system for a wholesale distributor receiving 200+ supplier price lists monthly—PDFs, Excel, CSVs, all different formats.

**The manual process:** Two people, three days each month, copying SKUs and prices into their ERP. Errors meant wrong quotes, lost margin.

**The automation:**
1. Suppliers upload to a shared Google Drive folder (trigger)
2. n8n detects new files, routes by supplier name
3. Playwright scripts handle the three suppliers with portal-only pricing
4. Python parsers normalize columns: SKU, description, unit, price, effective_date
5. Validation rules flag missing SKUs, price jumps >15%, duplicate entries
6. Clean data pushes to their ERP via REST API
7. Exceptions route to a human review queue in Airtable
8. Summary email to purchasing manager with variance report

**Build time:** 11 days spread over three weeks.
**My charge:** $4,500 setup + $600/month maintenance.
**Their savings:** ~120 hours/month labor, plus fewer pricing errors.

The maintenance fee covers selector updates when supplier portals change, API version bumps, and the occasional new supplier onboarding.

## Finding Clients Without Cold Email

I've never sent a cold email that converted. What works:

**Upwork, but specific.** Search for "manual data entry," "copy paste," "Excel automation," "report generation." Filter for jobs posted by agencies or established businesses, not one-off tasks. My first three clients came from $50-100 test projects that expanded.

**Industry forums and Facebook groups.** Landscapers talk in LawnSite. Property managers in BiggerPockets. Insurance agents in private Slack communities. I join, answer questions for months, then mention "I built a tool that handles X" when someone complains about the exact problem I solve.

**Referrals from accountants and bookkeepers.** They see every client's messy processes. A $200 referral fee gets me warm introductions to businesses already paying for professional services.

## The Honest Limitation

**Maintenance is the real product.**

Clients don't pay for the initial build. They pay for the thing to keep working when a supplier changes their CSV column order, when an API deprecates an endpoint, when Chrome updates break a Playwright selector.

I spend roughly 40% of my billable hours on maintenance across all clients. If I stop, the automations rot. This isn't passive income—it's a service business with software leverage.

The trade-off: I can't just "build once, sell forever." But the recurring revenue is stickier than SaaS because switching costs are high. Clients who've integrated my workflows into their operations don't churn over price.

## Pricing Framework That Works

**Setup fee:** 2-3x estimated build hours at $150/hour. Covers discovery, edge cases, testing, documentation.

**Monthly fee:** Base + usage. Base covers monitoring, alerting, infrastructure, availability for questions. Usage scales with their volume.

**Annual review:** Every 12 months we renegotiate. Usually volume increases, so revenue grows without new sales effort.

**Exit clause:** Either party cancels with 30 days notice. I export all workflows, credentials, documentation. No lock-in builds trust.

## What I'd Tell My Past Self

Don't build platforms. Build solutions for one client, then template the pattern for the next similar one.

My job board scraper became a real estate listing monitor, then a government contract tracker, then a supplier price watcher. Same core architecture, different parsers and outputs. Each new client took 40% less time than the previous.

The automation itself is a commodity. The domain knowledge—knowing which fields matter, what "clean" looks like, where the exceptions hide—that
