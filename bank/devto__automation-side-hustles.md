# Automation side hustles

# The Quiet Automation Side Hustle That Replaced My Freelance Gigs

I automate boring business processes for small companies. No AI hype, no “prompt engineering.” Just connecting tools so humans stop copy-pasting between tabs. It started as a way to escape hourly freelance work and turned into a steadier income stream than any client project I’d had before.

## What I Actually Sell

Businesses don’t buy “automation.” They buy back their Fridays. The offers that land consistently are narrow:

- Lead routing: form submission → CRM record → Slack alert → calendar invite
- Invoice follow-ups: unpaid invoice at day 7, 14, 30 with escalating tone
- Reporting: nightly pull from three sources into one spreadsheet emailed to the owner
- Onboarding: signed contract → welcome email → task creation → invoice

I charge a setup fee plus a small monthly retainer. A typical build is 4–8 hours. Setup runs $300–$800 depending on complexity. Retainers run $50–$150 per month for monitoring and small tweaks.

## The Stack I Use

I keep it deliberately boring so I can debug at 11 p.m. without crying.

- **n8n** (self-hosted on a $5 VPS) for anything with branching logic or custom code
- **Make** when the client wants a visual editor they can poke at
- **Python** for scraping, PDF generation, or anything the no-code tools choke on
- **Airtable** as a lightweight database and admin panel
- **Stripe** for billing my own retainers

One workflow I’m proud of: a client’s new Stripe payment creates an Airtable row, generates a receipt PDF with Puppeteer, emails it, and posts a summary to their team Slack. They reclaimed roughly five hours a week of manual work.

## How I Find Clients

Cold outreach rarely works for me. What does:

1. **A free 20-minute audit call** where I screen-share and watch them do the task by hand
2. **A one-page diagnosis doc** ($99, credited toward the build) listing the steps, failure points, and estimated hours saved
3. **The build**, delivered with a Loom walkthrough
4. **A retainer**, framed as “I’ll babysit this so you don’t have to”

I also post short before/after clips on LinkedIn showing a cursor doing tedious work versus the same result appearing automatically. Those posts outperform anything I’ve written about strategy.

## Pricing That Survives Scope Creep

I learned the hard way that “just one more field” is where margins die. My rules now:

- Fixed scope doc signed before I touch a node
- Change requests go into a backlog priced per item
- Retainer covers monitoring and bug fixes, not new features
- Anything touching a new third-party API gets a separate quote

## The Honest Trade-off

The limitation nobody mentions: you become the on-call janitor for other people’s brittle processes. When a vendor changes their API or a client’s Zap silently breaks, the angry email lands in your inbox. I mitigate it with error monitoring, versioned workflows, and a clear SLA that says “business hours only.” But the emotional tax is real, and it’s the reason I cap myself at a small number of active retainers instead of scaling aggressively.

## Start Small

Pick one process you personally hate doing. Automate it for yourself first. If it saves you real time, package it. Your first client will probably be someone who watched you do it badly for years and finally wants it done right. That’s enough to begin.
