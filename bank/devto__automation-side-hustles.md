# Automation side hustles

# Automation Side Hustles That Actually Pay: A Practitioner's Field Notes

I have been running small automation projects on the side for roughly four years now. Some became real income, most died quietly, and a few are still paying me while I sleep. This is not a listicle of "10 ways to make money online." It is the map I wish someone had handed me before I wasted weekends building bots nobody wanted.

## What counts as an automation side hustle

By my definition: you build a system once that performs work repeatedly, and someone pays for the outcome or the system itself. The work can be scraping, data entry, report generation, inbox triage, lead enrichment, invoice processing, or monitoring. The key is that your ongoing labor is close to zero once it ships.

If you are still manually doing the task every week, it is freelancing, not automation. That distinction matters because the economics are completely different.

## The three models that have worked for me

**Model 1: Productized scraping as a service.** I charge a flat monthly fee to deliver a cleaned CSV or JSON feed of listings, prices, or contacts from a site that has no API. One project for a real estate analyst pays $400/month. I spend about two hours a month on maintenance. The stack is Playwright, a small Node script, cron on a cheap VPS, and a webhook to Google Sheets. Total infra cost: $6/month.

**Model 2: Internal tool resale.** I built a Slack bot that summarizes customer support tickets into a weekly digest for my day job. Then I packaged it and sold it to three other small SaaS companies for $150/month each. Same codebase, minor config differences per client. That is $450/month for roughly four hours of setup per client, then nothing.

**Model 3: Workflow automation for non-technical clients.** This is the most common request I get. A small business owner pays me $300 to $800 to connect their tools with n8n or Make. Zapier gets expensive fast at volume, and clients hate recurring SaaS bills, so owning the workflow on a VPS saves them money and lets me charge a setup fee plus a small maintenance retainer.

## The honest math

Here is what my last twelve months looked like across all automation income:

- Scraping service: $4,800/year, ~24 hours maintenance
- Slack digest resale: $5,400/year, ~12 hours maintenance
- Workflow builds: $3,600 in one-off fees, ~60 hours of build time
- Total: roughly $13,800 for about 96 hours of work

That is about $144/hour if you only count hours worked. But that ignores the failed projects, the learning curve, and the months where nothing sold. Realistically, my effective hourly rate across the full four years is closer to $40. Still good, but not magic.

## Tools I actually use

I have tried almost everything. Here is what survived:

- **Playwright** over Puppeteer. Better debugging, better selectors, and the trace viewer has saved me countless times when a site changes its markup.
- **n8n self-hosted** over Zapier for anything beyond five steps. The cost difference at scale is enormous and the logic is more flexible.
- **PostgreSQL** as the source of truth for any data that matters. SQLite is fine for prototypes. JSON files are a trap.
- **Hetzner or DigitalOcean** VPS. A $6/month droplet runs most of my projects.
- **Uptime Kuma** for monitoring. Free, self-hosted, catches broken scrapers before the client notices.
- **Beekeeper Studio** for quick database inspection.

I stopped using Puppeteer, BeautifulSoup for JS-heavy sites, Zapier for high-volume flows, and Google Sheets as a primary database. Sheets as a delivery format for clients is fine. Sheets as storage is a mistake.

## How to find the first client

This is where most people stall. My first three clients came from the same path:

1. I posted in two niche Facebook groups and one Slack community where my target buyers already hung out. Not "freelance gigs" groups. Groups full of operations managers and analysts.
2. I offered the first build free in exchange for a testimonial and permission to use the result as a case study. That cost me a weekend. It returned three paid referrals.
3. I stopped pitching "automation" and started pitching outcomes. "I can get you a daily CSV of every new listing in your territory" lands. "I do web scraping and API integration" does not.

Cold outreach with a specific, researched offer converts far better than a portfolio site. I have a portfolio. It has never directly produced a client.

## The failure modes nobody warns you about

**Sites change.** A selector breaks, the scraper returns empty data, and you do not notice for three days because you had no monitoring. I now alert on row count drops. If yesterday's scrape had 400 rows and today's has 12, something broke.

**Clients under-specify.** "Just get me the data" means they want 40 fields cleaned, deduplicated, and geocoded. Write a spec. Get them to approve it in writing. Scope creep is the silent killer of automation income.

**Rate limits and bans.** Residential proxies cost money. Rotating user agents is not enough. If your scraper gets banned mid-project, your margin evaporates. Budget for proxies on any serious scraping work and factor them into pricing.

**Legal gray areas.** Scraping public data is generally legal in most jurisdictions, but terms of service violations can still get you sued or banned. I avoid scraping anything behind a login, anything with personal data, and anything where the site operator has clearly signaled they do not want it. When in doubt, I ask the client to confirm they have rights to the data.

## One honest limitation

The ceiling on pure automation income is lower than the gurus suggest, and it is lumpy. I had a six-month stretch with zero new clients. Automation is not passive income in the early stages. It is a product business with a sales problem, and the sales part does not automate easily. If you are not willing to do outreach, write specs, and handle client communication, the technical work alone will not sustain it.

## Where I would start today

If I were beginning now with no clients and no portfolio, I would do this in order:

1. Pick one painful, repetitive task I already do at work or see a friend do.
2. Build the automation for myself first. Prove it works for a month.
3. Find five people in a niche community who have the same pain. Offer to build it for them free for a testimonial.
4. Convert one into a paid retainer. Use that case study to pitch the next ten.
5. Only after three paying clients would I consider packaging it as a SaaS product.

Skipping step two is the most common mistake. You cannot sell an automation you have not run yourself.

## Final thought

The best automation side hustles are boring. They move data from one
