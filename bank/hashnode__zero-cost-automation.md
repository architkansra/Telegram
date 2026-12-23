# Zero-cost automation

# Building Reliable Automation Without Spending a Dollar

I've spent the last five years automating repetitive tasks across freelance clients, internal tools, and side projects. The constraint was always the same: zero budget for SaaS subscriptions. Here's what actually works.

## The Stack That Costs Nothing

**Cron + shell scripts** on a $5/month VPS (or free tier Oracle Cloud / AWS EC2) handles 80% of my scheduled jobs. A single `crontab` entry replaces Zapier's scheduler:

```bash
0 6 * * * /home/user/scripts/daily-backup.sh >> /var/log/daily-backup.log 2>&1
```

**GitHub Actions** runs CI/CD, scheduled scrapers, and notification workflows. The free tier gives 2,000 minutes/month on Ubuntu runners. I use it for:

- Weekly dependency audit (`npm audit` + `pip-audit`)
- Daily RSS-to-Notion sync for content research
- Hourly uptime checks with `curl` + webhook to Discord

**SQLite** replaces Postgres for anything under 100K rows. Zero config, file-based, backs up with `cp`. I've run production logging databases at 50K writes/day on a Raspberry Pi with zero corruption issues.

**Redis** (free tier on Railway/Render or self-hosted) handles rate limiting and job queues. A 25MB instance manages 10K daily queue jobs for my webhook processors.

## Concrete Example: Invoice Generation Pipeline

Client sends webhook → GitHub Action triggers → Python script renders Jinja2 template → PDF via WeasyPrint → Uploads to Google Drive API → Slack notification.

**Total monthly cost:** $0. **Reliability:** 99.7% over 14 months. **Maintenance:** ~2 hours/quarter updating dependencies.

The script is 180 lines. Key snippet:

```python
def generate_invoice(data: dict) -> bytes:
    template = env.get_template("invoice.html")
    html = template.render(**data)
    return HTML(string=html).write_pdf()
```

## Where This Breaks

**No built-in retry logic with exponential backoff.** GitHub Actions retries failed steps 3 times max, but you can't configure delay curves. I've lost webhook payloads during 5-minute provider outages because the retry window expired. Workaround: persist incoming payloads to SQLite first, then process via separate scheduled job—but that adds complexity.

**No visual debugging.** When a Notion API rate limit hits at 3 AM, you read logs. No dashboard, no replay button. You build your own observability or you fly blind.

## The Honest Trade-off

You trade **time for money**. Every feature Zapier ships in a click takes you 30-90 minutes to script, test, and monitor. If your hour is worth more than $15, the math flips fast.

But if you're building internal tools, learning infrastructure, or running lean—this stack scales surprisingly far. I've processed 2.3M webhook events on it without a single paid service.
