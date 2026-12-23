# Zero-cost automation

# Zero-Cost Automation: How I Run a 12-Step Workflow for $0/Month

I automate more of my daily work than anyone I know, and my monthly tooling bill is exactly zero. Not because I found a magic unlimited free tier — those don't exist — but because I stopped chasing all-in-one platforms and started stitching together free tiers that each do one job well.

Here's the honest version of how that works, including where it breaks.

## What "zero-cost" actually means

Zero-cost automation isn't free forever, and it isn't free at scale. It means: for the volume and complexity I personally operate at, every tool I use has a free tier that covers me, and I haven't hit any paid wall yet. The moment my volume crosses a threshold, I'll either pay or re-architect. That's the deal I signed.

The real skill isn't finding free tools. It's designing workflows that stay *under* the limits of the free tiers I picked. That constraint shapes every decision below.

## The stack

These are the tools I actually use, in the order they appear in my pipeline:

- **Google Apps Script** — runs on top of Google Sheets/Docs/Drive. Unlimited executions for personal use, generous daily quotas (6 min per execution, 90 min total per day). I use it for anything that touches Google data.
- **Make.com** (free tier) — 1,000 operations/month. I treat this as my glue layer. One "operation" is one module execution, so a 5-step scenario costs 5 operations per run. That math matters.
- **n8n (self-hosted)** — open source, runs on a $0 Oracle Cloud free-tier VM. Unlimited workflows, limited only by the VM's 1 OCPU and 1 GB RAM. I moved anything Make couldn't handle for free onto this.
- **GitHub Actions** — 2,000 minutes/month on free accounts. I use it for scheduled jobs that don't need a UI: scraping, file generation, deploys.
- **Cloudflare Workers** — 100,000 requests/day free. Edge functions for webhooks that need sub-100ms response.
- **Notion API** — free with any Notion account. My human-facing dashboard lives here.

Total cost: $0. Total hours spent maintaining it: roughly 3-4 per month, mostly fixing things that broke.

## A concrete workflow: lead capture to follow-up

Let me walk through one real automation end to end. It captures form submissions, enriches them lightly, logs them, and sends a follow-up email. About 14 steps, all free.

**Step 1 — Trigger.** A Tally form (free tier, unlimited submissions) posts a webhook to a Cloudflare Worker.

**Step 2 — Validation.** The Worker checks for required fields and rejects junk. Returns 200 OK to Tally so it doesn't retry.

**Step 3 — Enrichment.** Worker calls a free email-verification API (I use a service with a 100-checks/day free tier). If invalid, drop it.

**Step 4 — Storage.** Worker writes a row to a Google Sheet via Apps Script endpoint. The Sheet is my source of truth.

**Step 5 — Routing.** Apps Script checks a "priority" column (based on a simple keyword match in the message field). If priority, it calls Make.com webhook.

**Step 6 — Make scenario (3 operations).** Reads the row, creates a Notion page, sends a Slack message to me. Three modules = three operations.

**Step 7 — Follow-up email.** Make's Gmail module sends a templated reply from a dedicated Gmail account. One more operation.

**Step 8 — Scheduled digest.** GitHub Actions runs daily at 09:00 UTC, reads the Sheet via Apps Script, builds a markdown summary, commits it to a private repo. I read it with my morning coffee.

That's 8 logical steps, ~6 operations per submission on Make, plus one GitHub Actions run per day. At my volume (roughly 80 submissions/month), I use ~480 Make operations and ~30 GitHub minutes. Both well under limits.

## The design rules that keep it free

These are the rules I impose on myself. Breaking any of them usually means a bill appears within a week.

1. **One source of truth per data type.** My leads live in one Sheet. Notion is a *view*, not a database. If I let Notion become the source of truth, I'd need the paid API tier for bulk operations.

2. **Filter before you automate.** I validate and dedupe at the edges (the Worker, then Apps Script) so Make only ever processes clean rows. Every junk row that reaches Make costs an operation.

3. **Prefer polling over webhooks where volume is low.** For the daily digest, polling once a day is cheaper than maintaining a webhook listener. Counterintuitive, but true at small scale.

4. **Batch whenever possible.** GitHub Actions runs once daily, not per-event. One 2-minute run beats sixty 1-second runs, even though the total compute is similar — the overhead of cold starts and per-run setup dominates at small durations.

5. **Keep state in plain files.** JSON in a GitHub repo, CSV in a Sheet. No database. Databases are where free tiers end.

## Where it breaks: the honest trade-off

Here's the part most "free automation" articles skip.

**The maintenance tax is real.** Free tiers change. Make reduced their free operations from 1,000 to... well, it's been stable, but I've watched other services cut free tiers with 30 days' notice. Twice in the past two years I've had to migrate a workflow off a service that changed its pricing. That's 6-10 hours of rework each time, for $0 saved.

**Debugging is worse.** Without paid observability, I'm grepping logs across six systems. When a submission disappears, I check the Worker logs, then the Sheet, then Make's execution history, then the Notion API response. There's no single pane. I've lost leads because of this — probably 3-4 over the past year that I never traced.

**Concurrency is the hidden killer.** Free tiers often have tight concurrency limits. Make's free tier allows limited parallel executions. If 15 form submissions arrive in one minute, some queue up and time out. I've had to add a queue (a Sheet column with a "processed" flag
