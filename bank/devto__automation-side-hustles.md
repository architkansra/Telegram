# Automation side hustles

# How I Built an Automation Side Hustle That Pays for Itself

I sell small, boring automations to small businesses. Nothing flashy — no AI chatbots, no “digital transformation” decks. Just glue between tools they already pay for. A typical job is a $300 flow that saves someone three hours a week of copy-pasting. I charge once, hand it over, and move on. It is not passive income, but the math works out well enough that I keep doing it.

Here is what the work actually looks like.

## The niche I picked

I narrowed to three tasks that every small business hates and nobody wants to do by hand:

- Copying new Shopify orders into a Google Sheet for the bookkeeper
- Sending a follow-up email 48 hours after a form submission if no reply
- Slack alert when a customer leaves a 1- or 2-star review

These are not problems a business owner thinks about as “automation projects.” They are just irritations. That is exactly why they pay. When I describe the finished thing as “your inbox stays empty and the sheet fills itself,” they nod and ask how much.

## What I charge

My pricing ladder, from simplest to most involved:

- $120 — single trigger, single action (e.g., form submission → Slack message)
- $250 — two-step flow with a filter or delay
- $450 — multi-branch flow with error handling and a retry path
- $700+ — anything touching accounting or invoicing, because the stakes are higher

I quote a fixed price after a 15-minute call. I do not bill hourly. Hourly billing invites scope creep and turns a clean $300 job into a $900 argument.

## The tools

I keep the stack small so I can debug fast:

- **Make.com** for 80% of jobs. Visual, easy to hand off, clients can see what is happening.
- **n8n** self-hosted on a $5 VPS when a client wants data to stay off third-party servers.
- **Zapier** only when the client already has an account and wants to own it.
- **Python + cron** for anything Make cannot express cleanly, like parsing a weird CSV format from a legacy supplier.

I avoid low-code platforms that charge per task once volume grows. A client sending 5,000 events a month will quietly hate a per-task bill. I warn them about this during the quote.

## A concrete example

A landscaping company wanted review monitoring. The flow I built:

1. Poll the review API every 15 minutes.
2. If rating ≤ 2, send a Slack message to `#reviews` with the customer name, text, and a link.
3. Create a Trello card in “Needs Response” with a due date 24 hours out.
4. Send the owner an SMS only if the review mentions “damage” or “refund.”

Build time: about 5 hours including testing. Charge: $400. The owner’s previous process was checking three review sites manually each morning. He told me it saved roughly 30 minutes a day, which is about 12 hours a month. At his hourly rate, the automation paid for itself in the first week.

That is the pitch I lead with: time saved in the first month, not features.

## How I find clients

I do not run ads. Three channels have worked:

- **Local business groups.** I attend one monthly meetup and offer to automate one painful task for free for a member. Two of those freebies turned into $1,200 of paid work each.
- **Upwork**, but only with a narrow profile. I list “Make.com / Zapier automation for SMBs,” not “software engineer.” Specific profiles convert better than broad ones.
- **Referrals from bookkeepers.** Bookkeepers see every messy handoff their clients do. I give a bookkeeper 10% of the first project from any referral. It is the cheapest marketing I have.

## My delivery process

I keep it tight so I do not bleed hours:

1. **Discovery call (15 min).** I ask them to screen-share and do the task live while I watch. I time it. If it takes under 4 minutes, it is usually not worth automating unless it runs many times a day.
2. **Written spec (1 page).** Trigger, actions, filters, what happens on failure. I send this before quoting. If they cannot agree on the spec, I walk away. This single step has saved me more hours than anything else.
3. **Build in a sandbox.** I use test data, never their real customers, until the last step.
4. **Walkthrough (30 min).** I record a Loom showing the flow running with their real data. I also show them where to look when something breaks.
5. **Handoff + 30-day support.** After 30 days, support is $40 per incident or a $60/month retainer. Most pick the retainer after the first month.

## Honest limitation

Maintenance is the part nobody warns you about. An API changes, a field gets renamed, a client adds a new product line and the filter no longer matches — and suddenly your $300 job needs a $150 fix. I now build a 20% “future breakage” buffer into every quote and put it in the spec that I am not responsible for upstream changes beyond 30 days. Even so, I spend roughly one day a month fixing things I built months ago.
