# Automation side hustles

# Building an Automation Side Hustle That Actually Pays

I started building automations for clients about three years ago, starting with a single Make.com workflow that scraped a spreadsheet and sent Slack alerts. That one project earned me $200. Since then, I've built a small practice around it — nothing revolutionary, but it now covers my rent most months. Here's what I've learned about turning automation skills into actual income.

## The Work That Clients Actually Pay For

Most people think automation side hustles mean building complex bots or AI agents. In reality, the work that pays reliably is boring. Clients pay for:

- **Lead routing**: A form submission that creates a CRM contact, sends a Slack message, and adds a row to a tracking sheet. I charge $300–$600 for this and it takes about two hours.
- **Reporting pipelines**: Pulling data from three sources (usually Stripe, a marketing tool, and Google Analytics), formatting it, and emailing a weekly summary. $500–$1,200 depending on sources.
- **Invoice follow-ups**: When a payment is overdue, automatically send a polite reminder, then escalate. $250–$400.
- **Onboarding sequences**: New client signs a contract → welcome email → task creation in Asana → calendar invite. $400–$800.

Notice the pattern. None of these are clever. They're all "when X happens, do Y, Z, W." The value isn't technical sophistication — it's that the client doesn't have to do it manually anymore.

## My Actual Stack

I've tried to keep the toolset small:

- **Make.com** for orchestration. It's visual, clients can read the scenarios, and the pricing is reasonable ($10.59/month for the Core plan handles most side-hustle volume).
- **Zapier** when the client already has it. I don't force migrations.
- **n8n** self-hosted on a $5/month VPS for clients with data privacy concerns or high volume. The learning curve is steeper but it's free and flexible.
- **Google Sheets and Airtable** as the "database" layer for most small clients. They understand spreadsheets. They don't understand Postgres.
- **A simple Node.js script** hosted on Railway ($5/month) when I need custom logic that no-code tools can't handle cleanly.

I used to offer Airtable builds as standalone projects. I stopped. Clients would hire me to build an Airtable base, then never maintain it, then blame me when it broke. Now I only build Airtable as part of a full automation — and I include a 30-minute Loom video walking through maintenance.

## Pricing: What I Actually Charge

My current rate structure:

- **Small single-flow automation**: $250–$500, 1–3 hours of work
- **Multi-step workflow with error handling**: $600–$1,500, 4–8 hours
- **Full system build** (3–5 connected workflows): $2,000–$5,000, spread over 2–3 weeks
- **Monthly maintenance retainer**: $150–$400/month for monitoring and small fixes

I charge a 50% deposit upfront and 50% on delivery. I learned this after two projects where clients disappeared after receiving the first version. The deposit isn't about trust — it's about ensuring they're serious before I block my calendar.

## Finding Clients

This is the part people skip. I get work three ways:

1. **Upwork**, specifically the "Automation" category filtered to $500+ budgets. Response rate is low (~10%), but the clients who respond are usually legitimate. I send a short proposal with one specific suggestion based on their posting, not a template.

2. **Cold outreach to agencies**. Marketing agencies, bookkeeping firms, and real estate teams all have repetitive processes. I send a two-paragraph email: "I noticed [specific thing]. I build automations that handle this. Here's a 60-second Loom showing one I built for a similar firm." Open rates around 15%, reply rate around 3%. But one client is worth months of Upwork grinding.

3. **Referrals from past clients**. This took about a year to kick in. Now roughly 40% of my work comes from referrals, usually with the phrase "they automated our X."

## The Honest Limitation

Here's the trade-off nobody talks about: **maintenance burden grows faster than revenue.**

Every automation I build is a liability. APIs change. Passwords expire. A client updates their CRM and the field names shift. Make.com throws an error at 2 AM because Stripe changed a webhook payload. I've been woken up by "your automation stopped working" emails more times than I'd like.

I now build in error handling and monitoring from day one — Slack alerts when a flow fails, retry logic, and a weekly "health check" scenario that pings all critical flows. Even with that, I spend roughly 20% of my automation time on maintenance of old builds, not new revenue. If I stopped selling tomorrow, I'd still be working 8–10 hours a month keeping existing systems alive.

That's the real ceiling of this side hustle. You can automate a lot, but you can't fully automate the automations. Plan for that before you promise a client "set it and forget it."

## Getting Started If You're New

If you have no automation experience, don't start with client work. Build three things for yourself:

1. A workflow that pulls your bank transactions into a spreadsheet and categorizes them.
2. An automation that drafts (not sends) a reply to emails from a specific sender.
3. A daily digest that summarizes three RSS feeds or newsletters into one email.

These teach you the patterns: triggers, filters, data transformation, and error handling. Then find one small business owner — a friend, a local service provider — and offer to automate one painful task for free in exchange for a testimonial. That testimonial is worth more than the $300 you'd have charged.

After that, the market decides. If people keep asking for more, you have a business. If they don't, you have a useful skill and maybe 10 hours a week back. Both outcomes are fine.
