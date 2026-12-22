# Zero-cost automation

# Zero-Cost Automation: How I Run My Workflows for Free

I automate a surprising amount of my work without paying for any automation tool. The trick isn't finding secret free apps—it's combining the free tiers of tools that already exist, staying inside their limits, and accepting the constraints they impose.

Here's the stack I actually use, the workflows I run on it, and the one trade-off that bites me regularly.

## The Stack

- **Make.com** (free tier: 1,000 operations/month). This is my primary orchestrator. I use it for multi-step workflows that need branching or data transformation.
- **IFTTT** (free tier: 2 applets). I reserve this for dead-simple one-trigger-one-action jobs.
- **GitHub Actions** (free for public repos; 2,000 minutes/month for private). I use this for anything code-adjacent: scheduled scrapes, report generation, deployments.
- **Google Apps Script** (free with any Google account). Underrated. I use it for Gmail, Sheets, and Drive automations that would otherwise need a paid Zapier plan.
- **n8n self-hosted** (free, open source). I run this on a $5/month VPS—but since the VPS also hosts other things, I count the automation portion as effectively free. If you want truly zero cost, skip this one.

That's the full list. No Zapier, no paid Make plan, no dedicated automation server.

## Workflow 1: Content Pipeline (Make.com + Google Sheets)

I publish on a schedule. The pipeline:

1. A Google Sheet holds titles, status, and publish dates.
2. Every morning, a Make.com scenario checks rows where status = "ready" and date = today's date.
3. For each match, it creates a draft in my CMS via API, updates the Sheet row to "drafted," and sends me a Slack message with the draft link.

Cost: roughly 3 operations per post. At 5 posts/week, that's ~60 operations/month. Well inside the 1,000 limit.

Setup took about 45 minutes. The hardest part was mapping the API field names correctly—Make's visual mapper is good, but it won't guess whether your CMS calls the field `slug` or `url_slug`.

## Workflow 2: Inbox Triage (Apps Script)

I get a lot of email. I wrote a 40-line Apps Script that runs every 15 minutes and:

- Labels emails from specific domains (clients, tools, newsletters)
- Forwards emails with "invoice" in the subject to a dedicated folder in Drive
- Archives anything older than 7 days in my "notifications" label

The script uses `GmailApp.search()` with a query string and processes in batches of 50 to avoid timeout limits. Apps Script's 6-minute execution cap means I can't process more than ~200 emails per run, but that's never been a real problem.

Total time to write: about 2 hours, most of it fighting the Apps Script debugger.

## Workflow 3: Weekly Report (GitHub Actions)

Every Sunday, a cron job in a private repo runs a Python script that:

1. Pulls analytics from 3 sources via their free APIs
2. Aggregates the numbers
3. Generates a markdown report
4. Commits it to a private repo and emails me the summary

Runtime: ~3 minutes. At one run/week, that's ~12 minutes/month against the 2,000-minute private-repo allowance.

The YAML looks like this:

```yaml
on:
  schedule:
    - cron: '0 8 * * 0'
jobs:
  report:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: python generate_report.py
      - name: Commit
        run: |
          git config user.name "report-bot"
          git config user.email "bot@example.com"
          git add report.md
          git commit -m "weekly report" || echo "no changes"
          git push
```

## Workflow 4: Social Cross-Posting (IFTTT)

Two applets. That's it:

1. New RSS item → tweet with title + link
2. New RSS item → LinkedIn post with title + link

IFTTT's free tier allows exactly 2 applets, so this uses my entire allowance. I chose these two because cross-posting is high-value, low-complexity, and I can't easily replicate it in Make without burning operations.

## The Honest Trade-off

Here's the part I don't love: **free tiers are brittle, and you will hit limits at the worst time.**

Make.com's 1,000 operations/month sounds generous until a workflow loops unexpectedly—say, an API returns 500 items instead of 5 because of a pagination bug. I've burned through a month's allowance in 40 minutes. When that happens, the scenario stops, and I don't notice until something downstream breaks.

The fix isn't paying for a higher tier. It's defensive design:

- Add `limit` parameters to every API call. Always.
- Use Make's built-in "break" module to cap iterations.
- Set up a simple alert: if operations used exceeds 80% of monthly allowance, email me.

Even with these guards, I budget about 2 hours/month debugging automation failures. That's the real cost of zero-cost automation—not money, but attention.

## What I'd Do Differently Starting Over

If I were starting from scratch, I'd pick **one** orchestrator and go deep. Running four tools means four dashboards, four debugging surfaces, and four sets of rate limits to track. Make.com alone could handle workflows 1, 2, and 4 if I consolidated. I keep the others because migrating is tedious and they work, but a new builder should resist tool sprawl.

The second thing: I'd write the failure modes down before building. Every automation I've built has at least one "what happens when X fails" scenario I didn't consider. A 10-minute pre-mortem saves hours of reactive debugging.

## The Bottom Line

Zero-cost automation is
