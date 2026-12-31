# Zero-cost automation

# Building Production-Grade Automation Pipelines for Exactly Zero Dollars

When I started building automated pipelines for background tasks, data aggregation, and monitoring, I made the common mistake of stitching together subscription SaaS platforms. Services like Zapier and Make are convenient, but the economics break down fast once your tasks cross a few thousand operations per month. Paying fifty dollars a month to move small JSON payloads between APIs makes little sense when the underlying cloud primitives are virtually free.

Over the past few years, I moved my entire personal automation stack to a zero-cost architecture. This setup handles scheduled scrapers, notification dispatchers, and state-driven reporting pipelines without generating a single invoice. 

Here is the exact infrastructure, tool choices, and code structure required to build an automation system that stays entirely within generous, permanent free tiers.

---

## The Zero-Cost Stack Architecture

A reliable automation pipeline requires three distinct components:
1. **Compute / Execution Engine:** Runs your code on a schedule or via incoming webhooks.
2. **State Management / Storage:** Persists data between execution runs.
3. **Notification / Dispatch Interface:** Alerts you when something requires attention or delivers completed outputs.

Here is the tool selection that satisfies all three layers without credit-card commitments.

| Layer | Tool | Free Tier Limit |
|---|---|---|
| Scheduled Compute | GitHub Actions | 2,000 minutes/month (private repos), unlimited (public) |
| On-Demand Compute | Cloudflare Workers | 100,000 requests/day |
| Persistence | Git Repository / Cloudflare D1 | 5 GB storage (D1) / Flat files in repo |
| Dispatch / Alerting | Telegram Bot API / Discord Webhooks | Unlimited within standard rate limits |

---

## Layer 1: Scheduled Compute with GitHub Actions

Most developers view GitHub Actions strictly as a CI/CD tool for running tests and building containers. In reality, it is a scheduled compute platform that provisions an isolated Ubuntu runner on demand.

For recurring batch jobs (e.g., scraping an endpoint, running an analysis script, pinging an API), you can configure a standard cron schedule.

Create a workflow file in your repository at `.github/workflows/worker.yml`:

```yaml
name: Automation Worker

on:
  schedule:
    # Runs every 6 hours
    - cron: '
