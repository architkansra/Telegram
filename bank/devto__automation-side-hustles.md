# Automation side hustles

# Automation Side Hustles: What Actually Pays and What Doesn't

I've been selling automation work on the side for about three years now. Not the "build a SaaS and retire" kind — the unglamorous kind where a small business owner pays me $300 to stop copying data between two spreadsheets by hand. This post is what I wish someone had told me before I built my first workflow.

## The short version

There's a wide gap between automation that looks impressive and automation that someone will pay for. The pay gap is roughly 10x, and it correlates almost inversely with how cool the automation looks on a screen recording.

The stuff that pays: boring, repetitive, error-prone tasks with clear before/after numbers. The stuff that doesn't: clever AI pipelines that save "hours" nobody was actually tracking.

## What I've actually sold

Here's a honest inventory of revenue by category, roughly:

- **Data entry elimination** (CSV → database → email summary): ~40% of revenue, $200–$800 per job
- **Reporting dashboards** (pull from 3–5 sources, weekly PDF/Slack): ~25%, $500–$2,000
- **Lead capture → CRM routing**: ~20%, $300–$1,200
- **Scraping + enrichment**: ~10%, $400–$1,500, but the most support-heavy
- **"AI automation"** (LLM summaries, classification): ~5%, and only when bolted onto one of the above

The AI work is the smallest slice because clients can't point at a number and say "this saved me money." The CSV work is the biggest slice because a bookkeeper who was spending 6 hours/week on manual entry can immediately see that 6 hours back.

## The tool stack I actually use

I tried to be tool-agnostic. I'm not. Here's what survived:

- **n8n** (self-hosted) for anything with logic, branching, or more than 3 steps. Free, runs on a $5 VPS, and clients don't need accounts.
- **Make** (formerly Integromat) when a client wants to own the workflow themselves. The visual editor is the easiest handoff.
- **Zapier** only when a client already has a paid account and refuses to migrate. The per-task pricing punishes high volume.
- **Python + Playwright** for scraping. Nothing no-code handles pagination, CAPTCHAs, and dynamic content reliably.
- **Google Sheets** as the universal interface. Every client understands a spreadsheet. Build the output there first; add the fancy dashboard later.

I stopped using Airtable for client deliverables. It's great until a client's IT department asks why their data lives on a third-party SaaS and whether it's SOC 2. The answer to the second question is "no, and also please stop looking at it."

## Pricing that has worked

My formula: estimate hours of manual work the task replaces per month, multiply by a blended rate of $25/hour (roughly what a VA costs), then charge 3–6 months of that value as a flat fee.

Example: a client spends 8 hours/week reconciling invoices. That's ~32 hours/month × $25 = $800/month saved. I charge $2,400–$4,800 for the build. This sounds steep until you realize it pays for itself in 3–6 months, and I've never had a client push back who understood their own time cost.

Retainers: I charge $100–$300/month for maintenance on anything I built. About 60% of clients take it. The ones who don't usually come back within a year when an API changes and their workflow breaks at 2am.

## The honest limitation

Here's the trade-off nobody puts in the course: **automation work is support work forever.** Every workflow you ship is a small machine that depends on someone else's API staying stable, and APIs change. I once built a gorgeous 14-node Make scenario for a real estate agent. Worked perfectly for 11 months. Then Zillow changed an endpoint, the whole thing broke silently for three weeks, and the agent lost ~40 leads before anyone noticed.

The fix isn't better engineering — it's monitoring. Every workflow I ship now has a daily "did it run and produce non-zero output?" check that emails me. That check has saved me from at least a dozen silent failures. Budget 20% of your build time for monitoring and alerting, and price accordingly.

## If you're starting from zero

1. Pick one industry you already understand. Don't automate for "small businesses" in general.
2. Find 5 people in that industry and ask what they copy-paste most. Not what they wish was automated — what they actually do by hand today.
3. Build the automation for free for one of them, in exchange for a testimonial and permission to screen-record the before/after.
4. Use that recording as your entire sales pitch. Nobody buys automation from a description; they buy it from watching 6 hours of manual work collapse into 4 seconds.
5. Charge the next one.

The first three builds will take 4x longer than you estimate. By build ten, you'll have templates. By build twenty, you'll have a niche reputation and inbound leads.

## One more thing

Don't lead with AI. I know it's tempting. I know clients ask for it. But "add ChatGPT" to a workflow that doesn't need it is how you turn a 2-hour build into a 2-week support nightmare of hallucinated outputs and edge cases. Add AI only when the task genuinely requires judgment — classification, summarization, extraction from unstructured text — and even then, put a human review step in front of anything that goes to a customer.

The boring automations are the ones that pay. Build those first.
