# Zero-cost automation

# Zero-Cost Automation: Building Production Workflows Without Paying for Tools

I've run a consulting business for six years. For the first three, I paid for Zapier, Make, and n8n cloud. Then I did the math: $29/month for Zapier Starter, $19/month for Make Core, $20/month for n8n Cloud. That's $816/year for plumbing.

Now I run the same workloads—plus more—on infrastructure that costs me $0 in licensing. Here's how.

## The Stack That Costs Nothing

**n8n self-hosted on a $5 DigitalOcean droplet.** That's the only line item. The droplet runs Docker Compose with n8n, PostgreSQL, and Redis. Total monthly: $5. If you already have a VPS for something else, it's genuinely zero marginal cost.

**GitHub Actions for CI/CD and scheduled jobs.** 2,000 free minutes/month on private repos. I've never hit the limit.

**Cloudflare Workers for edge logic.** 100,000 requests/day free. Handles webhooks, auth validation, and light transformations before hitting n8n.

**PostgreSQL on the same droplet.** No managed DB fees. Backups via `pg_dump` cron to Backblaze B2 ($0.005/GB/month—my 2GB database costs a penny).

## A Real Workflow: Lead Capture to CRM

Here's a production flow I migrated from Zapier:

1. **Webhook endpoint** (Cloudflare Worker) receives form submission
2. **Validation & enrichment** (Worker) — checks honeypot, adds IP geolocation via free ipapi.co, normalizes phone numbers with libphonenumber-js
3. **Queue to n8n** via HTTP request with HMAC signature
4. **n8n workflow**:
   - Dedupe against PostgreSQL (last 30 days, email + phone)
   - Score lead: company size (Clearbit free tier: 100 requests/month), role seniority (keyword match), source quality
   - If score ≥ 65: create in HubSpot (free CRM tier), assign to round-robin owner, Slack notification
   - If score 40–64: add to "nurture" list in HubSpot, weekly email via n8n's built-in SMTP node
   - If score < 40: log only, no CRM pollution
5. **Response** back to Worker → 200 OK to form

**Result:** 2,400 leads/month processed. Zero failures attributable to the stack. HubSpot free tier handles 1M contacts.

## The Migration Path

Don't rewrite everything at once. I moved one workflow per week:

**Week 1:** Inventory every Zap/Make scenario. Document: trigger, steps, apps, data volume, error rate.

**Week 2:** Pick the simplest high-volume flow. Rebuild in n8n locally (Docker Desktop). Test with production data copy.

**Week 3:** Deploy to droplet. Run parallel for 7 days. Compare outputs row-by-row.

**Week 4:** Cut over. Deactivate old Zap. Monitor.

**Repeat.** Took me 11 weeks for 18 workflows.

## Specific Tools That Replace Paid Features

| Paid Feature | Zero-Cost Replacement |
|--------------|----------------------|
| Zapier Paths (conditional logic) | n8n IF/Switch nodes |
| Make Data Stores | PostgreSQL + n8n DB nodes |
| Zapier Formatter | n8n Function node (JavaScript) or built-in nodes |
| Make Error Handling | n8n Error Trigger + dedicated error workflow |
| Zapier Schedules | n8n Cron node or GitHub Actions cron |
| n8n Cloud Templates | Self-hosted n8n + community nodes (npm install) |

## The Honest Trade-off

**You own the uptime.**

When Zapier goes down, you tweet. When your droplet OOM-kills n8n because a workflow looped 50,000 times, you SSH in at 2 AM. I've had three incidents in two years:

1. **Memory leak in custom Function node** — fixed with `--max-old-space-size=512` flag and better loop bounds
2. **PostgreSQL connection pool exhaustion** — added PgBouncer, tuned `max_connections`
3. **Disk full from debug logs** — log rotation via `logrotate` config (now automatic)

Each took 20–45 minutes to resolve. But they *were* my responsibility. No SLA, no support ticket, no one to escalate to.

If your business loses $10K/hour during downtime, this math changes. For me, the $816/year savings plus full data ownership plus zero vendor lock-in makes the pager duty worth it.

## What You Need to Start

- A VPS ($5–10/month) or spare always-on machine
- Docker + Docker Compose literacy
- Comfort with SQL and JavaScript
- A domain for webhooks (Cloudflare free tier)
- 2–3 weekends to build the foundation

The `docker-compose.yml` I use is 47 lines. The n8n config is environment variables. The hardest part is deciding to stop paying for convenience.
