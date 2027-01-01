# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Mortgage

I didn't set out to build a portfolio of automated income streams. I was a senior backend engineer at a fintech company, tired of the on-call rotation, and wondering if the scripts I wrote to save myself 20 minutes a day could save other people enough money to pay for themselves.

Three years later, three of those scripts cover my mortgage payment. Here's exactly what they are, how they work, and the one thing nobody tells you about maintaining them.

## The First One: Shopify Order Sync for Accounting Firms

**What it does:** Pulls orders from Shopify via REST API, normalizes the data (handles refunds, partial fulfillments, multi-currency), and pushes journal entries into QuickBooks Online using their batch API.

**Stack:** Python 3.11, FastAPI, PostgreSQL, hosted on Railway ($20/month). Scheduled via cron every 15 minutes.

**Revenue:** $2,400/month from 12 accounting firms at $200/month each.

**The hard part wasn't the API integration.** It was the edge cases: Shopify's `processed_at` vs `created_at` timestamps drifting during high-volume flash sales, QuickBooks' 100-line-item limit per batch request, the way Canadian tax rules require separate line items for GST/PST/HST.

I spent six weeks on the first version. Three of those weeks were just building a test harness that replayed 18 months of real client data (anonymized) against the integration to catch every permutation of refund, partial refund, exchange rate fluctuation, and inventory adjustment.

**Pricing insight:** I started at $97/month. Nobody bought. Raised to $197/month and positioned it as "reconciliation insurance" — the cost of one missed journal entry that triggers a CRA audit. Closed 4 deals in two weeks.

## The Second One: Amazon FBA Reimbursement Auditor

**What it does:** Downloads FBA inventory reports via SP-API, cross-references against inbound shipment records and customer return reports, identifies discrepancies Amazon owes money for (lost inventory, damaged in warehouse, wrong fees charged), generates the case files with exact evidence Amazon's support team needs to approve reimbursement.

**Stack:** Node.js 20, TypeScript, BullMQ for job queue, Redis, PostgreSQL, hosted on Render ($45/month including managed Redis).

**Revenue:** $3,100/month from 31 sellers at $100/month base + 15% of recovered funds (capped at $500/month per client).

**The breakthrough:** Most competitors just dump a CSV of "potential reimbursements." Sellers don't have time to file 47 separate cases. My version auto-generates the exact case template Amazon expects — including the `shipment_id`, `fulfillment_center_id`, `quantity`, `reason_code`, and attached PDF evidence — so the seller clicks "submit" once per case.

**Maintenance burden:** SP-API tokens rotate every hour. LWA authorization grants expire annually. Amazon changes report schemas without notice (they removed `fulfillment_center_id` from the inventory report in March 2023, broke my parser for three days). I spend ~6 hours/month on API maintenance.

## The Third One: SaaS Churn Prediction + Automated Win-Back

**What it does:** Connects to Stripe, Pulls subscription events via webhook, builds cohort retention curves, identifies accounts at >70% churn risk based on usage drop-off patterns (login frequency, feature adoption, support ticket sentiment), triggers personalized email sequences via SendGrid with dynamic content pulled from their actual usage data.

**Stack:** Go 1.22, SQLite (embedded, zero infra), hosted on a $5 DigitalOcean droplet. Single binary, 12MB.

**Revenue:** $1,800/month from 6 B2B SaaS companies at $300/month.

**Why Go?** The binary deploys via `scp` and runs as a systemd service. No container orchestration, no Kubernetes, no cold starts. The SQLite database handles 50M+ events on that $5 droplet because it's mostly append-only writes with periodic aggregation jobs.

**The model is embarrassingly simple:** Logistic regression on 12 features (days since last login, feature adoption ratio, support tickets last 30 days, plan tier, team size, etc.). Trained offline on each client's historical data, retrained monthly via cron. AUC 0.84 — not state-of-the-art, but explainable enough that the CS team trusts it.

## The Honest Trade-Off Nobody Mentions

**Every single one of these requires a human in the loop for edge cases.**

The Shopify sync needs manual intervention when a client changes their chart of accounts mid-year. The FBA auditor needs a human to review cases where Amazon rejects the evidence (happens ~12% of the time). The churn tool needs someone to approve the win-back email before it sends to a $50K ARR account.

I automate the 90% that's predictable. The 10% that's weird — that's where the value actually lives, and that's why clients keep paying. If I fully automated the edge cases, I'd lose the trust that justifies the price.

## What It Costs to Run

| Service | Monthly Infra | Monthly Maintenance |
|---------|---------------|---------------------|
| Shopify Sync | $20 | ~4 hours |
| FBA Auditor | $45 | ~6 hours |
| Churn Predictor | $5 | ~2 hours |
| **Total** | **$70** | **~12 hours** |

Net: ~$7,230/month before taxes. After estimated 30% tax: ~$5,060/month.

My mortgage is $4,800.

## How to Start Without Quitting Your Job

1. **Pick one painful, repetitive process** you already understand from your day job. Not "AI content generation" — something with deterministic inputs and outputs where errors cost real money.

2. **Build for one specific company first.** Charge them $500/month to solve it. Their data, their edge cases, their feedback. Don't build a product; build a solution.

3. **Document every edge case** in a Notion page. After 3 months, you'll have the spec for the generalized version.

4. **Only then build the multi-tenant version.** Use the first client's revenue to fund the rewrite.

5. **Price at 10x the manual labor cost.** If it takes a bookkeeper 5 hours/month at $50/hour = $250, charge $250/month.
