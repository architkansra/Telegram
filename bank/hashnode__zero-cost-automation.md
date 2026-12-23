# Zero-cost automation

# Zero-Cost Automation: What Actually Works Without Spending a Dime

I've automated dozens of workflows over the years. The ones that still run today—without me touching them—share one trait: they cost exactly $0/month.

Not "free tier with limits that bite you later." Actually free. Here's what works.

## The Stack That Costs Nothing

**GitHub Actions** — 2,000 free minutes/month on private repos. That's ~33 hours. I run daily database backups, weekly dependency updates, and a Slack notification bot all within this limit. The trick: use `ubuntu-latest` runners (fastest) and cache aggressively. My backup workflow went from 12 minutes to 3 minutes by caching the `~/.cache` directory between runs.

**Cron on a $5 VPS** — Wait, that's not free. But if you already have a server running something else, cron jobs are marginal cost zero. I run log rotation, certificate renewal checks, and a dead-man's switch that alerts me if my main monitoring goes silent. One `crontab -e` entry saves me from the "oh no, the cert expired" panic.

**Cloudflare Workers** — 100,000 requests/day free. I built a URL shortener, a webhook relay for Stripe events, and a dynamic OG image generator. All serverless, all free. The KV store (1 GB free) handles the URL mappings. Cold starts are ~50ms—fast enough for anything non-user-facing.

**GitHub Pages + Actions** — Static sites, free hosting, free CI. This blog runs on it. So does my documentation site, my portfolio, and a status page that pulls from UptimeRobot's API every 5 minutes. The status page workflow: 45 seconds, runs every 300 seconds, well under the minute limit.

## Concrete Workflows I Use Daily

### 1. Database Backup to S3-Compatible Storage

```yaml
# .github/workflows/backup.yml
on:
  schedule:
    - cron: '0 3 * * *'  # 3 AM UTC
jobs:
  backup:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Dump & upload
        run: |
          pg_dump $DATABASE_URL | gzip > backup-$(date +%F).sql.gz
          rclone copy backup-*.sql.gz remote:bucket/backups/
        env:
          DATABASE_URL: ${{ secrets.DATABASE_URL }}
          RCLONE_CONFIG: ${{ secrets.RCLONE_CONFIG }}
```

Cost: $0. Runs in ~3 minutes. Retains 30 days via lifecycle policy on the bucket (Backblaze B2: 10 GB free, then $0.005/GB/month—I've never paid).

### 2. Dependency Updates With Auto-Merge

```yaml
# .github/workflows/dependabot.yml
on:
  schedule:
    - cron: '0 4 * * 1'  # Monday 4 AM
jobs:
  update:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
      - run: npm ci && npm audit fix --force
      - uses: peter-evans/create-pull-request@v6
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          branch: dependabot/auto-update
          commit-message: 'chore: weekly dependency updates'
          title: 'Weekly dependency updates'
          labels: 'dependencies,automated'
```

Dependabot itself is free on GitHub. This workflow catches what Dependabot misses (transitive updates, lockfile drift). Auto-merges if CI passes. Saves me ~2 hours/month of manual `npm outdated` grinding.

### 3. Dead Man's Switch for Monitoring

```bash
#!/bin/bash
# /usr/local/bin/health-ping.sh
curl -fsS -m 10 --retry 3 \
  -H "Authorization: Bearer $HEALTHCHECKS_TOKEN" \
  https://hc-ping.com/$CHECK_UUID/$(hostname)
```

Cron: `*/5 * * * * /usr/local/bin/health-ping.sh`

Healthchecks.io free tier: 20 checks, unlimited pings. If my server stops pinging for 10 minutes, I get an email and a Pushover notification. Has caught two disk-full incidents and one OOM kill before users noticed.

### 4. Certificate Expiry Alert

```python
# check_certs.py
import ssl, socket, datetime, os
import requests

DOMAINS = os.getenv("DOMAINS", "").split(",")
WEBHOOK = os.getenv("SLACK_WEBHOOK")

for domain in DOMAINS:
    cert = ssl.get_server_certificate((domain, 443))
    x509 = ssl._ssl._test_decode_cert(cert)
    expiry = datetime.datetime.strptime(x509['notAfter'], '%b %d %H:%M:%S %Y %Z')
    days = (expiry - datetime.datetime.utcnow()).days
    if days < 30:
        requests.post(WEBHOOK, json={"text": f"⚠️ {domain} cert expires in {days} days"})
```

Runs daily via GitHub Actions. Slack webhook is free. Caught a Let's Encrypt renewal failure once—cron job had silently stopped running.

## The Honest Limitation

**You become the on-call engineer for your own free infrastructure.**

When GitHub Actions has an outage (happens ~3-4 times/year), your backups don't run. When Cloudflare deploys a bad edge update, your Workers return 500s for 20 minutes. When the free tier limit changes (GitHub reduced private repo minutes from 3,000 to 2,000 in 2023), you refactor or pay.

I've spent ~40 hours over three years debugging "free" automation failures. That's $0 in cash, ~$2,000 in billable time if I valued it at market rate.

The trade-off is explicit: you pay with attention instead of money. If you're building something where downtime costs revenue, pay for managed services. If you're building side projects, learning, or internal tools where a few hours of downtime is annoying but not catastrophic—zero-cost automation is a superpower.

## Start Small

Pick one repetitive task. Automate it with the simplest free tool that fits. Run it for a month. If it survives without intervention, add another.

My first automation was a shell script that `rsync`ed a folder to a USB drive every night. It ran for two years before I replaced it. The principles haven't changed: **reliable, observable, boring
