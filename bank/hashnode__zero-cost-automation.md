# Zero-cost automation

# Zero-Cost Automation: Building Production Workflows Without Spending a Dollar

I've run a solo consulting practice for six years. My monthly software budget is $0. Not "low"—zero. Every automation I use in production, from client onboarding to invoice generation to deployment pipelines, runs on free tiers, open-source tools, or self-hosted infrastructure I control.

Here's how I built it, what it actually costs in time, and where the model breaks.

## The Stack That Costs Nothing

**Infrastructure:** Oracle Cloud Free Tier (2 AMD EPYC VMs, 4 ARM Ampere cores, 24 GB RAM total). I run a Kubernetes cluster on the ARM instances using k3s. The AMD instances handle databases and reverse proxies. Uptime over the last 18 months: 99.7%, with the only downtime coming from my own bad YAML.

**Automation Engine:** n8n self-hosted on Kubernetes. The community edition handles 2,000+ executions monthly across 47 workflows. Memory footprint: ~400 MB. I use the SQLite backend (built-in) because my workflow count stays under 100. If I hit 200+, I'll migrate to Postgres—also free on the same cluster.

**CI/CD:** GitHub Actions (2,000 free minutes/month on private repos). My build-deploy-test pipeline for three microservices averages 1,200 minutes. I parallelize jobs and cache Docker layers aggressively. The trick: `actions/cache` with a key based on `package-lock.json` hash saves ~60% of build time.

**Monitoring:** Prometheus + Grafana stack via kube-prometheus-stack Helm chart. Alertmanager routes to Telegram (free bot API) and email (SendGrid free tier: 100 emails/day). I track 12 custom metrics per service. Dashboard load time: <2 seconds.

**Secrets:** Bitwarden self-hosted (Vaultwarden, actually—Rust rewrite, ~10 MB RAM). Syncs across devices, browser extension works, CLI (`bw`) integrates into deployment scripts. Zero cost, full control.

## A Real Workflow: Client Onboarding

When a prospect signs a proposal (PandaDoc webhook → n8n), this chain fires:

1. **Create GitHub repo** from template (Terraform + Kubernetes manifests) — `gh api` call
2. **Provision DNS** via Cloudflare API (A record + CNAME for www) — 2 API calls
3. **Generate TLS cert** via cert-manager (Let's Encrypt, automatic) — zero touch
4. **Spin up namespace + deploy** via ArgoCD (watches the new repo) — ~3 minutes
5. **Create Stripe customer + subscription** (metered billing) — idempotent API call
6. **Send Slack notification** to #launches channel with links — formatted markdown
7. **Log to Airtable** (free tier: 1,200 records) for CRM sync — single `PATCH`

Total latency: 4–6 minutes. Human steps eliminated: 12. Time saved per client: ~45 minutes.

The n8n workflow has 23 nodes. Three are custom Function nodes (JavaScript) for data transformation. Two are HTTP Request nodes with retry logic (exponential backoff, max 3 attempts). One is an Error Trigger that posts to a dedicated "failures" Slack channel with full payload context.

## The Hidden Cost: Maintenance Hours

Here's the trade-off nobody mentions in "free tier" tutorials.

**Oracle Cloud** reclaims idle ARM instances after 7 days of <10% CPU utilization. I run a cron job (GitHub Action, daily) that spins a dummy workload for 5 minutes. Without it, I lose nodes. Lost two clusters before automating this.

**GitHub Actions** minutes don't roll over. December is tight—holiday deployments + year-end client work burned 1,950 minutes last year. I now batch non-urgent builds to the first week of each month.

**n8n upgrades** break workflows roughly once per quarter. The 0.200 → 0.210 migration renamed `Set` node output structure. Three workflows failed silently (no error, just empty data). I now pin the Docker image (`n8nio/n8n:0.234.1`) and test upgrades in a staging namespace first.

**Cert-manager + Cloudflare** DNS-01 challenges fail when Cloudflare's API rate limit hits (1,200 requests/5 minutes). I added a 30-second `sleep` in the cert-manager `ClusterIssuer` webhook config. Hacky. Works.

**Vaultwarden** doesn't support organizations in the free version. I share credentials via exported JSON + age encryption (`age -r <pubkey> secrets.json`). Manual step. Annoying. Acceptable for solo work.

## When This Model Stops Working

At ~50 concurrent client deployments, the Oracle Free Tier hits network egress limits (10 TB/month). My current average: 2.3 TB. At 15 TB, I'd need to negotiate or migrate.

GitHub Actions becomes a bottleneck at ~15 microservices with parallel test suites. I've modeled it: 22 services × 8 min build × 15 deploys/day = 2,640 minutes. The $4/month per 1,000 extra minutes is the first money I'd spend.

n8n's SQLite backend corrupts under concurrent write load above ~50 workflows executing simultaneously. Postgres migration is a 2-hour job I've documented but not executed.

## The Rule I Follow

**Automate the painful, document the fragile, pay for the critical.**

Painful: repetitive API choreography (onboarding, DNS, secrets). Automated.
Fragile: Oracle instance reclamation, cert-manager rate limits, n8n upgrade breaks. Documented in a private wiki with runbooks.
Critical: Client data, uptime, deploy reliability. Still free—but I'd pay before letting them fail.

The system isn't free. It costs 3–4 hours monthly in maintenance, debugging, and upgrade testing. But it scales to $15k MRR without a single subscription invoice. That math works for me. Your threshold will differ.
