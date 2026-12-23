# Zero-cost automation

# How I Run a 7-Step Automation Stack for $0/Month (And Where It Quietly Breaks)

I run a one-person consulting practice. There is no ops team, no Zapier Pro subscription, and no budget line for "automation tooling." Everything below is built on free tiers, and the whole thing has been running long enough that I've stopped thinking about it — which is both the point and the danger.

Here is the actual stack, what each piece costs, and the one place I'd spend money first if I had it.

## The workflow

A prospect fills out a contact form. From that single event, seven things happen without me touching a keyboard:

1. **Tally** (free plan) receives the submission. I chose Tally over Google Forms because it supports hidden fields and conditional logic, which matters for routing different inquiry types.
2. A **Google Apps Script** trigger fires on the spreadsheet append, parses the row, and validates the email with a regex plus a domain MX check via a free DNS lookup.
3. A confirmation email goes out through **Gmail** from my own address — not a noreply — which keeps reply rates high.
4. A page is created in **Notion** (free workspace) with the lead's details, a status property set to "New," and a relation to a "Pipeline" database.
5. A **Telegram bot** I wrote in 40 lines of Python sends me a message with the lead's name, one-line summary, and a direct link to the Notion page. Telegram's Bot API costs nothing.
6. A booking link from **Cal.com** (free individual plan) is emailed back to the prospect with three suggested times pulled from my calendar.
7. A time-driven Apps Script trigger schedules a follow-up email 72 hours later if the Notion status is still "New."

Total monthly cost: $0. Total setup time: one weekend.

## The free-tier numbers that actually matter

People quote free tiers loosely. These are the limits I hit in practice:

- **Apps Script**: 6 minutes of execution per trigger, 20,000 URL fetches per day, 100 emails per day on a personal Gmail account (1,500 on Workspace). My lead volume is nowhere near these, but the 6-minute execution ceiling is the one that bites — a slow third-party API can stall a trigger silently.
- **Tally**: unlimited forms and submissions on the free plan at the time I built this. Worth verifying before you rely on it; free tiers drift.
- **Notion API**: 3 requests per second. Fine for one lead at a time, painful if I ever batch-import.
- **Cal.com**: free for individuals; team features are paid.
- **Telegram Bot API**: no documented rate limit that has affected me at this volume.

## The part nobody warns you about: silent failure

Here is the honest limitation, and it is the reason I would not recommend this stack to anyone running revenue through it at scale.

Free automation has no observability. When something breaks — an expired OAuth token, a renamed Notion property, a Cal.com API field that moved — the failure mode is almost always silence. The Apps Script trigger doesn't email me. The Telegram message doesn't arrive. The lead
