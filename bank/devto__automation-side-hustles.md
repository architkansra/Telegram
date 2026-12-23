# Automation side hustles

# How I Turn Repetitive Tasks Into a $2k/Month Side Hustle (Without Quitting My Day Job)

Six months into my first automation gig, a client paid me $400 to do something that took me 90 minutes. The work itself: a Python script that scraped their supplier's price sheet every morning, compared it against their Shopify catalog, and emailed a diff when anything changed. Before that, an employee had been doing it by hand — copy-pasting between two browser tabs, every weekday, for two years.

That gap between "what someone pays a human to do slowly" and "what a script does in seconds" is the entire business model. Here's how I actually run it.

## What I sell

Not "automation" as a concept. Specific fixes for specific bottlenecks:

- **Lead routing**: a webhook that takes form submissions, dedupes against a Google Sheet, scores by company size, and drops high-intent leads into a Slack channel with a one-click reply template.
- **Invoice chasing**: a cron job that checks Stripe for overdue invoices, sends escalating follow-ups on day 3, 7, and 14, and logs everything to Notion.
- **Report generation**: a script pulling from three APIs, merging into a branded PDF, emailed to a manager every Monday morning.

I price these as one-off builds ($300–$1,500) plus an optional maintenance retainer ($75–$200/month). The retainer is where the real money stabilizes — most clients break something within 60 days of a site changing its HTML.

## The stack I actually use

I deliberately keep it boring:

- **Python** with `requests`, `beautifulsoup4`, `pandas`, and `reportlab` for PDFs
- **Make.com** or **n8n** when a non-technical client needs to tweak logic later themselves
- **Playwright** for anything that requires a real browser (login-gated dashboards, JS-rendered tables)
- **Stripe** for billing, **Calendly** for scoping calls, **Loom** for async demos

I avoid Zapier for client work beyond simple triggers — the per-task pricing punishes high-volume workflows and clients notice the bill.

## How I find clients

Cold outreach on LinkedIn worked once. Never again. What actually works:

1. **Niche communities.** I hang out in Slack/Discord groups for operations managers, e-commerce owners, and agency founders. I answer questions for free. After 3–4 helpful replies, someone DMs me.
2. **"I noticed your..." emails.** I find companies with manual processes visible in their public job postings ("must be comfortable with Excel and frequent data entry") and email the ops lead offering to remove that line item. Response rate is low but the intent is razor-sharp.
3. **Referrals from delivered work.** My best clients came from existing clients' vendors. After finishing a build, I ask: "Who else in your circle complains about data entry?"

## The honest trade-off

The limitation nobody mentions: you're selling *maintenance liability* disguised as a build. A script that works on day one will break. APIs change. Sites add Cloudflare. Clients change their minds about what counts as a "duplicate." I now quote 20% of the build price as a monthly retainer and explicitly exclude "new features" from it. Clients who refuse the retainer get a handover doc and a polite goodbye. Chasing broken free work from 8 months ago is how side hustles die.

## Numbers

Rough monthly shape at steady state:
- 2–3 new builds: ~$1,400
- 6 retainers at $125 average: ~$750
- Total: ~$2,150, ~12–15 hours/week

Not life-changing. But it's the highest hourly rate I've ever earned, and every script I write teaches me something I reuse on the next one. The compounding is the point.
