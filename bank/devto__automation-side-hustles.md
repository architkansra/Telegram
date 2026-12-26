# Automation side hustles

# Selling Small Automations: Three Side Hustles I Actually Built

The first automation I sold was a 12-line Python script that renamed and resized 4,000 product images for an Etsy shop owner. I charged $300. It took me three hours to write and two weeks to find the client.

That project taught me something useful: people do not pay for code. They pay for the removal of a repetitive, annoying task. Since then, I have run three automation side hustles using mostly no-code tools and a few custom scripts. Here is what each one looked like, what I charged, and where they broke down.

## 1. Productized Lead Enrichment for Agencies

I built this for boutique marketing agencies that buy lead lists but still have to manually find decision-maker emails.

**Stack:** n8n (self-hosted on a $6/mo VPS), Apollo.io API, Google Sheets, Slack

**Workflow:**
1. A sales rep adds a company domain to a Google Sheet.
2. n8n watches the sheet for new rows.
3. It calls Apollo to enrich the domain and pull employee names.
4. It filters for job titles containing "Founder," "Marketing," or "Growth."
5. It posts the result to a Slack channel and writes the email back to the sheet.

**Pricing:** $400 setup fee, $120/mo per client for maintenance and API credits.

**Build time:** About 10 hours total, mostly debugging Apollo rate limits.

**Outcome:** I signed two clients at one point, giving me $240 in monthly recurring revenue. The setup fee covered my time; the monthly fee covered the VPS and API costs with a small margin.

## 2. Automated Client Reporting for Freelancers

I sold this to freelance SEOs and paid media managers who spent Friday afternoons copying numbers into slide decks.

**Stack:** Google Looker Studio, Google Sheets, Make.com, Gmail API

**Workflow:**
1. Make pulls data from Google Search Console and Facebook Ads every Monday morning.
2. It aggregates the metrics into a Google Sheet.
3. Looker Studio reads the sheet and renders a dashboard.
4. Make generates a PDF snapshot and emails it to the client with a personalized subject line.

**Pricing:** $350 one-time implementation, $60/mo hosting and email delivery.

**Build time:** Roughly 8 hours, plus 2 hours per client to connect their ad accounts.

**Outcome:** Three clients paid the setup fee. Two stayed on the monthly plan. This was the easiest to sell because the deliverable felt tangible—a PDF report landing in their inbox—but it required the most hand-holding during onboarding.

## 3. Cross-Posting Automation for Creators

I built this for a small group of newsletter writers who wanted to publish once and appear on Twitter, LinkedIn, and Threads without logging into each platform.

**Stack:** Make.com, RSS feeds, Twitter API v2, LinkedIn API, Threads API, Airtable

**Workflow:**
1. A new item hits the creator's RSS feed.
2. Make parses the title, link, and excerpt.
3. It checks Airtable to see which platforms are enabled for that creator.
4. It formats platform-specific versions (thread vs. single post vs. long-form) and schedules them.

**Pricing:** $250 setup, $40/mo per creator.

**Build time:** About 15 hours, mostly because LinkedIn's API approval process is slow.

**Outcome:** I had four creators on this at its peak. It generated $160/mo, but platform API changes broke the LinkedIn connection twice, requiring emergency fixes.

## The Hon
