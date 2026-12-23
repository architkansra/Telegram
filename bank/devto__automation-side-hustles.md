# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Rent (And the One That Failed)

I've spent the last four years building automation workflows that generate income while I sleep. Not the "passive income" fantasy—real systems that move data, trigger actions, and solve boring problems for businesses willing to pay for reliability.

Here's what actually worked, what didn't, and the specific stack I use.

## The Three That Pay Rent

### 1. E-commerce Order Routing ($2,800/mo)

A mid-sized Shopify merchant needed orders split across three fulfillment centers based on SKU, inventory levels, and customer ZIP code. Their native rules engine couldn't handle the logic.

**What I built:** A n8n workflow that polls Shopify every 15 minutes via webhook, evaluates a 47-line decision matrix in a Function node, then pushes fulfillment requests to ShipStation, ShipBob, and a local 3PL via their respective APIs.

**Stack:** n8n (self-hosted on $12/mo DigitalOcean droplet), Shopify Admin API, ShipStation API, ShipBob API, custom Google Sheets lookup table for ZIP-to-warehouse mapping.

**Revenue model:** $500 setup + $300/mo maintenance. They've renewed 14 months straight.

**The catch:** When Shopify changes their webhook payload structure (happens ~2x/year), the workflow breaks silently. I now run a daily health-check workflow that creates a test order and verifies the full chain. Costs me 20 minutes/month but prevents the "why didn't this ship?" 2 AM texts.

---

### 2. Lead Enrichment for a B2B Agency ($1,600/mo)

A 12-person agency manually researched every inbound lead—LinkedIn, company website, Crunchbase, Apollo—to score fit before sales calls. 45 minutes per lead. They got 80 leads/week.

**What I built:** A Make (formerly Integromat) scenario triggered by their HubSpot form submission. It enriches via Clearbit (company data), Apollo (contact data), and a custom Puppeteer scraper for LinkedIn headcount history (Clearbit's employee count is often stale). Outputs a normalized JSON payload back to HubSpot custom properties.

**Stack:** Make ($29/mo Core plan), Clearbit Enrichment API ($199/mo for 2,500 calls), Apollo API ($49/mo), Puppeteer on Cloud Run ($8/mo), HubSpot custom properties.

**Revenue model:** $1,200 setup + $400/mo. They've added two more forms since.

**The catch:** Clearbit's rate limits are brutal on burst traffic. Their form submissions cluster around Tuesday 10 AM. I added a Redis queue (Upstash free tier) with exponential backoff. Added 3 hours of debugging but saved the client from "enrichment failed" errors on their busiest day.

---

### 3. Invoice Reconciliation for a Freelance Collective ($900/mo)

Fifty freelancers. One Notion database for time tracking. Three different client billing systems (Harvest, Toggl, manual CSV). Monthly reconciliation took their ops person 12 hours.

**What I built:** A weekly GitHub Action (cron: `0 6 * * 1`) that pulls time entries from all three sources via API, normalizes to a common schema, cross-references against the Notion database using client/project fuzzy matching (Levenshtein distance > 0.85), outputs discrepancies to a Google Sheet with conditional formatting, and posts a summary to Slack.

**Stack:** GitHub Actions (free), Harvest API, Toggl Track API, Notion API, Google Sheets API, Slack webhook, `fuzzball` Python package for fuzzy matching.

**Revenue model:** $800 setup + $100/mo. Pure maintenance—zero logic changes in 8 months.

**The catch:** Notion's API rate limit (3 requests/second) means the full sync takes 22 minutes. GitHub Actions has a 6-hour timeout so it's fine, but I can't run it more frequently without upgrading to a self-hosted runner. Client asked for daily syncs—I said no unless they pay for infrastructure.

---

## The One That Failed: Automated Content Repurposing

**Idea:** Take a client's long-form blog post, automatically generate 15 Twitter threads, 3 LinkedIn posts, 5 TikTok scripts, and a newsletter issue. Charge $2,000/mo per client.

**What I built:** LangChain pipeline with GPT-4, prompt templates for each platform, heuristic scoring to filter hallucinations, Buffer API for scheduling.

**Why it died:** Quality variance. 60% of outputs needed human edits. The "automation" became a review workflow. Clients expected publish-ready; I delivered first drafts. At $2,000/mo, they wanted zero-touch. At $500/mo, it wasn't worth my infrastructure cost (OpenAI bills hit $180/mo per client).

**Lesson:** Automation works for deterministic transformations (data → data). It fails at subjective transformations (content → content) unless the client accepts a human-in-the-loop model—and prices accordingly.

---

## My Current Stack (What I Actually Use Daily)

| Layer | Tool | Monthly Cost | Why |
|-------|------|--------------|-----|
| Orchestration | n8n (self-hosted) | $12 (droplet) | Full code access, no per-execution fees, version control via Git |
| Lightweight/quick | Make | $29 | Faster for simple linear flows, better SaaS connectors |
| Compute | GitHub Actions / Cloud Run | $0–$15 | Free tier covers 90% of my cron jobs |
| Data | PostgreSQL (Supabase) | $0–$25 | Free tier handles most; paid for point-in-time recovery |
| Monitoring | Healthchecks.io + custom n8n workflow | $0 | Dead man's switch on every production flow |
| Secrets | 1Password CLI / GitHub Environments | $3 (personal) | Never hardcode keys |

---

## How I Price These

**Formula:** `(Build hours × $150) + (Monthly maintenance hours × $200) + Infrastructure × 3x`

Example: 20-hour build + 2 hrs/mo maintenance + $40 infra
= `$3,000 + $400/mo + $120/mo` → Quote: **$3,000 setup + $500/mo
