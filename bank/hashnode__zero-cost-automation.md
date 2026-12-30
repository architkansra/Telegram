# Zero-cost automation

# Zero-Cost Automation: The Stack I Run on $0/Month

I run six automations that save me roughly eleven hours a week. The bill is zero dollars. Not because I found a loophole — because I stopped paying for tools that charge for work a free tier already does.

This is the exact setup.

## What "Zero-Cost" Actually Means Here

It doesn't mean free labor. It means free tiers plus self-hosted open source plus glue scripts. I spend time instead of money, and I'm honest about where that trade hurts (more on that at the end).

## The Tools (With Their Real Limits)

- **Google Apps Script** — free, runs on Google's infra, 6 min execution limit per run. I use it for sheet-to-email and sheet-to-Slack digests.
- **Make (free tier)** — 1,000 operations/month. Enough for low-frequency workflows. I use 1 scenario: new row in Airtable → create a Trello card → post a Discord message. That's 3 ops per trigger.
- **GitHub Actions** — 2,000 free minutes/month on public repos, 500 on private. I run a cron job at 6 AM that scrapes a competitor's pricing page and diffs it against yesterday's snapshot.
- **n8n self-hosted** — open source, runs on a $0 Oracle Cloud free-tier ARM instance. No operation limits. This is where the heavy lifting lives.
- **Cloudflare Workers free tier** — 100,000 requests/day. Used as a tiny webhook relay between tools that don't talk directly.

## One Concrete Workflow: Lead Digest

Every morning, a Google Sheet fills with leads from a form. Here's the automation:

1. Apps Script triggers on new row (simple trigger, no auth needed).
2. It POSTs the row as JSON to a Cloudflare Worker.
3. The Worker fans out: one request to n8n, one to Slack.
4. n8n enriches the lead — pulls company size from a public API, scores it 1-5, writes the score back to the sheet.
5. Slack gets a formatted message with score color-coded.

Time saved: ~45 minutes/day of manual triage. Cost: $0.

## How I Actually Build These (Step by Step)

1. **Write the trigger first.** Don't touch the automation tool until you can describe the exact event in one sentence. "When row added to sheet X" — good. "When something happens with leads" — not a trigger.
2. **Map the data shape.** Open a text file. Write the JSON you expect in and the JSON you need out. This single step has saved me hours of debugging in Make's visual editor.
3. **Build the dumb version.** Log everything. Don't transform. Just move data from A to B and print it.
4. **Add one transformation at a time.** Score, format, filter. Test each in isolation.
5. **Add error handling last.** A simple `try/catch` that writes failures to a "dead letter" sheet. I check that sheet every Friday.

## The Honest Limitation

Free tiers move. Make changed its pricing model once and my operation count dropped. GitHub Actions reduced free minutes for private repos. n8n self-hosted means I'm the on-call engineer — when the Oracle instance rebooted after a kernel update at 2 AM, my morning digest didn't fire and I found out from a client.

The trade-off is real: I pay in attention, not dollars. If your time is worth more than $40/hour and you're running more than five workflows, paid tools start winning. Below that threshold, zero-cost is genuinely free.

## My Rule of Thumb

Automate anything you do more than three times a week. Automate nothing you do less than twice a month. Everything in between — do it manually and revisit quarterly.
