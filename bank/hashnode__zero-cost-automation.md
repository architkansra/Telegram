# Zero-cost automation

# Zero-Cost Automation: Building Production Workflows Without Paying for Tools

I've run a consulting business for six years. For the first three, I paid for Zapier, Make, and n8n cloud. Then I did the math: $29/month for Zapier, $9/month for Make, $20/month for n8n cloud. That's $696/year for glue code.

Last year I moved everything to self-hosted alternatives. My automation bill dropped to $0. The trade-off: I now spend about 45 minutes per month on maintenance instead of zero.

## The Stack That Costs Nothing

**n8n self-hosted on a $5 DigitalOcean droplet** — actually $0 if you use the free tier on Railway, Render, or Fly.io. I run it on a Raspberry Pi 4 in my closet. 8GB RAM model, $55 used on eBay. Handles 2,000+ executions monthly without breaking a sweat.

**PostgreSQL** for the n8n database. Comes free with the droplet. SQLite works for lighter loads but corrupts under concurrent writes — learned that the hard way during a Black Friday spike.

**Redis** for the queue. Same droplet. n8n's execution queue backs up without it when you hit 50+ concurrent workflows.

**Caddy** for reverse proxy and automatic HTTPS. One config file, zero certificate headaches.

Total infrastructure: $5/month if you use a VPS. $0 if you have an always-on device at home.

## Workflows I Run in Production

### Lead Capture → CRM → Slack
Webhook receives form submissions → validates email with Hunter.io API (free tier: 25 requests/month) → creates/updates contact in HubSpot free tier → posts formatted message to Slack channel. 12-node workflow. Runs ~200 times monthly. Zero failures in 8 months.

### Invoice Generation → Email → Notion
Stripe webhook on `invoice.payment_succeeded` → pulls line items → renders PDF with Puppeteer (self-hosted on same Pi) → emails via SendGrid free tier (100 emails/day) → archives to Notion database via API. 18 nodes. Saves me 15 minutes per invoice.

### GitHub → Changelog → Social
Scheduled trigger every Monday 9 AM → fetches merged PRs with specific labels → formats markdown → creates Notion page → posts to LinkedIn and Twitter via their APIs. 22 nodes. The Twitter API v2 free tier allows 1,500 posts/month — plenty.

### Server Monitoring → Alerts
Cron every 5 minutes → hits health endpoints → checks response time > 2s or status != 200 → alerts via n8n's built-in email node (uses my domain's SMTP). Caught a memory leak 3 hours before customers noticed.

## The Hidden Costs Nobody Mentions

**Debugging self-hosted n8n takes longer.** Cloud versions have better error messages, automatic retries with exponential backoff, and execution logs that don't rotate away. I've spent 3-hour sessions debugging a workflow that would've taken 20 minutes on cloud.

**Updates break things.** n8n releases weekly. Twice in the past year, a minor version changed the HTTP Request node's header handling. My Stripe webhook workflow silently failed for 6 hours. Now I pin to specific versions and test in a staging instance first.

**No team features.** The free self-hosted version lacks role-based access, workflow sharing, and audit logs. I'm solo so it doesn't matter. If you have a junior dev touching workflows, you'll want the paid license ($20/user/month) or a strict code-review process.

**Backups are on you.** I run a daily cron that dumps PostgreSQL and n8n's encryption key to S3 (Backblaze B2, $0.005/GB). Restore tested quarterly. Last test took 22 minutes.

## When to Pay Instead

If your workflows generate revenue directly — payment processing, customer onboarding, order fulfillment — the $29-99/month for managed n8n or Zapier buys insurance. SLA, support, zero infrastructure mental load.

If you're prototyping or building internal tools that break silently for days without consequence, self-hosted is fine.

## My Rule of Thumb

**Revenue-critical path → managed service.**  
**Internal efficiency, reporting, notifications → self-hosted.**

The Pi in my closet runs 47 workflows. Three are revenue-critical. Those three live on n8n cloud. The other 44 run for free.

The 45 minutes monthly maintenance: `docker pull n8n:latest`, restart container, verify 5 critical workflows execute cleanly, check disk space, review error rate in Grafana dashboard I built. Boring work. But $696/year buys a lot of boring work.
