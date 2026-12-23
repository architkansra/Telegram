# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Run for Free (and Where It Breaks)

I run a surprising amount of my daily plumbing on zero dollars a month. Not as a flex — I'm not allergic to paying for tools — but because the free tiers are genuinely generous if you design around their limits instead of bumping into them. This is the stack, three real flows, and the honest trade-off I pay instead of money.

## The Principle: Design for the Free Tier

The mistake I made early was treating free tiers like paid ones and then being surprised when I hit a wall. Now I treat each limit as a spec. Before I build a flow, I write down: how many runs per day, how many API calls per run, how long each run takes. If the math fits the free tier with 30% headroom, I build it. If it doesn't, I either shrink the scope or pay. No exceptions, no "I'll just watch it."

## The Tools I Actually Use

These are the ones that have stayed free long enough to be worth building on. (Limits change; verify before you depend on them.)

- **Make (free tier):** 1,000 operations per month. Good for low-volume glue: RSS → filter → append to sheet → email.
- **Zapier (free tier):** 100 tasks per month, single-step Zaps. Fine for "when X happens, do Y once."
- **GitHub Actions (free for public repos; 2,000 minutes/month on free accounts):** Lint, test, deploy, scheduled jobs.
- **Google Apps Script:** Free with a Google account. ~6 minutes max execution per run, ~20,000 URL fetch calls per day. Great for sheets/email/calendar glue.
- **n8n (self-hosted):** Unlimited executions, but you provide the server. I run it on a machine I already pay for (or already own).
- **cron + a script on an existing machine:** The original zero-cost automation. Ugly, reliable.

## Three Flows I Run Today-ish (Timelessly: Three Flows I Run)

### 1. RSS digest to my inbox (Make)

I follow about a dozen feeds. Make checks them twice a day, filters out anything I've already seen (tracked in a Google Sheet), and emails me the rest as a single digest.

- Trigger: RSS module, 12 feeds
- Filter: skip if URL in sheet
- Action: append new rows, then send one email

Cost: ~24 runs/day × ~6 items = under 200 operations/month. Well inside the 1,000 limit. The trick is batching the email into one action instead of one per item.

### 2. Lint, test, deploy (GitHub Actions)

On push to main: install deps, run tests, build, deploy to my host over SSH. Scheduled nightly job runs a link checker.

```yaml
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: 20 }
      - run: npm ci && npm test
```

Cost: ~400 minutes/month. Under the free allowance because I cache `node_modules` and skip redundant runs with path filters.

### 3. Webhook router (n8n, self-hosted)

Form submissions, Stripe events, and GitHub webhooks all land on one n8n instance. It normalizes payloads, dedupes by idempotency key, and forwards to the right place. Self-hosting means no per-exec
