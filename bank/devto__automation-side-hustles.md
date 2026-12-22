# Automation side hustles

# How I Built Three Automation Side Hustles That Actually Pay the Bills

I've been writing automation scripts for clients since 2019. Most of what I see sold as "passive income automation" is either snake oil or requires way more maintenance than advertised. Here's what actually works for me.

## The Three That Stuck

### 1. Etsy Shop Automation for Digital Products

A friend sells printable planners on Etsy. She was spending 15 hours a week manually uploading listings, updating tags, and responding to "where's my download" messages.

I built her a system using the Etsy API (via `etsy-python` wrapper) that:
- Pulls new designs from a shared Google Drive folder via webhook
- Generates SEO-optimized titles and tags using a keyword database I maintain in Airtable
- Creates listings with all 13 photo slots filled from standardized templates
- Auto-delivers digital files and sends a branded thank-you email with cross-sell links

**Result:** She went from 15 hours/week to 2 hours/week managing the shop. Revenue increased 40% because listings go live within minutes of design completion instead of days.

**The catch:** Etsy's API rate limits are brutal. I hit 429 errors constantly until I implemented exponential backoff with jitter and a local SQLite cache. The wrapper doesn't handle this natively. You'll write your own retry logic.

### 2. Lead Enrichment Pipeline for B2B Agencies

Three marketing agencies pay me $800/month each for this. They upload CSVs of raw leads (company name, maybe a domain). My pipeline returns: verified email, LinkedIn profile, tech stack, funding history, and a personalized icebreaker.

Stack:
- **Apollo.io API** for contact data ($49/month for 1,000 credits)
- **BuiltWith API** for tech stack ($295/month, but I split across clients)
- **Crunchbase API** for funding data (free tier covers us)
- **OpenAI GPT-4o-mini** for icebreaker generation (~$0.002 per lead)
- **n8n** self-hosted on a $6 DigitalOcean droplet for orchestration

The n8n workflow: webhook receives CSV → splits into items → parallel API calls with error handling → merges results → writes to Google Sheets → sends Slack notification.

**Numbers:** Processes ~2,000 leads/month per agency. 73% email verification rate. Agencies report 34% higher reply rates on enriched sequences.

**The catch:** Data freshness decays fast. Apollo emails bounce at ~12% after 60 days. I built a re-verification cron that runs monthly, but it burns credits. Clients forget this and blame me when bounce rates climb.

### 3. Amazon FBA Reimbursement Auditor

Amazon owes sellers money constantly: lost inventory, damaged goods, fee overcharges, customer returns never received. Most sellers don't audit. I automated it.

The system:
- Pulls 18 report types via SP-API (Inventory, Returns, Reimbursements, FBA Fees, etc.)
- Cross-references: units shipped vs. units received at FC, customer refunds vs. items returned to inventory, expected fees vs. charged fees
- Flags discrepancies with evidence packets (report IDs, dates, ASINs, amounts)
- Generates pre-filled CASE templates for Seller Support

**Result:** My average client recovers $3,200–$8,700 in the first run. I charge 25% of recovered amount, capped at $2,000 per audit. Runs quarterly.

**The catch:** SP-API approval takes 4–8 weeks and requires a verified developer account with AWS infrastructure. The documentation is terrible. I spent three weeks just getting the LWA token exchange working reliably. Most people quit here.

## The Meta-Lesson: Sell the Outcome, Not the Tool

Clients don't want "a Python script." They want "15 hours back per week" or "$5,000 found money." I position every deliverable as:

> "You currently spend X hours on Y. I'll build a system that reduces it to Z hours and saves/earns you $A. You pay $B. Here's the ROI."

Three concrete things that made this work:

1. **Monthly retainer, not project fees.** The Etsy automation is $300/month. The lead enrichment is $800/month. The FBA auditor is percentage-based. Recurring revenue means I maintain and improve instead of disappearing after delivery.

2. **Human-in-the-loop checkpoints.** Every system has a manual approval step before external actions (posting listings, sending emails, opening cases). This prevents catastrophic errors and lets clients trust the automation.

3. **Documentation I actually use.** Each system has a Notion page with: architecture diagram, credential locations (1Password vault paths), common failure modes with fixes, and runbook for me or a subcontractor. When something breaks at 2 AM, I don't rely on memory.

## What I'd Do Differently

I undercharged for the first year. The Etsy automation should have been $600/month given the revenue impact. The lead enrichment should have been $1,500/month. I priced based on "what feels fair for my time" instead of "what's the value to them."

Also: I should have built a standard client onboarding pack from day one. API credentials, shared folder structure, Slack channel, Notion workspace template. Every new client took 3–4 hours of chaotic setup. Now it's 45 minutes.

## The Honest Trade-off

**Maintenance is real work.** APIs change. Rate limits tighten. Selectors break. Edge cases multiply. I spend ~10 hours/week maintaining these three systems. That's not "passive." It's a part-time job with leverage.

But the leverage is real. Those 10 hours generate ~$6,500/month. My hourly effective rate is ~$160, and the systems keep running while I sleep, travel, or build the next one.

If you want "set it and forget it," buy an index fund. If you want to build assets that compound, start with one painful manual process you understand deeply, automate the repetitive 80%, and keep a human on the 20% that requires judgment.
