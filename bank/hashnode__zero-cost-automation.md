# Zero-cost automation

# Building Production Automation Without Spending a Dollar

I've run a side project for three years that processes 40,000 API calls daily, sends 12,000 emails monthly, and backs up 200GB of data weekly. Total infrastructure cost: zero dollars.

Not "almost zero." Zero.

Here's how I built it, what broke, and the one trade-off I still negotiate with every month.

## The Stack That Costs Nothing

**Compute:** GitHub Actions (2,000 free minutes/month on private repos, unlimited on public). I run 18 scheduled workflows and 6 event-driven ones. Peak usage hits 1,400 minutes/month.

**Database:** Supabase free tier — 500MB Postgres, 1GB file storage, 2GB bandwidth. My primary tables sit at 340MB after aggressive partitioning.

**Email:** Resend free tier (3,000 emails/month) plus SendGrid's legacy free plan (100/day) as backup. I route transactional through Resend, marketing through SendGrid.

**Monitoring:** UptimeRobot (50 monitors free) + GitHub Actions workflow status badges in README. No Datadog, no PagerDuty.

**Secrets:** GitHub Encrypted Secrets (100 per repo). I rotate API keys quarterly using a dedicated workflow.

**DNS/SSL:** Cloudflare free tier. Full SSL, DDoS protection, page rules for caching.

## The Architecture Pattern

Every automation follows the same structure:

```
trigger → fetch → transform → act → notify → log
```

A concrete example — my invoice generator:

1. **Trigger:** Cron `0 9 1 * *` (1st of month, 9 AM UTC)
2. **Fetch:** Query Supabase for active subscriptions where `next_billing_date = CURRENT_DATE`
3. **Transform:** Generate PDF with `pdfkit` (Node), calculate proration for mid-cycle changes
4. **Act:** Upload PDF to Supabase Storage, create Stripe invoice via API, update `next_billing_date`
5. **Notify:** Email PDF via Resend with template ID `inv-2024-001`
6. **Log:** Insert row into `automation_logs` with `run_id`, `status`, `duration_ms`, `records_processed`

The workflow file is 87 lines. Runs in 2m 34s average.

## Handling the Free-Tier Ceilings

**GitHub Actions minutes:** I optimize ruthlessly. `actions/cache` for `node_modules` (saves 45s/run). `if: github.repository == 'owner/repo'` prevents forks from burning minutes. Self-hosted runner on an old laptop for the heaviest job (video transcoding) — 400 minutes/month off the quota.

**Supabase row limits:** 500MB sounds generous until you log every webhook. I partition `automation_logs` by month using `pg_partman`, drop partitions older than 13 months via a quarterly cleanup job. Current growth: 18MB/month.

**Email limits:** 3,000/month isn't much. I batch marketing sends to 500/day using a queue table with `sent_at IS NULL` and `scheduled_for <= NOW()`. Transactional emails get priority via a separate API key.

**Bandwidth:** 2GB/month on Supabase. PDF invoices average 180KB. 1,200 invoices = 216MB. Headroom exists but I compress with `pdfkit`'s `compress: true` and strip metadata.

## The One Trade-Off I Can't Engineer Away

**Cold starts.**

GitHub Actions spins up a fresh runner every run. First workflow after idle time: 18-22 seconds before my code executes. Supabase free tier pauses compute after 1 hour of inactivity — first query adds 3-5 seconds.

For scheduled jobs, irrelevant. For webhook handlers? Painful.

My Stripe webhook handler must respond in 10s or Stripe retries. Cold start + Supabase wake + code execution = 8-12s. I've had retries during low-traffic weekends.

Mitigation: A "keepalive" workflow pings Supabase every 15 minutes and hits the webhook endpoint with a test payload every 30 minutes. Costs 40 Actions minutes/month. Works 99% of the time.

The 1%: GitHub Actions occasionally delays scheduled workflows by 2-3 minutes during high platform load. The keepalive runs late, Supabase sleeps, next real webhook pays the penalty.

I accept this. Paying $25/month for a always-on VPS would eliminate it. I choose zero dollars and one failed webhook per quarter.

## What I'd Do Differently

Start with a monorepo. I have 6 separate repos for historical reasons. Shared npm packages (`@my/utils`, `@my/db`) mean 6x `npm install` in Actions. A monorepo with Turborepo would cache once, run everywhere. Estimated savings: 300 minutes/month.

## The Checklist Before You Start

- [ ] Map every external dependency (APIs, services, webhooks)
- [ ] Calculate monthly volume × payload size = bandwidth estimate
- [ ] Verify free tiers cover 3x your peak (headroom for growth + retries)
- [ ] Design idempotency keys for every "act" step
- [ ] Build local dev parity (Docker Compose with Supabase CLI, mock email server)
- [ ] Write the cleanup/partitioning jobs *first*, not after storage fills
- [ ] Document the cold-start behavior for every async entry point

---

Zero-cost automation isn't free. It costs design discipline, monitoring paranoia, and the occasional 3 AM debug session when a free-tier limit changes without notice.

But the invoice generator has run 36 times without manual intervention. The backup job has restored production data twice. The monitoring has caught 3 upstream API deprecations before users noticed.

That's the system working.
