# Zero-cost automation

# Zero-Cost Automation: Building Workflows That Pay for Themselves

I run a one-person business and my monthly software budget is close to zero. That constraint forced me to learn automation properly instead of buying my way out of busywork. Over the years I've built workflows that handle the repetitive parts of my week without spending a cent on tools. Here's the exact stack and the order I'd build it in if I were starting again.

## The Free Tier Is Enough If You Stack It Right

Most people fail at zero-cost automation because they try to do everything in one tool. The trick is chaining free tiers across different services so each one stays within its limits. My core stack:

- **Make.com** (free tier: 1,000 operations/month) — the glue
- **Google Sheets** — database and queue
- **Gmail + filters + labels** — intake
- **GitHub Actions** — scheduled scripts
- **Notion** — knowledge base
- **Telegram Bot API** — notifications
- **Zapier** (free tier: 100 tasks/month) — backup glue for single triggers

Used together, these cover 90% of what I automate. I only pay when a workflow generates revenue that justifies it.

## Workflow 1: Inbox to Action Items (saves 3 hrs/week)

The problem: client emails arrive, I read them, I forget to act. Sound familiar?

**Steps:**
1. Create a Gmail label called `Action Required`.
2. Set a filter: emails from client domains OR containing "please" / "can you" / "need" auto-get the label and star.
3. In Make.com, trigger: new email matching label `Action Required`.
4. Action 1: append a row to Google Sheet `Tasks` with columns: Date, From, Subject, Link, Status.
5. Action 2: send a Telegram message to myself with the subject + a deep link to the email.
6. Action 3: mark email as read (so it stops nagging me).

**Result:** every client request becomes a tracked row and a phone notification. I process them in a single 30-minute batch instead of throughout the day.

## Workflow 2: Content Repurposing Pipeline (saves 5 hrs/week)

I write one long-form piece, then need it chopped into posts. Manual version took an hour per piece.

**Steps:**
1. Write the long-form piece in Notion with a consistent heading structure (H2 = section titles).
2. Make.com watches a Notion database property "Status = Ready to repurpose".
3. On trigger, fetch the page content via Notion API.
4. Use a small Python script (hosted on GitHub Actions, runs free) to split content into: 5 tweet-length hooks, 3 LinkedIn paragraphs, 1 email newsletter body.
5. Append all outputs to a Google Sheet `Content Queue` with a `Posted?` column.
6. Schedule posts manually from the queue — I kept posting manual because auto-posting got me shadowbanned once and I'd rather spend 10 minutes than risk reach.

The script is ~60 lines using regex on markdown. No AI API needed for the splitting; I do add AI editing later but the plumbing is free.

## Workflow 3: Lead Capture and Follow-up (saves 2 hrs/week, +revenue)

**Steps:**
1. A simple HTML form on my site POSTs to a Make.com webhook.
2. Make validates the email with a free regex check (no paid verifier).
3. Append to Google Sheet `Leads`.
4. If the lead came from a specific source tag, branch:
   - Source A → send templated email via Gmail API with a relevant PDF link.
   - Source B → add to a Notion "Warm Leads" board.
5. Schedule a follow-up: Make's built-in delay module waits 4 days, then checks if `Status = Contacted`. If not, sends a reminder email and a Telegram ping.
6. Weekly: GitHub Actions runs a script that reads the sheet, computes conversion rate by source, and emails me a summary.

## Workflow 4: Invoice and Payment Tracking (saves 1 hr/week)

**Steps:**
1. When I send an invoice email, I BCC a special address (Gmail filter routes to label `Invoices Sent`).
2. Make triggers on that label, extracts amount + client from the email body with regex, appends to sheet `Revenue`.
3. When payment arrives (bank notification email contains "payment received"), Make matches it to the unpaid row by amount + client name.
4. Updates status to `Paid`, stamps date.
5. If unpaid after 14 days, Telegram reminder fires daily until resolved.

This one is ugly but reliable. The matching logic fails on partial payments, which I handle manually.

## GitHub Actions: The Secret Free Worker

Most people forget GitHub Actions is free for public repos (2,000 minutes/month for private). I use it for:

- Scheduled reports (cron syntax, runs in UTC)
- Heavy data processing that would burn Make.com operations
- Scraping public pages I monitor (price trackers, competitor blogs)

Example cron I use: `0 6 * * 1` = every Monday 6am UTC. Cheap, reliable, version-controlled.

**One gotcha:** GitHub disables scheduled workflows on repos with no activity for 60 days. I keep a dummy commit script that touches a file weekly so nothing goes dormant.

## The Honest Limitation

Here's the trade-off nobody mentions: zero-cost automation has a **maintenance tax**. Free tiers change, break, or get discontinued. In the last two years I've had to migrate one workflow off a free service that shut down, and another when a free API added authentication that broke my parser. Budget roughly 2-3 hours per month just keeping things alive. If your time is worth more than ~$30/hour, paid tools start making sense — and that's the real decision, not the sticker price.

Also: Make.com's free tier operations count resets monthly, and a runaway loop can burn them in hours. I once had a 400-operation accident from a misconfigured filter. Always add a "max 1 execution per trigger" guard and test on a copy of your sheet first.

## Where to Start

Don't build all four workflows. Pick the one that wastes the most hours per week, build it in a weekend, run it for a month, then add the next. My order was: inbox → content → leads → invoices. Yours might differ.

The goal isn't zero cost forever. It's zero cost until the automation proves its value — then you upgrade the pieces that earn their keep, and keep the rest free.
