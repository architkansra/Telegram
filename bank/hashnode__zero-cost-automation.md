# Zero-cost automation

# Zero-Cost Automation: A Pipeline I Run for $0/Month

I run an automated digest pipeline that collects items from five sources, deduplicates them, scores them by a simple heuristic, and emails me a ranked list every morning. It costs exactly zero dollars per month. The whole thing is about 180 lines of Python and a single GitHub Actions workflow file. Here's how it's built, and where the free tiers actually bite.

## What it does

Every day, the pipeline pulls from five RSS feeds and two public APIs, normalizes each item to a common shape (title, url, source, published_at, score), deduplicates by normalized URL, ranks by recency plus a keyword-weight score, and emails me the top twenty. Total runtime: about 90 seconds. Total data: a few hundred kilobytes.

The reason I built it on free tiers is simple — I wanted to prove it could be done before paying for anything. It's been running long enough that I've stopped thinking about upgrading.

## The stack

- **GitHub Actions** for scheduling and execution. Free tier gives 2,000 minutes per month on Linux runners. My job uses roughly 45 minutes per month. I have headroom I will never touch.
- **Python 3.11** with only stdlib plus `requests` and `feedparser`. Keeping dependencies minimal means fewer supply-chain surprises and faster cold starts.
- **Google Sheets** as the dedup store and archive. The Sheets API is free within quota (read/write counts, not rows). I append one row per surviving item and keep a 30-day rolling window by deleting old rows in a batch.
- **Gmail SMTP** for delivery. I use an app password on a dedicated account. Free, and it sidesteps the deliverability headaches of third-party email APIs.
- **A small JSON file in the repo** for configuration: feed URLs, keyword weights, score thresholds. Editing config is a commit, which means every change is versioned and reviewable.

## The workflow file

```yaml
name: daily-digest
on:
  schedule:
    - cron: "0 6 * * *"
  workflow_dispatch:

jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: pip install -r requirements.txt
      - run: python digest.py
        env:
          SHEETS_CREDS: ${{ secrets.SHEETS_CREDS }}
          GMAIL_APP_PASSWORD: ${{ secrets.GMAIL_APP_PASSWORD }}
```

Two things worth noting. First, I keep `workflow_dispatch` enabled so I can trigger a run manually when I want to test a change without waiting for the next cron tick. Second, secrets live in GitHub's encrypted secrets store — never in the repo, never in logs. I print nothing that contains a credential, and I scrub tracebacks before they reach stdout.

## The Python side

The structure is boring on purpose:

1. **fetch.py** — loops over feeds and APIs, returns a list of raw dicts. Each fetcher has a 10-second timeout and a try/except that logs and continues. One dead source never kills the run.
2. **normalize.py** — maps each source's quirks into the common shape. This is where most of the code lives, because every feed is slightly different.
3. **dedup.py** — reads existing URLs from Sheets, filters new items, writes survivors back. Batched in chunks of 50 to stay inside quota.
4. **score.py** — recency decay plus keyword weights. Nothing clever. A logistic-ish decay over hours since publish, plus a small bump for title keywords I care about.
5. **deliver.py** — renders a plain-text email and sends via SMTP.

Total: 180 lines, five files, no classes. Functions only. Easier to read at 6am when something breaks.

## The numbers that matter

- **Runtime:** ~90 seconds per run, ~45 minutes per month.
- **Items processed per run:** 200–400 raw, 30–60 after dedup.
- **Email size:** under 8KB.
- **Sheets rows stored:** rolling 30 days, roughly 1,500 rows.
- **Cost:** $0. No credit card on file anywhere in the chain.

## Where the free tiers actually bite

This is the part most "zero-cost" articles skip.

**GitHub Actions minutes are not infinite.** 2,000 sounds like a lot until you add a second job or start debugging with `workflow_dispatch` runs. I burned through 600 minutes in one weekend chasing a Sheets API bug. Now I test locally with `act` and only push when I'm confident.

**Sheets API quotas are per-minute, not per-day.** You get 60 read and 60 write requests per user per minute by default. Batch everything. A naive loop that writes one row at a time will throttle and fail mid-run. I learned this the hard way on a
