# Zero-cost automation

# Building Production Automation Without Spending a Dollar

I've spent the last three years automating everything from invoice processing to social media scheduling without paying for a single SaaS subscription. My monthly tooling bill is exactly $0. Here's how I do it, where it breaks, and what I'd do differently.

## The Stack That Costs Nothing

**Compute:** GitHub Actions (2,000 free minutes/month on private repos, unlimited on public). I run 47 workflows across 12 repositories. Average monthly usage: 1,200 minutes. Plenty of headroom.

**Scheduling:** GitHub Actions `cron` syntax. Runs on UTC. I learned the hard way that `0 9 * * 1-5` means 9 AM UTC, not 9 AM EST. Now I use `tzdata` in my Docker containers and set `TZ=America/New_York` at the workflow level.

**Storage:** GitHub Artifacts (90-day retention, 2 GB limit per repo). For anything longer, I push JSON to a private Gist via the API—unlimited storage, versioned, queryable via `gh api`.

**Secrets:** GitHub Environments with protection rules. Production deploys require manual approval. Staging auto-deploys. Zero cost, audit trail included.

**Monitoring:** Workflow run logs + a custom `on: workflow_run` job that posts failures to a private Discord webhook. Takes 15 lines of YAML. No Datadog, no PagerDuty.

## A Real Workflow: Invoice → Notion → Email

Every Monday at 8 AM EST, this runs:

```yaml
name: Process Invoices
on:
  schedule:
    - cron: '0 12 * * 1'  # 8 AM EST = 12 UTC
  workflow_dispatch:

jobs:
  fetch:
    runs-on: ubuntu-latest
    env:
      GMAIL_APP_PASSWORD: ${{ secrets.GMAIL_APP_PASSWORD }}
      NOTION_TOKEN: ${{ secrets.NOTION_TOKEN }}
      NOTION_DB_ID: ${{ secrets.NOTION_DB_ID }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: python fetch_invoices.py
      - uses: actions/upload-artifact@v4
        with:
          name: invoices
          path: invoices.json
  
  enrich:
    needs: fetch
    runs-on: ubuntu-latest
    steps:
      - uses: actions/download-artifact@v4
        with:
          name: invoices
      - run: python enrich.py
      - uses: actions/upload-artifact@v4
        with:
          name: enriched
          path: enriched.json
  
  notify:
    needs: enrich
    runs-on: ubuntu-latest
    env:
      DISCORD_WEBHOOK: ${{ secrets.DISCORD_WEBHOOK }}
    steps:
      - uses: actions/download-artifact@v4
        with:
          name: enriched
      - run: python notify.py
```

**fetch_invoices.py** uses `imaplib` to search Gmail for `from:invoices@vendor.com subject:invoice has:attachment since:last-monday`. Downloads PDFs to `/tmp`, extracts text with `pdfplumber`, regexes for amount/vendor/date/invoice-number. Outputs structured JSON.

**enrich.py** hits the Notion API, checks for duplicates (vendor + invoice_number + amount), creates new pages with properties: Status (Select), Amount (Number), Due Date (Date), PDF URL (Files). I store the PDF in a private GitHub Release asset—`gh release upload` via CLI—then link it in Notion.

**notify.py** formats a summary: "3 new invoices, $4,250 total, 2 due this week." Posts to Discord. If any invoice > $5,000, also emails me via `smtplib`.

Total runtime: 42 seconds. Cost: $0.

## The Hidden Costs Nobody Mentions

**Debugging is painful.** No local replay. You push a fix, wait 3 minutes for queue, watch logs, realize you forgot to escape a backslash in regex, push again. I've started writing a `act` wrapper that mocks the GitHub context locally, but it's imperfect—`actions/checkout` behaves differently, secrets aren't available.

**Rate limits are real.** GitHub API: 5,000 requests/hour per token. Notion: 3 requests/second. Gmail IMAP: undocumented but I've hit temporary blocks after 200 connections in an hour. I added exponential backoff with `tenacity` and jitter. Still get 429s during tax season.

**No observability.** You get logs. That's it. No traces, no metrics, no alerting on latency. I added a `duration_seconds` field to my JSON artifacts and a separate workflow that queries the API, computes p50/p95, posts to Discord weekly. It's 80 lines of Python. Works, but it's DIY all the way down.

**Secrets rotation is manual.** No Vault integration. When my Notion token expires (yearly), I manually update the Environment secret. I have a calendar reminder. If I miss it, workflows fail silently until I notice.

## The Trade-off I Accept

**You own the reliability.** When a paid tool goes down, you tweet at support. When your GitHub Actions workflow fails at 3 AM because the Gmail IMAP server returns a transient error, you own the retry logic, the alerting, the manual re-run, the explanation to your accountant why the invoice wasn't in Notion.

I accept this because the alternative—$200/month for Zapier + Make + Notion API calls + monitoring—compounds to $2,400/year. My time to build and maintain this: ~40 hours upfront, ~2 hours/month. At my rate, break-even was month three.

But if you're building something where a missed invoice means a vendor stops shipping, or a failed deploy means revenue loss, pay for the managed tool. The $0 stack is for internal workflows where you can tolerate 30 minutes of manual recovery once a quarter.

## What I'd Build Next

A lightweight wrapper around `act` that:
- Spins up a local container matching the `runs-on` image
- Injects secrets from a `.env.local` (gitignored)
- Mocks `actions/*` steps with local equivalents
- Replays artifact upload/download to `/tmp/artifacts`

Would save me the push-wait-debug cycle. Estimated 20 hours. Haven't prioritized it because the current pain is manageable.

---

**Bottom line:** Zero-cost automation works. It's production-grade for internal tooling. It demands more engineering discipline than swiping a credit card. If you have the discipline, the savings are real and the skills transfer. If
