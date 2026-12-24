# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Run for Free

I automate the boring parts of my work with a budget of exactly zero dollars. Not "freemium until it hurts" zero — genuinely zero, month after month. The trick is not finding one magical free tool. It is stacking small, boring pieces that each cost nothing and only break occasionally.

This is what I actually run.

## What "Zero-Cost" Really Means

Let me be honest up front: zero-cost automation is never free. You pay in time, in maintenance, and in the occasional 2 a.m. "why did this stop working" debugging session. The money bill is zero. The attention bill is real.

If your time is worth more than the task saves, this is the wrong approach. I only automate things I would otherwise do at least once a week, for at least five minutes each time. Anything less frequent is not worth the upkeep.

## The Four Layers I Use

I think of every automation as four layers. Each layer has a free option I trust.

**1. Triggers — how something starts**

- `cron` on any machine I already own. Five fields, runs forever.
- RSS feeds for "new content appeared" triggers. Almost every site still publishes one.
- Webhooks from services that support them (many free tiers include outbound webhooks).
- Email filters that forward matching messages to a parser.

**2. Logic — what happens next**

- **n8n**, self-hosted. The community edition is free and open source. I run it in a single Docker container on a box I already pay for (shared with other projects). Node-based, visual, easy to debug.
- **Node-RED** when I want something lighter and more IoT-flavored.
- Plain **Python with `schedule` or system cron** when the flow is under thirty lines. Sometimes a script is just simpler than a canvas.

**3. Storage — where state lives**

- **SQLite** for anything structured. One file, no server, no credentials to leak.
- **Google Sheets** as a human-readable log. Free, and non-technical teammates can read it.
- Flat JSON files for configuration and small caches.

**4. Delivery — how I find out**

- **Telegram bot** via the Bot API. Free, instant, and I already have the app open.
- **Discord webhooks** for team-facing alerts.
- **Email via SMTP** from a free provider's transactional endpoint.

## A Concrete Flow: Invoice Reminder

Here is one I actually use, described as steps you could rebuild in an afternoon.

1. A cron job fires every weekday at 09:00.
2. A Python script reads a Google Sheet listing invoices: columns for client, amount, due date, paid flag.
3. For each row where `paid = false` and `due date <= today + 3 days`, it builds a reminder message.
4. The script POSTs the message to a Telegram bot chat.
5. It also writes a log line to a local SQLite file: timestamp, client, amount.
6. Once a month, a second cron job emails me a summary of the SQLite log.

Total cost: zero. Total runtime: about four seconds. Maintenance in the last year: one bug fix when a client name contained a comma that broke my CSV parser. I switched to reading the Sheet via the API instead of exporting CSV. Fixed in twenty minutes.

## The Hidden Tax

Three things will eat your time if you are not careful:

**Rate limits.** Free APIs throttle. I hit this with a weather check that polled every minute and got banned for an hour. Fix: poll every fifteen minutes and cache the result. Most "real-time" needs are actually "every few minutes" needs.

**Credential rotation.** Free tiers expire tokens. I keep all credentials in one `.env` file per project and a checklist of which ones expire. When something breaks, I check the checklist first. It is boring and it works.

**Silent failures.** A cron job that fails quietly is worse than no automation. Every flow I keep has at least one notification on failure: a Telegram message, a nonzero exit code logged, something. If I cannot tell it broke, I cannot trust it.

## When I Actually Pay

I have one rule: I pay when the free version costs me more than two hours of maintenance per month. That has happened exactly twice.

Once for a hosted database when SQLite on a shared box kept getting locked by concurrent writes. Once for a managed queue when I needed guaranteed delivery and retries. Both times the bill was small and the relief was immediate.

Everything else stays on the free stack.

## The Honest Limitation

Here it is, plainly: this approach scales with *my* attention, not with load. If a flow needs to run for someone else, with uptime guarantees and support, the free stack is the wrong foundation. It is a personal toolchain, not a product backend. I treat it like a workshop, not a factory.

If you are a solo practitioner or a small team with more time than budget, this works. If you are selling reliability to customers, pay for the boring parts and spend your attention where it matters.

Start with one flow. Pick the task you dread most this week. Automate just that. Get it running for a month without touching it. Then add the next one. That is how the zero-cost stack actually gets built — one small, boring, reliable piece at a time.
