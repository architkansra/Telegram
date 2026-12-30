# Automation side hustles

# The Side Hustle That Pays Me Monthly: Building One Automation at a Time

I build small automations for people who are drowning in manual work, and I charge for it. Not as an agency, not with a team — just me, a laptop, and a handful of tools I've gotten fast with over the years. This is the part that surprised me: most of my income doesn't come from the initial build. It comes from the monthly retainer clients pay to keep the thing running.

Here's how I actually do it, what I charge, and where it's fallen apart.

## What I Actually Sell

The pitch is simple: "I'll automate the boring part of your week." That's it. No "digital transformation," no "AI-powered solutions." I find one repetitive task, remove it, and hand back hours.

Common ones that have worked for me:

- **Lead routing**: form submission → CRM entry → Slack ping → email autoresponder, wired together in Make or n8n
- **Invoice chasing**: parse incoming invoices from email, log to a sheet, send reminders at day 7 and day 14, escalate at day 30
- **Report generation**: pull data from three sources (API + database + spreadsheet), format a PDF, email it to stakeholders every Monday
- **Onboarding sequences**: new hire added to a sheet → create accounts, send welcome email, schedule 30/60/90 check-in calendar invites

Notice none of these are glamorous. That's the point. Glamorous automations get built once and forgotten. Unglamorous ones run daily and break in interesting ways, which is where the retainer comes from.

## My Tool Stack

I've tried to keep this boring on purpose:

- **n8n** (self-hosted on a $6/month VPS) for anything touching client data I shouldn't route through third parties
- **Make** for clients who want a visual editor they can peek at without panicking
- **Zapier** only when a client already has a Zapier account and refuses to switch — I charge a 15% premium for the headache
- **Airtable** as the lightweight database for 80% of clients
- **Google Sheets** when the client's entire company already lives in it and I'd be fighting culture to move them
- **Puppeteer/Playwright** for the occasional "there's no API, so I'm scraping it" job, which I scope very carefully

I keep a folder of reusable modules: a Slack notifier, an error handler that posts to a Discord webhook, a rate-limit wrapper, a retry-with-backoff helper. Each new build starts at maybe 40% done because of these.

## Pricing That Actually Works

I started at $200 per automation. That was a mistake. Too cheap to care about, too cheap to maintain, and clients treated them as disposable.

Current structure:

- **Discovery + design**: $400 flat, credited toward the build if they proceed
- **Build**: $800–$2,500 depending on integrations and edge cases
- **Monthly retainer**: $75–$200/month for monitoring, fixing, and small changes

The retainer is the real business. A client paying $120/month for three years is $4,320 — far more than the original build. I have 14 retainer clients right now. Do the math and you'll see why I stopped chasing new builds as my primary focus.

I charge retainers by *complexity of the automation*, not by hours. A simple email router is $75. A five-step pipeline touching a payment system is $200. Clients understand this because they can map it to "how much would it hurt if this broke."

## How I Find Clients

Not cold outreach. I've tried it. It converts terribly for this kind of work because trust matters enormously when you're about to be inside someone's business systems.

What works:

1. **I automate something for myself first, then show it.** A workflow that takes my own messy inbox and turns it into a tidy daily digest. I show the before/after. People who have the same problem reach out.
2. **Referrals from existing clients**, which only started flowing once I'd done 5–6 good builds. Word of mouth in small business communities is strong; I now get 2–3 inbound leads a month I didn't solicit.
3. **Answering questions in communities** where operators hang out. Not pitching — actually answering. "Here's how I'd wire that up" with a screenshot. Half the time they ask if I'd do it for them.

I keep a simple spreadsheet of every person who's ever expressed interest, with a "last touched" column. I follow up every 90 days with something useful — a template, a teardown of a workflow I built, a freebie. No pressure.

## The Honest Part: What Breaks

Here's the trade-off nobody mentions in the "passive income automation" content: **automations break, and you are the person who gets the call.**

APIs change. A vendor updates their auth flow. A client renames a column in their spreadsheet and the whole pipeline silently stops. A rate limit you didn't anticipate bites you at 2am on a Tuesday.

I now build with these guardrails by default:

- **Dead-letter logging**: every failed run writes to a sheet with the payload and the error, so I can replay it
- **Idempotency**: rerunning a step twice shouldn't create duplicate records. I use unique keys everywhere, usually a hash of the source record ID + date
- **Alerting on silence**: if an automation that should run daily hasn't fired in 26 hours, I get pinged. Silence is worse than noise because nobody notices until the client does
- **Graceful degradation**: if the CRM is down, the lead goes to a fallback inbox with a clear subject line, not into the void

Even with all of this, I spend roughly 4–6 hours a week maintaining existing client automations. That's the cost of the retainer model. If I tried to do this with 30 clients I'd be underwater.

## The Ceiling I Hit

At around 12 retainer clients I realized I was the bottleneck. Each client's setup lived in my head. Onboarding a new client took 2–3 weeks. Offboarding or handing off to someone else was nearly impossible because nothing was documented.

I've started fixing this: every automation now has a one-page runbook — what it does, what credentials it uses, what to check first when it breaks, who to contact. Written for a stranger. It takes an extra hour per build and has already paid for itself twice when I was sick for a week and a client's automation needed a small fix that my notes made trivial.

## If You're Starting

Build one automation for yourself this weekend. Something that annoys you personally — expense tracking, email triage, a weekly summary of something. Get it working end to end. Then put it in front of three
