# Zero-cost automation

# How I Automated 80% of My Recurring Work for Exactly $0

I run a small content-and-ops consultancy, and for the first two years I was the bottleneck in my own business. Every Monday I'd spend four hours doing the same five tasks: scraping competitor prices, formatting a report, emailing it to two clients, updating a tracking sheet, and posting a summary to a Slack channel. None of it required judgment. All of it required me.

This is the playbook I used to automate roughly 80% of that recurring work without paying for a single tool. Not "free tier for 14 days" free. Actually free. Everything here runs on tools that have no cost at any scale I hit.

## The stack

Here's what I actually use, with the constraint that every piece costs zero dollars:

- **GitHub Actions** — 2,000 minutes/month free on private repos, unlimited on public. I keep my automation repo public (no secrets in it, just scripts).
- **Python 3.11** — the whole thing is ~400 lines of Python.
- **Google Sheets** — free, used as both input config and output database.
- **Slack incoming webhooks** — free, posting to a channel.
- **Gmail SMTP** — free, sending the weekly report.
- **BeautifulSoup + requests** — scraping competitor pages.
- **Pandas** — formatting and diffing.

That's it. No Zapier, no Make, no n8n hosting bill, no IFTTT.

## Step 1: Map the manual workflow as a DAG

Before writing any code I sat down with a notebook and listed every recurring task, then drew arrows between them. The point was to find the *order* and the *data contracts*: what does each step need from the previous one?

My Monday flow looked like this:

1. Read a list of 12 competitor URLs from a Google Sheet tab called `targets`.
2. Fetch each page, extract price + stock status.
3. Diff against last week's snapshot (stored in another tab, `snapshot`).
4. Write a Markdown report.
5. Email it to client A and client B.
6. Append a row to `log` with timestamp + summary counts.
7. Post a one-line summary to `#client-updates`.

Steps 1, 3, and 6 all touch Google Sheets. Step 4 is pure string formatting. Step 5 is SMTP. Step 7 is an HTTP POST. None of this needs a server running 24/7 — it just needs to run once a week at a predictable time.

## Step 2: Trigger with cron inside GitHub Actions

The whole thing runs on a schedule. My workflow file:

```yaml
name: weekly-report
on:
  schedule:
    - cron: '0 8 * * 1'   # 08:00 UTC every Monday
  workflow_dispatch:       # manual trigger for testing

jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: python run.py
        env:
          SHEET_ID: ${{ secrets.SHEET_ID }}
          SLACK_WEBHOOK: ${{ secrets.SLACK_WEBHOOK }}
          SMTP_USER: ${{ secrets.SMTP_USER }}
          SMTP_PASS: ${{ secrets.SMTP_PASS }}
```

`workflow_dispatch` is the single most underrated line in that file. It lets me click "Run workflow" in the GitHub UI to test changes without waiting until Monday. I probably use it 20 times for every scheduled run.

Runtime for the full job: about 90 seconds. So I burn roughly 6 minutes of Actions time per month. Well inside the free tier.

## Step 3: The Google Sheets layer

I use `gspread` with a service account. The service account key JSON goes into GitHub secrets as a single secret named `GCP_SERVICE_ACCOUNT`. Setup cost: about 30 minutes the first time, zero after.

The Sheets layout is deliberately boring:

- `targets` — columns: `name`, `url`, `selector` (CSS selector for price)
- `snapshot` — columns: `name`, `price`, `in_stock`, `captured_at`
- `log` — columns: `run_at`, `targets`, `changed`, `errors`

Keeping config *in the sheet* means my clients can add a competitor URL without touching code or redeploying. That matters more than it sounds. The first time a client asked "can you also track this other site?" and I just said "add the row, done," I knew this layout was right.

## Step 4: Scraping with a defensive posture

The scraping is the fragile part, and I treat it as such. Three rules:

1. **One selector per target, stored as config.** When a site redesigns and breaks the selector, only that row fails; the rest of the run continues.
2. **Try/except per target, log the failure, continue.** Never let one bad page kill the whole job.
3. **Diff against *last week's* snapshot, not against "expected" values.** I only report *changes*, which is what the client actually wants to read.

The diff logic is about 15 lines of pandas. I won't paste it all, but the core idea: merge this week's dataframe with last week's on `name`, compute `price_changed = (new_price != old_price)`, filter to `True`, output those rows.

## Step 5: The report and delivery

The report is a Markdown string built with an f-string template. Not Jinja, not a template engine — f-strings. I tried Jinja once and the indirection made debugging harder for a 60-line template. f-strings with a helper function per section won.

Email goes out via `smtplib` to Gmail's SMTP server on port 587 with STARTTLS. Subject line includes the date (the *only* place a date appears in the output, and it's runtime-generated, not hardcoded — that's what makes it evergreen as content). Attachments: none, it's just the Markdown body converted to HTML with `markdown` library.

Slack post is a single `requests.post` to the webhook URL with a JSON payload. Format: `Weekly competitor scan: 12 targets, 3 price changes, 0 errors. Full report emailed.`

## What I deliberately did NOT automate

Two tasks stayed manual, and that's the trade-off I want to be honest about.

**Client onboarding.** New client means new sheet, new service account permissions, new email recipients in the config. I do this by hand. It takes 20 minutes per client
