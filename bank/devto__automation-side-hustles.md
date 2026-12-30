# Automation side hustles

# How I Built a Side Hustle Automating Boring Work for Small Businesses

I run a small automation consulting side hustle that nets me roughly $1,200 to $1,800 a month for about eight hours of work per week. It started by accident: a friend who owns a cleaning company asked me to stop his office manager from spending two hours every Friday copying leads from a web form into a spreadsheet and then into a scheduling tool. I built the fix in an afternoon with Make (formerly Integromat) and a Google Sheets trigger. He offered to pay me $200 a month to maintain it. That was the seed.

This article is the playbook I wish I'd had, written from the practitioner side, not the guru side.

## What the work actually is

Most of what I sell is not "AI" or anything fancy. It's plumbing. Small businesses have five or six tools that don't talk to each other, and a human is doing the talking by hand. My job is to make the tools talk so the human doesn't have to.

Common jobs I've done:

- A real estate agent: new lead emails from Zillow get parsed, a contact created in HubSpot, a task assigned in Todoist, and a welcome SMS sent via Twilio. Previously took 12 minutes per lead. Now zero.
- A bookkeeper: bank transaction CSVs dropped in a Google Drive folder get split, categorized by vendor rules, and appended to a Notion database. Saved about four hours a week.
- An e-commerce seller: Shopify orders over $100 trigger a Slack message to the fulfillment team and a row in Airtable. Orders under $100 go straight to fulfillment silently.

None of these required code. All of them used Make, Zapier, or n8n.

## The stack I actually use

I keep the toolset narrow on purpose. More tools means more things that break at 2am.

- **Make** for complex multi-step flows with branching and error handling. This is my workhorse. The scenario editor is visual, which clients actually like seeing in a Loom video.
- **Zapier** when a client already has a Zapier account or when I need a trigger that only Zapier supports. More expensive per task, so I reserve it.
- **n8n** (self-hosted on a $6/mo Hetzner VPS) for clients who want to own their data or who have high task volumes. I charge a setup fee for this and hand over the instance.
- **Google Sheets** as the universal fallback database. Everyone understands a spreadsheet. When in doubt, write to a sheet.
- **Loom** for recording walkthroughs. Every deliverable gets a 3-5 minute video. This single habit cuts support questions by about 80%.

I deliberately do not touch custom Python scripts for clients. The moment something breaks, I become the only person who can fix it, and that is a trap.

## How I find clients

Cold outreach works, but only if it's specific. "I automate things" gets ignored. "I noticed your contact form emails go to a shared inbox and someone replies manually within 24 hours, here's a 90-second video of how I'd auto-route them" gets replies.

My channels, ranked by what actually converts:

1. Local Facebook groups and Nextdoor for service businesses (cleaners, landscapers, pet groomers). Low competition, high trust.
2. Upwork, but only for fixed-scope "build me a Zap" gigs. Hourly Upwork work in automation turns into endless scope creep.
3. LinkedIn posts showing a before/after workflow. I post one a month. Not viral, but two or three warm leads per post.
4. Referrals. Once I've done one good job for a client, asking "who else in your industry has this problem" works about half the time.

I aim for five new conversations a week. Two convert to a paid scoping call. One converts to a build. That ratio has held steady.

## Pricing

I price on value, not hours, but I anchor to hours internally so I don't work for free.

- **Scoping call**: free, 30 minutes, ends with a written proposal.
- **Small automation** (one trigger, 2-4 actions, no branching): $250-$400 flat fee.
- **Medium automation** (branching, error handling, multiple apps): $600-$1,200 flat fee.
- **Monthly retainer** for monitoring and small tweaks: $75-$200/month depending on complexity.

The retainer is where the real money is. A single automation breaks every few months when an API changes or a client changes a form field name. Without a retainer, I'd be doing free support forever. With it, I'm paid to notice.

My rule: never quote hourly. Clients will nitpick every minute. Flat fees reward me for being fast.

## A real example with numbers

A dental office wanted new patient intake forms (JotForm) to create a patient record in their practice management software (which has a clunky API), send a welcome email, and notify the front desk on Slack.

- Build time: about 9 hours spread over a week, mostly debugging the practice management API's weird authentication.
- Billed: $900.
- Effective hourly: $100/hr.
- Retainer
