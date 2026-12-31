# Zero-cost automation

# Zero-Cost Automation: Building Workflows Without Spending a Dime

I've automated three production systems without paying for a single SaaS subscription. The trick isn't finding free tiers—it's stitching together tools that already live on your machine or in your repository.

## The Stack That Costs Nothing

**GitHub Actions** — 2,000 free minutes monthly on private repos. That's roughly 66 hours of compute. I run nightly database backups, dependency updates, and a full test suite on every push. The YAML lives in `.github/workflows/`, version-controlled like everything else.

**cron + systemd timers** — On a $5 VPS (or an old laptop in a closet), systemd timers replace cron with better logging and dependency handling. My log rotation, certificate renewal, and disk cleanup run without a single external dependency.

**SQLite + shell scripts** — For state that doesn't need Postgres, SQLite files in a git-tracked directory give me audit history and rollback. A 40-line bash script handles the locking, transactions, and cleanup.

**n8n self-hosted** — The community edition runs on Docker. I use it for the messy stuff: webhook receivers, API transformations, conditional logic that's painful in YAML. One container, persistent volume, zero license fees.

## A Real Pipeline: Dependency Updates

Every Monday at 03:00 UTC, this runs:

```yaml
# .github/workflows/deps.yml
on:
  schedule:
    - cron: '0 3 * * 1'
jobs:
  update:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx npm-check-updates -u
      - run: npm install
      - run: npm test
      - uses: peter-evans/create-pull-request@v6
        with:
          branch: deps/update-${{ github.run_id }}
          title: 'chore: weekly dependency updates'
          body: 'Automated PR from scheduled workflow'
```

The PR opens, CI runs, I review diffs over coffee, merge. If tests fail, the PR sits there—no pager duty, no Slack alerts. I check it when I check it.

## The Limitation Nobody Mentions

**Debugging self-hosted runners is painful.** When a GitHub Actions job hangs on a self-hosted runner, you SSH in, check `journalctl -u actions.runner.*`, realize the runner process died three hours ago because the VM ran out of memory during `npm install`. The hosted runners just... work. You trade operational burden for dollars. At my scale, the trade is worth it. At yours, maybe not.

## What I'd Do Differently

I'd start with a single workflow: one thing that annoys me weekly. Not "automate everything." One thing. Get it running, monitored, boring. Then the next. The stack grows organically. The cost stays zero.
