# Automation side hustles

# How I Built a $1,200/Month Side Hustle Automating Other People's Boring Work

Six months ago I sold my first automation to a real estate agent. It was a 40-line Zapier flow that copied new leads from a Facebook form into her CRM, sent a follow-up email, and created a Slack ping. She paid $150. It took me 90 minutes. That ratio is what got me hooked.

I'm not a consultant. I'm a developer with a day job who wanted income that didn't require trading hours for dollars forever. Automation side work is the closest thing I've found to that, because the asset you build keeps running after you stop working on it. Here's the actual playbook.

## The Service, Defined Precisely

I don't sell "automation." That word is too vague and clients don't know what it costs. I sell one of three concrete deliverables:

1. **Lead capture glue** — new lead somewhere → CRM entry → notification → welcome email. Price: $150–$400 one-time.
2. **Reporting pipeline** — pull data from 2–3 sources → combine in Google Sheets → email a formatted summary weekly. Price: $300–$800 one-time, plus $30/month hosting.
3. **Document generation** — form submission → fill a template PDF → email it → log it. Price: $200–$500 one-time.

Each of these is a weekend project. Each is something the client could theoretically do themselves but won't, because they're running a business, not debugging webhooks.

## The Toolchain I Actually Use

I tried building everything custom in Python with cron jobs. That was a mistake for the first two months — clients don't want to host your code, and you don't want to be on call for server updates. Now I use:

- **Make.com** (formerly Integromat) for 70% of projects. Visual, handles retries, has a built-in scheduler, and clients can be given read-only access to watch their own runs.
- **n8n** self-hosted on a $6/month VPS for clients who have data privacy concerns or who need something Make's pricing doesn't fit (high-volume runs).
- **Zapier** only when the client already has an account and specifically asks for it. Their task pricing punishes anything that runs more than a few hundred times a month.
- **Google Apps Script** for the reporting pipelines that live entirely inside a client's Google Workspace. Zero hosting cost, which means I can charge less and still profit.

I stopped offering "custom code" as a default. If a job genuinely needs Python, I quote it separately at $80/hour and usually the client decides Make can do 90% of it after all.

## Finding Clients (The Part Everyone Gets Wrong)

I did not find clients on Upwork. I tried. The race to the bottom on price there made a $400 project take three days of messaging.

What worked: I made a list of 40 local service businesses — realtors, accountants, HVAC companies, wedding photographers, small law firms. I went to each website, found one thing that was clearly being done by hand (a "request a quote" form that probably went to an inbox nobody checked, a spreadsheet of appointments emailed weekly), and sent a one-paragraph email:

> "Hi [name], I noticed your quote request form on the site. I build small automations for local businesses — happy to set up one that sends you a text the moment someone submits it, plus logs it to a spreadsheet, for $200 flat. No monthly fee unless you want me to host it. Want me to send a 60-second video of how it works?"

Response rate: about 1 in 8. Conversion from response to paid: about 1 in 3. That's a client every 24 emails or so. Not glamorous, but it's predictable, and local businesses pay faster and complain less than SaaS startups.

## Pricing and the Scope Trap

My first three projects I undercharged badly because I didn't define what was *not* included. Now every proposal has a "not included" line:

- Not included: ongoing monitoring of the third-party services I integrate with.
- Not included: changes to the source data format after delivery.
- Not included: training sessions beyond one 30-minute handoff call.

The 30-minute handoff is real and important. Clients who don't understand their own automation break it, then blame you. I record a Loom walking through "here's where to look when something stops working" and that single habit cut my support load by maybe 70%.

## The Honest Limitation

Here's the part that took me a year to admit: **automation work is lumpy, and the lumps are not all revenue.** A Make.com module updates its API, a client's Google account gets restructured, a webhook endpoint changes — and suddenly a flow that ran fine for six months silently stops. You get a message on a Tuesday that says "the thing stopped working" and you're debugging someone else's business problem for free, because you built it.

My mitigation: I charge $30/month "care" retainers to a handful of clients where the automation is genuinely critical to their revenue. That converts unpredictable free support into predictable small income, and it's honest about the fact that these systems need a human nearby. I cap myself at five care clients. Beyond that, the retainer income isn't worth the interruption cost to my day job.

The other limitation: this doesn't scale into a big business. It's a one-person service with a ceiling around $2,000–$3,000/month before you start hiring or building a product, and at that point you're running an agency, not a side hustle. I decided to stay small. That decision is the reason it's still fun.

## If You're Starting Tomorrow

1. Pick one niche. I'd suggest real estate agents or accountants — they have repetitive data work and they spend money on tools.
2. Build one demo automation in Make.com using public data (a weather API to a spreadsheet is fine). Record a 60-second Loom of it.
3. Email 20 local businesses in that niche with the template above.
4. Charge $200 for the first one. Undercharge slightly to get a testimonial and a case study. Then raise to $300.
5. Put every delivered automation in a Notion
