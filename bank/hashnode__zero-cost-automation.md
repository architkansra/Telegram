# Zero-cost automation

# I Run 14 Automations for $0/Month — Here's the Stack

I got tired of paying $40–$60/month across Zapier, Make, and a handful of SaaS tools just to move data between apps. So I rebuilt everything on free tiers and open-source software. Fourteen automations run today on a budget of exactly zero, and most of them have been running for over a year without intervention. This is the stack and the patterns that made it work.

## The rule I set before rebuilding

No new subscriptions. That meant three allowed categories:

1. Free tiers that don't expire after a trial
2. Open-source tools I can self-host
3. Services I already pay for that have spare capacity (a VPS, a domain, an email inbox)

If a step couldn't be done within those three, I either cut the automation or redesigned it. That constraint sounds painful, but it forced simpler designs, which turned out to be more reliable.

## The stack

**GitHub Actions (free tier).** Public repositories get unlimited minutes; private ones get 2,000 minutes per month. I use Actions for anything that runs on a schedule and doesn't need to keep state between runs. Cron syntax in the workflow file, Python or Node script in the repo, secrets stored in repo settings. Zero cost, version-controlled, and I can trigger a run manually from the Actions tab when debugging.

**n8n, self-hosted.** This is the glue. I run it on an Oracle Cloud "Always Free" ARM instance — 4 OCPU, 24GB RAM, which is absurdly generous for a workflow engine. n8n gives me visual workflows, webhooks, and 400+ integrations without per-execution pricing. The catch: I'm responsible for updates and uptime. More on that below.

**Google Sheets as a database.** Not elegant, but it works for small datasets (under ~10,000 rows). The Sheets API is free within quota, and I can inspect and edit data without opening a database client. For anything larger or relational, I use SQLite on the same VPS.

**Gmail SMTP + a free Resend account.** Transactional email. Resend's free tier covers 100 emails per day and 3,000 per month, which is plenty for alerts and digests.

**A single VPS.** One machine runs n8n, a small SQLite instance, a static site, and a couple of Python services behind Caddy. Cost: already paid for, so marginal cost is zero.

## A concrete example: the daily price tracker

This is the automation that replaced a $15/month SaaS tool.

**What it does:** checks prices of 40 products on 6 retailers every morning, logs changes, emails me only when something drops by more than 5%.

**Steps:**

1. GitHub Actions cron fires at 06:00 UTC (`0 6 * * *`).
2. A Python script uses `requests` + `BeautifulSoup` to scrape each product page. Retailers change layouts, so I keep CSS selectors in a YAML config file rather than hardcoding them — when a selector breaks, I fix one file.
3. Results append to a Google Sheet via the Sheets API (service account credentials stored as GitHub secrets).
4. A second script compares today's prices to yesterday's and flags drops > 5%.
5. Flagged rows get sent to a n8n webhook, which formats an email and sends it via Resend.

**Failure handling:** if a scrape fails, the script writes `ERROR` to that row instead of skipping it. That way a broken selector shows up visibly in the sheet the next morning instead of silently disappearing. I also have GitHub Actions send me an email on workflow failure, so a completely broken run isn't silent.

**Time to build:** about 4 hours, mostly fighting selectors. **Time to maintain:** roughly 20 minutes per month when a site changes its layout.

## Patterns that made $0 work

**Prefer polling over real-time.** Webhooks are nicer, but polling on a cron is simpler and free. Most of my automations don't need sub-minute latency.

**Keep state in files, not memory.** GitHub Actions runners are ephemeral. Anything that needs to persist goes to Sheets, SQLite, or a repo commit.

**One tool per job, not one tool for everything.** Zapier wants to be your entire pipeline. Splitting across tools means each piece stays within free limits.

**Log everything to the sheet.** The sheet is my dashboard. I can see history, debug failures, and manually correct data without touching code.

## The honest trade-off

Here's the part that SaaS marketing won't tell you: **zero-cost automation trades money for attention.** I spend roughly 2–3 hours per month on maintenance — updating n8n, fixing broken selectors, rotating expired tokens, and restarting the VPS after an unplanned reboot. When I paid for managed tools, that time was zero but the bill was real.

There's also a reliability ceiling. GitHub Actions can be delayed by minutes during peak load. The free Oracle VM has been rebooted by the provider without warning twice. Resend's free tier has a daily
