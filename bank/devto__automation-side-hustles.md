# Automation side hustles

# The Automation Side Hustle I Actually Ran for a Year

I ran a small automation side hustle for about fourteen months before I quit my day job for it, and the part nobody tells you is that the money came from the boring stuff. Not AI agents, not flashy dashboards — invoice parsing, spreadsheet reconciliation, and the kind of email triage that makes small business owners want to throw their laptops out a window.

Here's what worked, what didn't, and what I'd do differently.

## The Setup

I charged a flat monthly retainer: $150 to $400 per client, depending on how many workflows I maintained. I had six clients at peak. That's not a fortune, but it covered my rent and left evenings free.

My stack was intentionally boring:

- **n8n** self-hosted on a $6/month VPS for orchestration
- **Make.com** (formerly Integromat) for clients who wanted a hosted UI they could click through
- **Google Sheets** as the database of last resort — every client already had one
- **OpenAI API** only where parsing unstructured text was genuinely necessary, never as the default
- **Zapier** only when a client's IT department refused anything else

I avoided custom code for the first six months. That was a mistake in one direction — I rebuilt three workflows from scratch when the no-code tools hit their limits. But it also meant I shipped fast and charged sooner.

## The Workflow That Paid the Most

A small accounting firm had three staff manually copying line items from supplier PDFs into their accounting software. Roughly twelve hours a week across the team.

I built this:

1. Inbound email rule forwarded supplier PDFs to a dedicated address
2. n8n caught the email, extracted the attachment
3. PDF-to-text via a small Python script (the one place code earned its keep)
4. GPT-4o parsed the text into structured JSON — vendor, date, line items, totals, tax
5. A validation step checked totals against line items; mismatches flagged a Slack message instead of writing bad data
6. Valid rows wrote to Google Sheets, which their accounting software already imported nightly

Total build time: about nine hours spread over two weekends. Monthly maintenance: maybe thirty minutes. Retainer: $350/month.

The validation step was the part that mattered. The first version skipped it and wrote garbage twice in the first week. The client nearly fired me. I added the check, and they never had a problem again.

## Pricing Lessons

I started too cheap. My first client paid $75/month and I spent four hours onboarding them. That's $18.75/hour for work that required judgment. I raised prices for the second client to $200 and nobody blinked.

The pricing rule I settled on:

- **$150/month** for one or two simple triggers (new row → email, form → Slack)
- **$300/month** for anything involving document parsing or multi-step logic
- **$400+/month** for workflows I had to monitor weekly

I also charged a one-time setup fee equal to one month's retainer. Clients who wouldn't pay setup fees were invariably the ones who churned in month two.

## The Honest Limitation

Here's the trade-off nobody advertises: **you're on call for other people's broken systems.**

When a client's vendor changed their PDF layout, my workflow broke and I got the angry email. When Google Sheets hit its API rate limit during a busy morning, I got the angry email. When Make.com had an outage, I got the angry email. The retainer model means you're selling reliability, and reliability is invisible until it fails.

I handled this by building alerts into everything — every workflow had a failure path that pinged me on Slack within sixty seconds. I also kept a "status page" — a single Google Sheet per client showing green/red per workflow. It took ten minutes a week to maintain and prevented roughly half the anxious client emails.

But I still lost two clients because I was slow to respond during a vacation. If I were doing it again, I'd build in a backup operator from month one — another freelancer I trusted, with shared access, splitting on-call.

## How to Start

If you want to try this, don't pitch "automation." Pitch a specific fix.

Don't say: "I automate business processes."

Say: "I noticed your team copies invoice data by hand. I can have it done automatically for $200/month, and if it doesn't save you five hours a week, you pay nothing."

Specificity closes deals. Guarantees remove risk. The first client is the hardest; after two or three, referrals do the work.

Build your first workflow for free for someone you know. Document everything — screenshots, Loom videos, a one-page README. That documentation becomes your portfolio and your sales tool.

And keep a changelog. When a client asks "what have you actually done for me this month," a dated list of fixes and improvements turns a cancellation conversation into a renewal.

## The Number That Matters

Track **hours per dollar** per client. Not revenue. Hours.

I had one client paying $400/month who consumed eight hours a month in support. That's $50/hour. I had another paying $200/month who consumed forty minutes. That's $300/hour. The second client was worth ten times more, and I almost dropped them because the number looked small.

Revenue is ego. Margin is the business.
