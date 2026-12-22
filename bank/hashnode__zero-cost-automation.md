# Zero-cost automation

# Zero-Cost Automation: The Workflows I Run for $0/Month

I run about a dozen automations across my work and side projects, and the total monthly bill is zero. Not "almost free" or "cheap enough to ignore" — actually zero. The trick is not cleverness. It is staying inside free tiers deliberately and accepting the limits they impose.

Here is what "zero-cost" actually means, and the three workflows that do most of the work.

## What "Zero-Cost" Actually Means

Every free tier has a meter. Make gives 1,000 operations per month on its free plan. Zapier gives 100 tasks. GitHub Actions gives 2,000 minutes for private repositories and unlimited minutes for public ones. Google Apps Script caps a single execution at six minutes and enforces daily quotas on email sends and external calls. cron itself is free, but the machine running it is not, unless it is a machine you already own.

The discipline is simple: design each automation so it fits comfortably inside one tier, with headroom. If a workflow needs 950 Make operations, I redesign it to use 400. If it needs more, I split it across two tools or drop it.

## Workflow 1: Inbox Triage Into a Spreadsheet

I get roughly 30 to 60 emails a day that are not spam but are not urgent. Newsletters, receipts, shipping notices, automated reports. I wanted them categorized and searchable without reading them one by one.

The setup:

1. A filter in Gmail labels those senders as "Auto-Log".
2. A Make scenario watches that label every 15 minutes.
3. Each new email triggers a router with three branches: receipts go to a "Finance" sheet, newsletters go to a "Reading" sheet, everything else goes to "Misc".
4. Each row records sender, subject, date, and a link to the original message.

Cost: about 180 operations a month. Well inside the free tier. The 15-minute polling interval is the compromise — real-time would need a paid plan or a webhook, and I do not need real-time for receipts.

The honest limitation: if I exceed 1,000 operations in a month, Make pauses the scenario until the next cycle. I have hit this once, when a newsletter sent me 40 emails in one day. Now the router has a "max 5 per run" cap.

## Workflow 2: A Daily Digest Email via Apps Script

I wanted one email every morning summarizing three things: open tasks from a Google Sheet, unread messages in a specific Slack channel (pulled through a bot token), and the weather for my city (from a free weather API).

Google Apps Script handles all of it. The script runs on a time-driven trigger at 6:30 AM local time, fetches the three sources, builds an HTML email, and sends it to me through `MailApp.sendEmail`.

Key details that matter:

- The trigger is set to "Daily, 6am-7am" rather than an exact minute, because Apps Script's time triggers are not precise. I write the subject line as "Morning digest" and do not depend on exact timing.
- The weather API call is cached for one hour using `CacheService` so a transient failure does not blank the whole email.
- If Slack returns a 429 rate-limit response, the script skips that section and notes "Slack unavailable" in the email instead of failing silently.

Cost: zero. Apps Script is included with any Google account. The weather API I use has a free tier of 1,000 calls per day; I use one.

The honest trade-off: Apps Script is slow. Cold starts can take 4 to 8 seconds, and the six-minute execution limit is real. If the digest ever needs to fetch and process more than a few dozen items, it will time out. For now, three sources at small scale is fine.

## Workflow 3: Repository Health Checks with GitHub Actions

I maintain several small open-source utilities. I wanted automated checks that run on a schedule, not just on push: dependency audit, link check on the docs site, and a smoke test of the install script.

A single workflow file in `.github/workflows/health.yml` handles it:

```yaml
name: repo-health
on:
  schedule:
    - cron: '0 9 * * 1'
  workflow_dispatch:
jobs:
  audit:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm audit --audit-level=high
  links:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: lycheeverse/lychee-action@v1
        with:
          args: --no-progress './docs/**/*.md'
  smoke:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: ./scripts/install.sh
```

It runs every Monday at 9 AM UTC. Because these repositories are public, the minutes are unlimited. Results post to the Actions tab; I get an email only on failure.

Cost: zero for public repos. For a private repo, the same schedule would consume roughly 30 to 60 minutes a month — still inside the 2,000-minute free allowance, but I would not want five private repos all running weekly audits.

## The Honest Limitation

Zero-cost automation is not free automation. It is automation with a budget of zero and a tax on your attention. Free tiers change. Endpoints move. Quotas tighten. I have had two workflows break in a year because a provider removed a free feature without warning. Each fix took an evening.

The other cost is cognitive: every workflow has its own dashboard, log format
