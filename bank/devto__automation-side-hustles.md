# Automation side hustles

# I Built Three Small Automation Side Hustles With Zapier and n8n. Here's What Actually Paid.

I've spent the last few years building automation systems for my own work, and somewhere along the way I started selling the surplus as side income. Nothing fancy. No agency. No cold outreach army. Just three small, boring automations that ran quietly in the background and paid for themselves many times over.

This is a write-up of what I built, what each one earned, and where each one broke.

## Hustle 1: Lead-Routing Automation for a Local Real Estate Agent

A realtor friend was losing inbound leads because she couldn't respond to Zillow inquiries fast enough. I built a Zapier workflow: Zillow lead email → parsed by Zapier's Email Parser → contact created in HubSpot → Slack DM to the agent with the lead's phone number and a templated reply she could send with one tap → automated follow-up email at 24 hours, 3 days, and 7 days if no reply was logged.

I charged a $300 setup fee and $45/month for maintenance and tweaks.

What actually happened: the follow-up sequence converted two extra deals in the first three months. She kept paying without complaint. Total side income from this one client over a year: roughly $840. Not life-changing. But it was passive after the first weekend of building it.

The honest limitation: Zapier's task limits bit me once when a listing went viral locally and burned through a month's task allowance in four days. I had to upgrade her to a higher Zapier tier and eat the difference for that month. If I'd built it on n8n self-hosted from the start, that wouldn't have happened. I've since migrated most clients to n8n.

## Hustle 2: Invoice-Overdue Chasing Bot

Small service businesses hate chasing invoices. I built an n8n workflow for a consulting firm: when an invoice in QuickBooks passed 14 days overdue, it sent a polite reminder email from the firm's own address (not a bot domain, which mattered a lot for open rates), logged the send in a Google Sheet, and escalated to a phone call task in their CRM at 30 days.

I priced this at $500 setup, $60/month. The firm saved roughly 6 hours a week of manual chasing and collected about $9,000 in overdue invoices in the first month that had been sitting for 45+ days.

I sold the same template — with client-specific tweaks — to three more businesses over six months. Total revenue across all four: about $3,400 in setup fees plus $240/month recurring.

The limitation nobody warns you about: clients will ask you to customize tone for different client types. "Firm but warm for residential, more direct for commercial." That sounds simple until you're managing four slightly different tone branches in a single workflow. I now scope customization explicitly in the contract: one tone per automation, additional tones billed hourly.

## Hustle 3: Social-Listening Digest for a Niche Newsletter

A newsletter operator wanted to know whenever specific keywords appeared on Reddit, X, or in relevant Substack comments. I built an n8n workflow using RSS feeds, the Reddit API, and a basic keyword filter, with a daily digest email at 7am containing the top 15 mentions ranked by engagement. I added a simple sentiment score using a cheap LLM call on each mention.

Setup: $400. Monthly: $75 for hosting and API costs, which I marked up to $120.

This one was the most fun to build and the least stable. Reddit's API changes broke the feed twice. The sentiment scoring occasionally hallucinated — once labeling a genuinely angry thread as "neutral-positive," which the client caught and was not pleased about. I added a human-review step before the digest went out, which killed some of the automation magic but kept the client.

## Tools and Numbers That Actually Matter

- **n8n self-hosted on a $6/month DigitalOcean droplet**: ran all three automations for under $15/month total in infrastructure. Zapier would have cost me $40-80/month at the same volume.
- **Make.com**: I tried it for one client. It's genuinely prettier than n8n. I stuck with n8n because of cost and because I can version-control workflows as JSON.
- **Stripe for billing**: I set up recurring invoices and stopped chasing my own payments. Fitting, given Hustle 2.
- **Total time investment**: roughly 40 hours of build time across all three, spread over three months. About 4 hours/month of maintenance combined.

## What I'd Do Differently

I'd pick one niche and go deeper instead of three scattered ones. Lead routing for realtors, invoice chasing for agencies, social listening for newsletter operators — each one required learning a different industry's vocabulary and pain points. If I'd focused only on invoice chasing, I could have productized it as a template and sold it twenty times instead of four.

The other thing: I underpriced setup fees early on. $300 for a working lead-routing system that made a client $40,000 in additional deals is a bad deal for me. I now quote setup fees at roughly 10% of the estimated annual value the automation creates, with a floor of $500.

## The Honest Trade-off

Automation side hustles sound like passive income. They're not. They're low-touch income with a maintenance tax. APIs change. Clients want tweaks. Something breaks on a Saturday. The money is real but the "set and forget" framing is a lie — it's more like "set, babysit lightly, and hope nothing catches fire during your vacation."

If you want truly passive income, this isn't it. If you want $500-1,500/month of fairly boring recurring revenue that you can run from a laptop alongside a day job, it's one of the better paths I've found. The barrier to entry is genuinely low: Zapier, n8n, and Make.com all have free tiers, and every small business has at least three processes they hate doing manually.

Start with one. Pick a process you personally find tedious. Automate it for yourself first. Then find someone who has the same tedious process and charge them to not have it anymore.
