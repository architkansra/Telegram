# Zero-cost automation

# How I Automated Half My Workflow for $0 — and What Broke Along the Way

I tracked my repetitive work for two weeks and found fourteen tasks eating roughly five hours every week. Things like copying data between tools, renaming files, sending the same status update, and re-running the same three commands. None of it required judgment. All of it could run without me.

I did not buy a subscription. I used free tiers, open-source tools, and a spare laptop that was already sitting idle. The result: about three and a half hours per week back, plus fewer dropped balls. The cost: a surprising amount of debugging time and one permanent maintenance habit.

Here is the exact stack and the automations that survived.

## The inventory that mattered

Before touching tools, I listed every recurring task with three columns: task, frequency, and minutes per occurrence. The fourteen tasks ranged from two-minute chores to forty-minute batch jobs. I sorted by minutes-per-week and automated from the top down. The bottom six tasks stayed manual because each took under two minutes and automating them would cost more time than it saved.

That filter is the single most important step. Automating a ninety-second task is almost always a net loss once maintenance is included.

## The free stack

- **GitHub Actions** — 2,000 minutes per month on the free tier, enough for cron-driven scripts.
- **Python 3** with `requests`, `pandas`, `python-dotenv` — no cost.
- **n8n** self-hosted on a free-tier Oracle Cloud instance (Always Free ARM shape, 4 vCPU, 24 GB RAM) — unlimited workflows, only my time.
- **Google Sheets** as a lightweight database and queue, free.
- **cron** on the spare laptop for anything that must run locally.
- **Slack incoming webhooks** for notifications, free.

Total spend: $0. Total time to first working automation: about six hours, most of it spent on OAuth quirks and rate limits.

## Automation 1: Daily data pull and report

**Problem:** Every morning I opened a dashboard, exported a CSV, filtered it, and pasted a summary into a channel. About twenty-two minutes.

**Solution:** A Python script in a GitHub Actions workflow on a cron schedule.

```yaml
name: daily-report
on:
  schedule:
    - cron: "30 6 * * *"
  workflow_dispatch:
jobs:
  report:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: pip install -r requirements.txt
      - run: python report.py
        env:
          API_KEY: ${{ secrets.API_KEY }}
          SLACK_WEBHOOK: ${{ secrets.SLACK_WEBHOOK }}
```

The script pulls JSON from the API, filters rows with `pandas`, formats a short summary, and posts to Slack via webhook. Two details that mattered:

- I added `workflow_dispatch` so I could run it manually when something looked off. Without that, debugging a scheduled job means waiting for the next cron tick.
- The API returns 200 records per page with a cursor. I wrote a loop that follows the cursor and stops when `next` is null. The first version hardcoded page 1 and silently dropped 60% of the data. Always verify row counts against the source.

## Automation 2: File inbox organizer

**Problem:** Downloads piled up with names like `invoice_2024_...` mixed with screenshots and exports. Finding anything took minutes.

**Solution:** A bash script triggered by cron every fifteen minutes on the spare laptop.

```bash
#!/usr/bin/env bash
set -euo pipefail
INBOX="$HOME/Downloads/inbox"
for f in "$INBOX"/*; do
  [ -f "$f" ] || continue
  name=$(basename "$f")
  if [[ "$name" =~ invoice ]]; then
    mv "$f" "$HOME/Documents/invoices/"
  elif [[ "$name" =~ screenshot ]]; then
    mv "$f" "$HOME/Pictures/screenshots/"
  else
    mv "$f" "$HOME/Downloads/unsorted/"
  fi
done
```

Simple, and it works because the rules are dumb and consistent. The lesson: automate categorization only when the categories are unambiguous. Anything requiring judgment stays manual.

## Automation 3: Webhook router with n8n

**Problem:** Three different tools each sent a webhook when something important happened. I wanted one unified alert with context, not three separate pings.

**Solution:** n8n self-hosted. A workflow receives each webhook, enriches it by calling the relevant API, formats a single message, and sends one Slack notification. n8n's visual editor made the branching logic easy to inspect, and self-hosting removed the execution caps that the hosted free tier imposes (2,500 executions per month at the time I set this up — enough for light use, but tight once you chain workflows).

The honest cost: keeping n8n updated and the instance patched is now a recurring chore. I budget thirty minutes every two weeks for it.

## What broke, and the trade-offs

- **Rate limits.** A free API allowed 100 requests per minute. My first script fired all requests in a tight loop and got 429 errors for a week before I added `time.sleep(0.7)` between calls. Now I batch and throttle.
- **Silent failures.** Scheduled
