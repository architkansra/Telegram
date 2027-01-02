# Zero-cost automation playbooks

# The Zero-Cost Automation Playbooks I Actually Run Every Week

I run three small income streams and a content pipeline, and for the first eighteen months I paid for exactly zero automation tooling. Not because I'm cheap — because I wanted to prove the workflows were worth automating before I paid to make them faster. Here's what survived.

## Playbook 1: The "Reply to Lead" Loop

When someone emails a question about a product, I have about four hours before the lead goes cold. I didn't want to pay for a helpdesk, so I built the loop on free tools.

**Stack:** Gmail filters + Google Sheets + Zapier free tier (100 tasks/month) + a saved reply template.

**How it runs:**
1. Gmail filter catches anything with "question", "price", or "how" in the subject and routes it to a label.
2. Zapier watches that label and appends sender name, email, subject, and timestamp to a row in Google Sheets.
3. A second Zap triggers a webhook to my phone via Pushbullet (free tier) so I get a buzz with the subject line.
4. I reply from a saved template in Gmail, then manually mark the Sheet row "replied."

**The honest cost:** Zapier's free tier caps at 100 tasks per month across all Zaps. With three Zaps running, I hit that cap around day 22 most months. When I do, I either pause the lead-capture Zap (rarely — leads are the revenue) or the Sheet-logging Zap (acceptable, since I can backfill manually). I've never lost a lead because of it, but I have lost data I wished I'd kept.

## Playbook 2: The Content Recycling Engine

One long article becomes a week of social posts. I used to do this by hand and it took 90 minutes per article. Now it takes 12.

**Stack:** Google Docs + a free n8n instance on Railway (the free hobby tier, roughly 500 hours/month of compute) + Buffer's free plan (3 channels, 10 scheduled posts).

**How it runs:**
1. I write the article in Google Docs with H2 headings marking each section.
2. A Python script (running on n8n's code node) splits the doc at H2s and extracts the first two sentences of each section as a "teaser."
3. Each teaser becomes a draft post in Buffer, one per day, staggered.
4. I review and approve in Buffer's queue — this is the only step I can't automate well, and I stopped trying after the third time a teaser accidentally included a footnote.

**The honest limitation:** Buffer's free plan only allows scheduling ten posts ahead. That means I can't queue a full month from one article; I queue what I can and revisit. The trade-off is real: I save 78 minutes per article but spend 20 minutes every third day topping up the queue. Net still positive, but it's not the "set and forget" story I'd like to tell.

## Playbook 3: The Invoice Chaser

Late invoices are the silent killer of small freelance income. I automated the reminder sequence.

**Stack:** Wave (free invoicing) + Zapier free tier + Gmail.

**How it runs:**
1. Wave sends invoice. Zapier watches for "invoice sent" webhook.
2. On day 7, Zapier sends a polite reminder email from my Gmail (templated).
3. On day 14, a firmer reminder with the invoice attached.
4. On day 30, a "final notice" email and a row added to a "Collections" Sheet.

**What I didn't automate, and why:** I deliberately do not automate the final phone call or the decision to pause work for a non-paying client. That judgment call is worth 30 seconds of my actual attention, and automating it once cost me a relationship I valued. I learned that lesson on client number four.

## What I Gave Up

The free stack has a ceiling. Specifically: no multi-step branching logic without Zapier's paid tier, no real analytics on what's working, and no centralized dashboard. I keep a manual log in a spreadsheet because there's no free tool that shows me all three playbooks in one view. That log takes me about ten minutes a week to maintain, and it's the part of the system I'd pay to eliminate first.

## The One Rule That Made It Work

Every automation had to save me more time in a month than it took to build and maintain in that month. If a Zap took four hours to debug and saved me twenty minutes a week, it failed the test and I deleted it. About a third of what I built got deleted. That's not failure — that's the filter.

If you're starting: pick one playbook, the one that costs you the most repetitive time, and automate only that. Don't build three at once. I did, and the debugging overlap nearly killed the whole project.
