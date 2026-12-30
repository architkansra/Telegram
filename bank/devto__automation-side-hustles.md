# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Rent

## The First One: PDF Invoice Extraction for Local Contractors

I started with a problem I saw at my brother's HVAC company. Their office manager spent 15 hours a week manually typing data from PDF invoices into QuickBooks. Each invoice had 12–18 line items. She'd copy, paste, verify, repeat.

I built a Python script using `pdfplumber` and `openpyxl` that extracts line items, maps them to the right QuickBooks accounts using a JSON config file, and outputs an IIF import file. The config handles vendor-specific quirks — one supplier puts tax on a separate line, another bundles it.

**Stack:** Python 3.11, pdfplumber, openpyxl, a 200-line config schema I wrote myself.

**Time to first paying client:** 3 weeks. I charged $800 for the initial build, $150/month for maintenance and config updates when vendors change their invoice format.

**Current status:** 4 contractors on retainer. $600/month recurring. The script runs on a $5 DigitalOcean droplet triggered by a cron job every night at 2 AM. I check logs once a week.

**The catch:** When a vendor redesigns their invoice layout, the regex breaks. I spend 2–3 hours updating patterns. That's billable, but it's reactive work I can't fully automate away.

---

## The Second One: Etsy Listing Generator for Print-on-Demand Sellers

A friend runs a sticker shop. She had 400 designs in Procreate, each needing 13 size variations, SEO titles, tags, and descriptions. She was doing it manually — 20 minutes per design.

I wrote a Node.js pipeline that:
1. Pulls source images from a Google Drive folder via API
2. Resizes with Sharp to 13 dimensions (using Lanczos3 resampling)
3. Generates titles/descriptions using a template engine with variables for style, occasion, audience
4. Pushes draft listings to Etsy via their API using OAuth tokens she authorized once

**Stack:** Node 20, Sharp, Handlebars templates, Etsy API v3, Google Drive API, hosted on Railway ($5/month).

**Numbers:** She went from 5 listings/week to 50. Her revenue jumped from $300 to $2,200/month in 60 days. I take 15% of incremental revenue above her baseline, capped at $400/month. Currently averaging $320.

**The catch:** Etsy's API rate limits are brutal — 100 requests/minute, 10,000/day. Bulk uploads require throttling and retry logic with exponential backoff. I've hit the daily cap during holiday rushes and had to wait. No workaround except requesting a higher quota, which Etsy rarely grants.

---

## The Third One: Lead Enrichment for a B2B Cold Email Agency

An agency owner I met at a coworking space needed company size, tech stack, and hiring signals for 5,000 prospects/month. Their VA was using Hunter.io and BuiltWith manually — 8 minutes per lead.

I built a pipeline that:
1. Takes a CSV of domains from Google Sheets
2. Enriches via Clearbit (company data), BuiltWith API (tech stack), and a custom GPT-4 prompt that reads the homepage for hiring signals ("we're hiring," "join our team," careers page existence)
3. Scores each lead 0–100 based on ICP fit
4. Writes results back to the same Google Sheet with conditional formatting

**Stack:** Python, Clearbit API, BuiltWith API, OpenAI API (gpt-4o-mini for cost), gspread for Sheets, deployed as a Cloud Run job (runs 2x/day, costs ~$0.40/month).

**Pricing:** $0.12/lead enriched. They send 4,000/month. I net $480 minus ~$180 in API costs. $300/month pure margin.

**The catch:** Clearbit and BuiltWith data is stale for companies under 50 employees — often 6–18 months behind. The GPT homepage scan catches some gaps but hallucinates occasionally. I added a "confidence score" column so the agency knows which rows to verify manually. They still verify 15% of leads.

---

## What Nobody Tells You About Automation Side Hustles

**Maintenance is the product.** Clients don't pay for the script. They pay for the script *not breaking* when a vendor changes an invoice format, when Etsy throttles the API, when Clearbit returns null for a domain. The recurring revenue comes from being the person who fixes it at 10 PM on a Sunday.

**Pricing by outcome, not hours.** The invoice extraction saves 15 hours/week at $25/hour = $1,500/month value. I charge $150. The Etsy pipeline generates $1,900 incremental. I take $320. The lead enrichment saves 53 hours/month at $35/hour = $1,855 value. I charge $480. Always anchor to their savings or revenue lift.

**Documentation pays.** Every client gets a Notion page with: architecture diagram, API keys stored in 1Password (shared vault), runbook for common failures, and a Loom video of me walking through the code. When I'm sick or busy, they can hand it to another dev in 30 minutes. That trust justifies the retainer.

**The hard limit:** I cannot scale past ~8 active pipelines solo. Context switching between different APIs, error modes, and client communication eats 40% of my time. At 8, I'm at 35 hours/week. The ninth pipeline would require hiring or saying no. I've said no three times this year.

---

## Starter Stack If You Want to Try This

| Layer | Tool | Cost |
|-------|------|------|
| Hosting | Railway / Fly.io / Cloud Run | $0–10/mo |
| Scheduling | Cron (built-in) or pg_cron | Free |
| Monitoring | Healthchecks.io + Uptime Kuma | $0–16/mo |
| Secrets | 1Password CLI or Doppler | Free tier |
| Logging | Logtail or Papertrail | Free tier |
| Client comms | Notion + Loom + shared 1Password vault | Free |

Total infrastructure: ~$20/month for 5 pipelines.

---

## One Question Before You Start

Can you debug a failed API call at
