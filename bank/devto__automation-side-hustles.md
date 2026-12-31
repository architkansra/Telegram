# Automation side hustles

# Building Automation Side Hustles That Actually Pay: What Worked and What Didn't

I've built and sold three automation micro-SaaS products over the past five years. Two failed quietly. One pays my mortgage. Here's the breakdown of what separates the winners from the time sinks.

## The Landscape That Exists

Most developers chase the same three categories:

**Browser automation scripts** — scraping, form filling, data extraction. Low barrier to entry, high competition, fragile maintenance. I've seen $200/month projects die because a single CSS selector changed on a target site.

**API integrations** — connecting Shopify to QuickBooks, Notion to Airtable, Stripe to Google Sheets. Higher sticky revenue, but you're building on someone else's platform risk. One API deprecation notice can zero your MRR overnight.

**Internal tool clones** — "Airtable but for X," "Zapier but cheaper." Tempting because you understand the problem. Dangerous because you're competing with funded teams and switching costs are near zero.

The fourth category — **vertical-specific workflow automation** — is where I've found sustainable revenue. Think: automated compliance reporting for dental practices, inventory sync for multi-location bakeries, permit tracking for general contractors. Unsexy. Harder to sell. But the moats are real.

## The One That Worked: PermitTracker (Anonymized)

**Problem:** General contractors in three states lose $3,000–$15,000 per project on permit delays. They track 40–200 permits across county portals that don't talk to each other.

**Solution:** A Python/FastAPI backend with a React frontend. Nightly Selenium scrapers hit 47 county websites. Parses PDFs, HTML tables, and one terrible Java applet. Normalizes statuses into: *Submitted, Under Review, Approved, Revisions Required, Expired.* Sends daily Slack/email digests. One-click "request revision" buttons that auto-fill county forms.

**Stack details:**
- **Scraping:** Playwright (switched from Selenium after 6 months — 40% faster, fewer flaky failures)
- **Queue:** Redis + RQ for 2,300 nightly jobs
- **Database:** PostgreSQL with JSONB columns for county-specific metadata
- **Hosting:** Single $40/month DigitalOcean droplet, Cloudflare Tunnel for SSL
- **Monitoring:** Sentry (free tier) + custom health endpoint pinged by UptimeRobot

**Reality check:** The first version took 11 weeks of nights/weekends. First paying customer at week 14. $2,800 MRR by month 8. $7,200 MRR at month 18 after adding white-label PDF reports.

**The moat:** 47 county-specific parsers. Each one took 2–8 hours to build and test. Competitors would need to replicate all 47 before a single contractor switches. I documented every parser in a private Notion database with screenshots, selector maps, and failure modes.

## The Two That Failed

**Project 1: Shopify→QuickBooks sync for dropshippers**
- Built in 6 weeks
- 3 beta users, 0 conversions
- **Why:** Dropshippers churn at 40%/quarter. They don't value bookkeeping automation enough to pay $29/month when they're testing 5 products a week. CAC exceeded LTV by 3x.

**Project 2: Automated cold email sequences for agencies**
- Built in 4 weeks
- 12 paying users at peak, $348 MRR
- **Why:** Deliverability wars. Google/Outlook tightened spam filters. Open rates dropped from 38% to 12% in 6 weeks. I refused to rotate domains/burn IPs — ethical line. Revenue evaporated. Could have pivoted to warm lead nurture, but the codebase was too coupled to cold outreach patterns.

## Pricing Model That Survived

**PermitTracker uses seat-based + volume tiers:**
- Solo GC: $97/month (up to 50 active permits)
- Team (3 seats): $247/month (up to 200 permits)
- Enterprise: $497/month (unlimited, SSO, custom county onboarding)

**Why not usage-based?** Contractors hate variable bills. They want predictability. Seat-based aligns with how they buy software (per estimator/project manager).

**Why not lifetime deals?** Tempting for cash flow. But county parser maintenance is ongoing work. One major portal rewrite = 40 hours of dev time. Lifetime customers become support liabilities.

## The Honest Limitation

**County portal changes break scrapers monthly.** Not quarterly — monthly. I spend 6–10 hours/month on maintenance. That's 15% of my dev time forever. No AI "self-healing" scraper solves this reliably — I've tested three. The DOM changes are semantic, not structural. A "Permit Status" label becomes "Current Status" and the parser returns null.

**Trade-off accepted:** I could build a browser-extension sidecar that contractors run locally (shifting maintenance to them), but that kills the "set and forget" value prop. The $7,200 MRR covers the maintenance tax. Below $3,000 MRR, this model doesn't pencil out.

## Validation Checklist Before Writing Code

1. **Find 5 people who pay for the problem today** — not "would pay," *currently pay* (spreadsheets, VAs, penalties). PermitTracker: GCs paid $500–$2,000/month to admin assistants for manual tracking.
2. **Confirm the data source is accessible** — no login walls, no CAPTCHAs, no rate limits that block 2,300 daily runs. Test with a throwaway script before committing.
3. **Calculate the "cost of failure"** — if your automation misses one critical event, what does the user lose? Permit expiration = $15,000+ in stop-work orders. High cost of failure = high willingness to pay.
4. **Verify switching cost > 0** — if they can export CSV and replicate in Airtable in 20 minutes, you don't have a business. PermitTracker's value is the *normalized, alerting, historical* layer — not the raw data.
5. **Estimate maintenance burden** — multiply parser count × 0.5 hours/month. If > 20 hours/month, you need a team or a different approach.

## Tools That Earned Their Keep

| Tool | Purpose | Cost |
|------|---------|------|
| Playwright | Browser automation | Free |
