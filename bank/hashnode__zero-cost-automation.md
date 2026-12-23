# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Run for Free

I've been automating parts of my workflow for years, and the honest truth is that 80% of my automations cost me nothing to run. Not "free trial" nothing. Actually free. The catch is that you trade money for attention, and most people aren't willing to pay that bill.

Here's the stack, the limits I've hit, and the one place I finally started paying.

## What "Zero-Cost" Actually Means

Free tiers exist because companies want you hooked. That's fine — use them honestly. A zero-cost automation is one where you stay inside the free limits permanently, not one where you'll "upgrade later." If your automation breaks the moment you hit a paywall, it was never free; it was a demo.

The rule I follow: if an automation would cost money to scale, I only build it if the free tier covers my actual usage by at least 3x. That buffer is what keeps it free through normal growth.

## The Stack

**Make.com** — 1,000 operations per month on the free tier. I use this for anything that needs visual branching. One "operation" is one module execution, so a 5-step scenario burns 5 ops per run. 1,000 ops sounds like a lot until you realize a scenario running every 15 minutes eats ~14,400 ops/month. I set schedules to hourly or daily for free-tier scenarios and never touch sub-hourly polling.

**n8n self-hosted** — This is the real workhorse. I run it on a free Oracle Cloud Always Free instance (2 OCPU, 1GB RAM, runs 24/7). Unlimited executions. The setup took me an afternoon: Docker, a reverse proxy, basic auth. The trade-off is that I'm now the sysadmin. When it goes down at 2am, nobody calls me except me.

**Google Apps Script** — Still the most underrated free automation tool. Triggers run every minute, there's no ops limit beyond execution time (6 minutes per run), and it talks to every Google service natively. I use it for email triage, Sheets transformations, and Drive file routing. The editor is clunky and debugging is painful, but it's been running reliably for years.

**GitHub Actions** — Free for public repos, 2,000 minutes/month for private. I use it for scheduled scraping and data pulls. Cron syntax, YAML config, logs included. The limitation: you can't easily store state between runs, so I push results to a Google Sheet or a free Supabase project.

**IFTTT** — I barely use it anymore, but the free tier still gives you 2 applets. Good for simple phone-to-service bridges. That's it. Don't build business logic here.

**Supabase free tier** — 500MB database, 1GB storage, 50,000 monthly active users. I use it as a state store for n8n workflows that need to remember things between runs. The free project pauses after a week of inactivity, which has bitten me twice. I now have a cron job pinging it every 6 days.

## A Concrete Example: Lead Capture to CRM

Here's one I built that saves me about 4 hours a week.

**The problem:** Leads come in via a web form, a Typeform, and occasionally a forwarded email. They were landing in three places and I'd manually copy them into a Notion database.

**The build:**
1. Typeform has a webhook on submission. I pointed it at an n8n workflow.
2. The workflow normalizes the payload — name, email, source, timestamp — using a Set node.
3. It checks Supabase for an existing contact by email. If found, it appends a "touch" record. If not, it creates a new contact row.
4. It then creates a Notion database page via the Notion API node.
5. For the email leads, I have a Gmail filter that labels them "lead-inbound." An Apps Script runs every 5 minutes, reads unread labeled emails, extracts the sender and subject, and POSTs to the same n8n webhook. One endpoint, multiple sources.

**Cost:** $0. Time to build: about 6 hours over two evenings. Maintenance: maybe 20 minutes a month when a field name changes upstream.

**The honest part:** The email parsing breaks whenever someone sends a lead with an unusual subject line. I've spent more time tuning that regex than I care to admit. A paid tool like Zapier with better email parsing would handle it, but I'm stubborn.

## The Trade-Off Nobody Mentions

Zero-cost automation is not free. It's paid in a different currency.

When you pay for Zapier or Make's paid tier, you're buying:
- Someone else's uptime guarantee
- Someone else's documentation
- Someone else's support queue when things break
- Faster execution and shorter polling intervals

When you self-host n8n on a free VM, you're buying none of that. You get flexibility and zero recurring cost, but you own every failure mode. I've had workflows silently fail for three days because an API changed its response shape and my error handling was lazy. A paid platform would have alerted me. I noticed because a client mentioned they hadn't heard from me.

That's the real cost of free: your attention, spent on maintenance, is the price. If your time is worth more than the subscription, pay for the subscription. I run a mix — paid Make for client-facing automations where reliability matters, free n8n for internal stuff where a day of downtime is annoying but not catastrophic
