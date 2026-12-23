# Automation side hustles

# How I Built Three Automation Side Hustles That Actually Pay the Bills

---

I've been building automation side projects for six years. The first two failed completely. The third pays my mortgage. Here's what actually works, what doesn't, and the specific tools I use.

## The Three That Work

### 1. PDF Processing Pipeline for Real Estate Agents

**Monthly revenue:** $2,400–$3,100  
**Time investment:** 4 hours/month maintenance  
**Stack:** Python, pdfplumber, Zapier, Google Sheets API

Real estate agents drown in PDFs—contracts, disclosures, inspection reports. They need specific data extracted into their CRM. I built a pipeline that watches a shared Google Drive folder, extracts structured data from new PDFs, and pushes it to their follow-up system.

**The concrete workflow:**
1. Agent drops PDF in "Processing" folder
2. Cloud function triggers on file creation
3. `pdfplumber` extracts tables and form fields
4. Regex patterns pull: property address, purchase price, contingency dates, agent commission split
5. Clean JSON pushes to their CRM via webhook
6. Original file moves to "Processed" folder

**Pricing model:** $197/month per agent, capped at 500 documents. Most agents process 150–300/month. I have 14 agents on retainer.

**The hard part:** PDFs are chaos. One brokerage uses a custom form builder that positions fields differently per template. I spend 2–3 hours quarterly updating extraction logic for their new forms.

### 2. Etsy Shop Order Automation for Digital Products

**Monthly revenue:** $1,800–$2,200  
**Time investment:** 1 hour/month  
**Stack:** Node.js, Etsy API, Printful API, Airtable

A friend sells wedding planner templates. She was manually downloading orders, personalizing PDFs with buyer names/dates, uploading to Google Drive, emailing links. Three hours per order at peak season.

**What I built:**
- Webhook catches new Etsy orders
- Checks Airtable for existing customer record
- Generates personalized PDF using `pdf-lib` with merge fields
- Uploads to Google Drive, creates shareable link
- Updates Etsy order with download link via API
- Logs everything in Airtable for her bookkeeper

**Revenue model:** She pays me 15% of gross sales (averages $1,200/month) plus $200/month maintenance. I own the code; she owns the customer relationship.

**Limitation:** Etsy's API rate limits are brutal during holiday rushes. I've had orders queue for 4+ hours. Built a retry queue with exponential backoff, but it's still a bottleneck I can't fully control.

### 3. LinkedIn Lead Enrichment for B2B Agencies

**Monthly revenue:** $3,500–$4,800  
**Time investment:** 6 hours/month  
**Stack:** Python, Selenium (headless), Apollo.io API, PostgreSQL, n8n

Agencies buy lead lists but get garbage data—wrong titles, stale emails, no company size. I enrich their CSV exports with verified data before their SDRs touch them.

**Pipeline:**
1. Agency uploads CSV to shared folder (or I pull via API)
2. n8n workflow normalizes columns, deduplicates
3. For each row: query Apollo for current title, verified email, company headcount, tech stack
4. Cross-reference with LinkedIn public profile (headless browser, careful rate limiting)
5. Score leads: 0–100 based on ICP match
6. Output enriched CSV + summary report

**Pricing:** $0.18 per enriched lead, $500 minimum. Average agency sends 2,000–3,000 leads/month.

**The trade-off:** LinkedIn scraping is a cat-and-mouse game. I've had two IP blocks in three years. Now I rotate residential proxies ($180/month) and limit to 30 profiles/hour per IP. It works, but it's the fragile part of the stack.

---

## Tools I Actually Use (Not Just Recommend)

| Category | Tool | Why |
|----------|------|-----|
| Orchestration | n8n (self-hosted) | Visual workflows, runs on my $6 DigitalOcean droplet, no per-execution fees |
| Scheduling | cron + systemd timers | Simpler than Celery for my volumes |
| Monitoring | Uptime Kuma + custom webhook alerts | Free, runs alongside n8n, pings me on Telegram when jobs fail |
| Secrets | Bitwarden CLI | Injects API keys at runtime, nothing in code |
| Testing | pytest + vcrpy | Records real API responses, replays offline |

**Hosting costs total:** ~$45/month for everything. Three $6 droplets, one $12 managed Postgres, proxies.

---

## How I Get Clients

No cold email. No Upwork. Three channels:

1. **Referrals from agency owners** I met at a local coworking space in 2019. They introduce me when their ops person quits.
2. **Niche Facebook groups** for real estate agents and Etsy sellers. I answer automation questions for free. When someone posts "I'm drowning in PDFs," three people tag me.
3. **One technical blog post per quarter** on my personal site. Not SEO content—case studies with code snippets. The PDF pipeline post brought four agents directly.

---

## The Honest Limitation

**I cannot scale past ~$12K/month without hiring.**

Each hustle requires domain knowledge I hold in my head. The real estate PDF parser knows 47 brokerage-specific form quirks. The Etsy automation knows exactly how my friend's template variables map. The LinkedIn enricher knows which Apollo fields lie.

Documenting this for a contractor would take 80+ hours per project. Training someone to maintain the LinkedIn scraper without getting banned? Another 40 hours. At current margins, hiring eats all the profit.

So I stay small. I turn down work. I raise prices until demand matches my capacity. It's a lifestyle business, not a startup—and that's exactly what I wanted.

---

## If You're Starting Today

Pick **one** painful, repetitive process in an industry you already understand. Not "automation" broadly. "Automating invoice data entry for HVAC contractors using ServiceTitan."

Build it for one person. Charge them. Make it survive their edge cases. Then find the second person.

The money is in the specificity. The general "I automate things" market doesn't exist.*Want to see the actual n8n workflow for the PDF pipeline? I've open-sourced a sanitized version [on GitHub](https://github.com/yourhandle/pdf-pipeline-template) with the brokerage-specific logic removed.*
