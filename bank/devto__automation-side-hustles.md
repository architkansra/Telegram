# Automation side hustles

# The Automation Side Hustle That Actually Pays: Building Small Workflows for Small Businesses

I make roughly $1,800 to $2,400 a month on the side selling tiny automation setups to businesses that still do things by hand. Not enterprise RPA. Not AI agents. Just small, boring workflows: "when a new row appears in this Google Sheet, send a Slack message and create a contact in HubSpot." Ten to twenty minutes of work per client, charged as a one-time build plus a monthly maintenance retainer.

This post is the playbook I wish I had when I started.

## The market you're actually selling to

Every small business has a person whose job is to copy data between systems. The receptionist who types web form leads into a spreadsheet. The bookkeeper who downloads a CSV from Stripe and re-uploads it into QuickBooks. The ops manager who sends a follow-up email manually 24 hours after a quote goes out.

That person costs $20–$40 an hour. A workflow that removes two hours of their week pays for itself in days. You are not selling "automation." You are selling back someone's Tuesday afternoon.

The mistake I made early on was pitching the technology. Nobody cares about n8n or webhooks. I now lead with the time saved and the error rate eliminated. "You'll stop losing leads because someone forgot to check the inbox." That lands.

## The stack I actually use

I standardized on three tools and stopped chasing new ones:

- **n8n** (self-hosted on a $6/month VPS) for anything with branching logic, loops, or data transformation. It's open source, so I can hand the client the workflow JSON if they ever want to self-host.
- **Make** (Integromat) for clients who want a hosted, visual editor they can poke at without calling me. I bill the Make subscription through my own account and mark it up 30%.
- **Zapier** only when a client already has a Zapier account and refuses to migrate. The per-task pricing gets expensive fast, so I use it as a last resort.

For scraping or anything the no-code tools can't do, I drop into a small Python script on the same VPS, scheduled with cron, pushing results to a webhook that n8n picks up.

## Finding the first five clients

I did not run ads. I did three things:

1. **Audited my own network.** I messaged fifteen former coworkers and small business owners I knew and asked one question: "What's the most annoying copy-paste task in your week?" Four of them had an answer worth building. Two became paying clients.
2. **Offered a free audit.** I'd sit with a business owner for thirty minutes, watch them work, and write down every manual handoff I saw. Then I'd quote fixing the top one for a flat price. Conversion rate on the audit was about one in three.
3. **Cold outreach to operations managers**, not founders. Founders are busy and skeptical. Ops managers are evaluated on efficiency and have budget authority for small tools. I sent short messages referencing a specific process I noticed on their public job postings or website. Roughly one reply per twenty messages, one client per ten replies.

## Pricing that doesn't make you broke

I price in three tiers now, learned the hard way:

- **Single workflow build:** $300–$600 depending on complexity. Fixed price, scoped tightly. "When X happens, do Y and Z." Anything beyond that is a new quote.
- **Monthly retainer:** $75–$200/month per client for monitoring, small tweaks, and hosting. This is where the actual recurring money is. Eight clients on retainers is a car payment plus some.
- **Hourly overflow:** $95/hour for work that doesn't fit a fixed scope. I rarely use this; clients hate uncertainty and I hate tracking hours.

The rule I broke for too long: never do the first build for free. A free build sets the anchor at zero. Even $150 establishes that this is paid work. I now charge a "pilot price" of $150 for the first workflow with a new client, credited toward a full build if they continue. That single change cut my flaky-client rate in half.

## A concrete example with real numbers

A local insurance broker had two staff members manually entering quote requests from a web form into their CRM, then sending a templated acknowledgment email. About ninety minutes a day across both of them, plus occasional lost leads when nobody checked the inbox over lunch.

I built one n8n workflow: form submission triggers a webhook, deduplicates by email address against the CRM, creates the contact, tags it by product line, and sends a personalized acknowledgment with the assigned agent's name. If the form is incomplete, it routes to a "needs review" Slack channel instead of silently failing.

Build time: four hours, including testing edge cases. Price: $450. Retainer: $100/month for monitoring and tweaks. The client saved roughly thirty hours of staff time in the first month and stopped losing leads. They've since referred two other brokers.

## The limitation I have to be honest about

The unglamorous truth: **you are the on-call engineer for every workflow you ship.** APIs change, auth tokens expire, a SaaS vendor restructures their webhook payload, and suddenly a client's "automatic" process stops working silently. No-code tools do not tell anyone when something breaks; they just stop.

I handle this with three habits, and it's still the worst part of the job:

- A daily n8n execution log review. Ten minutes, every morning. Failures are visible there before the client notices.
- Error branches on every workflow that send me a message when anything fails, not just the happy path.
- A written handoff document per client so that if I'm sick or busy, someone else can read it and restart the thing.

Even with all three, I've had a client's lead flow break for two days because HubSpot changed an endpoint and I missed the alert. I refunded the month and fixed it in an hour. That's the trade-off: the money is genuinely passive-ish, but the failure modes are yours personally. If you want zero maintenance, this is the wrong side hustle. If you don't mind being the person whose phone buzzes when a Zap breaks at 6pm, the income is steady and the work is genuinely satisfying.

## Where to start this weekend

Pick one tool. Build three workflows for your own life: one that saves you time, one that you could sell, one that's slightly too ambitious. The third one teaches you the edges. Then
