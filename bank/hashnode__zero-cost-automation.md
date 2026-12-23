# Zero-cost automation

# Zero-Cost Automation: How I Run 47 Workflows Without Paying for SaaS

I used to spend $340/month on Zapier, Make, and n8n cloud. Then I hit a wall: the pricing tiers punished growth. Every new webhook, every additional execution, every team member added another line item. So I moved everything to self-hosted infrastructure I already owned.

Here's the actual stack, the real costs, and where it hurts.

## The Infrastructure I Already Had

A $6/month DigitalOcean droplet (1 vCPU, 1GB RAM, 25GB SSD). A Raspberry Pi 4 sitting in my closet running Pi-hole. A free Oracle Cloud ARM instance (4 vCPU, 24GB RAM) that I claimed during their always-free tier launch.

Total incremental cost: $0. The droplet was already running my blog. The Pi was already doing DNS. The Oracle instance was idle.

## The Core Stack

**n8n self-hosted** on the Oracle ARM instance. Docker Compose, PostgreSQL backend, 2GB RAM allocated. Handles 2,300 executions/day across 31 workflows. Cold starts take 3-4 seconds; warm executions average 180ms.

**Huginn** on the Raspberry Pi for RSS monitoring, API polling, and event agents. 47 agents running, checking 120+ feeds every 15 minutes. Uses ~400MB RAM. Been running 14 months without a restart.

**Cron + shell scripts** on the droplet for the boring stuff: database backups, log rotation, SSL renewals, uptime checks. 12 cron jobs, zero failures in 8 months.

**GitHub Actions** for CI/CD and scheduled tasks that need ephemeral compute. 2,000 free minutes/month covers my test suites, dependency updates, and weekly report generation.

## A Real Workflow: Invoice Processing

Client emails PDF invoice → Gmail trigger (n8n) → PDF.co API (free tier: 50 docs/month) extracts text → Regex parses vendor, amount, due date → Notion API creates database entry → Slack DMs me for approval → Approved? → Wise API initiates payment → Marks Notion status paid.

Runs 15-20 times/month. Cost: $0. PDF.co free tier covers it. Wise API has no monthly fee.

## The Hidden Costs Nobody Mentions

**Observability is manual.** No built-in dashboards. I built a simple Grafana + Loki stack on the droplet to aggregate logs. Took a Saturday. Now I can query "show me all failed executions in the last 7 days" but I maintain the dashboards myself.

**Upgrades are on you.** n8n releases weekly. I test in a staging workflow, then `docker compose pull && docker compose up -d` on production. One bad upgrade in 14 months (version 0.234 broke the Notion node). Rollback took 4 minutes.

**No support escalation.** When the Oracle instance had a network blip last quarter, I waited 6 hours for it to recover. No SLA, no one to call. If this ran revenue-critical paths, I'd pay for redundancy.

**Secret management is DIY.** I use `.env` files mounted into containers, rotated manually every 90 days. No Vault, no rotation policies, no audit trail. Works for solo; wouldn't pass a SOC2 audit.

## The Trade-Off I Accept

I spend ~3 hours/month on maintenance: updates, log cleanup, certificate renewals, occasional debugging. At my consulting rate, that's "expensive" time. But I learn the internals of every tool I depend on. When something breaks, I fix it in minutes instead of filing a ticket and waiting days.

If you value control over convenience, and you have spare compute, the math works. If you bill $200/hour and hate Linux logs, buy the SaaS.

## What I'd Do Differently

Start with **one** workflow on self-hosted n8n. Run it for 30 days. Measure actual execution volume, error rates, recovery time. Then migrate the second. I moved everything in a weekend and spent two weeks fixing edge cases I'd missed.

The `docker-compose.yml` for my n8n stack lives in a private repo. If you want a starting point, the official n8n Docker docs have a solid compose file—just add `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD` environment variables and a volume for the database.

---

*Running this stack since March 2023. Current uptime: 99.7% (self-measured). Biggest outage: 4 hours when I fat-fingered a firewall rule on the Oracle instance.*
