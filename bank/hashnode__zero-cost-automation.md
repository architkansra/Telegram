# Zero-cost automation

# Zero-Cost Automation: Running Production Workloads Without a Server Bill

I've been running a handful of production automations for three years without paying a cent for compute. Not "free tier" that expires. Not "credits" that run out. Actually zero dollars, indefinitely.

Here's the stack and the specific patterns that make it work.

## The Core Insight

Most automation doesn't need a server. It needs a trigger, a runtime, and somewhere to store state. GitHub Actions gives you all three: 2,000 free minutes/month on private repos, 10,000 on public. Cron scheduling built in. Artifact storage for logs and small data. Secrets management for API keys.

The catch: 6-hour max runtime per job, no persistent filesystem between runs, and you're sharing runners with everyone else.

## What I Actually Run

**Daily database backups** — A PostgreSQL dump compressed to ~40MB, uploaded to a private Gist via the GitHub API. Runs at 3 AM UTC. Cost: zero. The Gist API has no storage limit for authenticated users.

**RSS-to-newsletter pipeline** — Fetches 12 feeds every 4 hours, deduplicates against a JSON file stored as a repo artifact, renders a template, sends via SendGrid's free tier (100 emails/day). The deduplication file persists via `actions/upload-artifact` / `download-artifact` between runs.

**SSL certificate monitoring** — Checks 47 domains daily via `openssl s_client`, parses expiry dates, creates GitHub Issues for anything under 30 days. Uses a scheduled workflow with a matrix strategy to parallelize across 5 runners.

**Dependency update PRs** — `dependabot.yml` handles npm, GitHub Actions, and Docker base images. Merges automatically when CI passes. Zero maintenance after initial config.

## The Patterns That Matter

### Persist State in the Repo, Not the Runner

```yaml
- name: Download previous state
  uses: actions/download-artifact@v4
  with:
    name: state
    path: ./state
  continue-on-error: true

- name: Run automation
  run: |
    python main.py --state-file ./state/seen.json

- name: Upload updated state
  uses: actions/upload-artifact@v4
  with:
    name: state
    path: ./state/seen.json
    retention-days: 30
```

The `continue-on-error: true` handles the first run when no artifact exists. Retention keeps storage bounded.

### Use Gists as a Free Key-Value Store

```bash
# Write
gh gist edit "$GIST_ID" --filename "data.json" < output.json

# Read
gh gist view "$GIST_ID" --raw --filename "data.json"
```

Requires a `GITHUB_TOKEN` with `gist` scope. No database, no Redis, no S3. Works for anything under ~10MB.

### Chain Workflows for Long-Running Work

The 6-hour limit is real. For a 14-hour video transcribe job, I split it:

1. Workflow A: Downloads source, splits into 15-minute chunks, uploads each as artifact, triggers Workflow B via `repository_dispatch` with chunk metadata
2. Workflow B (matrix): Processes one chunk, uploads result
3. Workflow C: Triggered when all B jobs complete, stitches results, uploads final artifact

The orchestration adds complexity but stays within free limits.

### Secrets Rotation Without Manual Work

Store API keys in GitHub Secrets. Rotate them via a quarterly scheduled workflow that:
1. Generates new key via provider API
2. Updates the secret via `gh secret set`
3. Revokes old key
4. Posts summary to a private issue

One-time setup. Runs forever.

## The Honest Limitation

**Cold starts and queue times are unpredictable.** A scheduled 3 AM job might start at 3:00, or 3:12, or 3:45 if GitHub's runner pool is saturated. I've seen 20-minute delays during high-traffic events (major framework releases, security incidents).

For anything latency-sensitive — webhook responders, real-time alerts, user-facing callbacks — this architecture fails. I keep a $5/month VPS for exactly those two workloads. The other 47 automations stay free.

## What's Not Worth It

- **Long-running daemons** (Discord bots, Telegram listeners) — use a VPS or Fly.io's free allowance
- **Heavy compute** (video encoding, ML inference) — minutes burn too fast
- **Persistent connections** (WebSockets, database connection pools) — runners are ephemeral
- **Team workflows requiring approval gates** — GitHub Environments work but eat minutes fast

## Start Small

Pick one cron job you currently run on a paid server. Move it to a scheduled workflow. Use the artifact pattern for state. Watch the Actions tab for two weeks. If it's reliable, move the next one.

The 2,000 minutes/month covers a surprising amount. My 47 automations average 1,200 minutes total. Headroom matters.
