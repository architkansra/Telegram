# Zero-cost automation

# Zero-Cost Automation: Building Production Workflows Without Spending a Dollar

I've run a consulting side business for three years on automation that costs exactly zero dollars monthly. Not "low cost" — zero. Here's how I built it, what breaks, and where the hidden expenses actually live.

## The Stack That Costs Nothing

**GitHub Actions** — 2,000 free minutes/month on private repos. That's ~33 hours of compute. My longest workflow runs 12 minutes. I run 40+ workflows monthly and never hit the limit.

**Cloudflare Workers** — 100,000 free requests/day. My webhook handlers, API proxies, and scheduled jobs run here. Cold starts under 50ms. Zero cold-start penalty for cron triggers.

**Supabase (free tier)** — 500MB database, 1GB file storage, 2GB bandwidth. Auth, realtime, edge functions included. I store webhook logs, user configs, and generated reports here.

**Resend (free tier)** — 3,000 emails/month. Transactional only, but that's all automation needs. DKIM/SPF setup takes 10 minutes.

**UptimeRobot** — 50 monitors, 5-minute intervals. Pings my Workers endpoints to keep them warm and alerts me when something actually breaks.

**Total monthly bill: $0.00**

## A Real Workflow: Client Invoice Generation

Every Monday at 6 AM UTC, this runs:

1. **GitHub Actions cron** triggers → calls Cloudflare Worker endpoint
2. **Worker** queries Supabase for clients with `billing_day = 'monday'` and `status = 'active'`
3. **Worker** pulls hours from Toggl API (free tier: 1,000 requests/day) for each client's project
4. **Worker** renders HTML invoice template with Handlebars, converts to PDF via `@react-pdf/renderer` (runs in Worker, no external service)
5. **Worker** stores PDF in Supabase storage, creates invoice record
6. **Worker** sends email via Resend with PDF attached
7. **GitHub Actions** logs success/failure to Supabase for audit trail

**Lines of code:** ~180 across Worker + Action + SQL migrations  
**Maintenance:** One dependency update in 14 months  
**Failure rate:** 2/600 runs (both Toggl API timeouts, auto-retry fixed them)

## The Hidden Costs Nobody Mentions

**Time-to-first-working-setup:** 40 hours for me. Learning Workers' module system, Supabase RLS policies, GitHub Actions matrix strategies, PDF generation quirks. If you bill $100/hr, that's $4,000 "spent" before first invoice sends.

**Debugging distributed logs:** When the PDF looks wrong, you're checking GitHub Actions logs → Worker console → Supabase dashboard → Resend delivery status. No single pane of glass. I built a tiny internal dashboard (another Worker) to correlate request IDs across services.

**Vendor lock-in is real:** My Workers use `waitUntil()` for background tasks, Supabase-specific RLS syntax, GitHub Actions `uses:` actions. Moving to AWS/GCP/Azure would be a rewrite, not a migration.

**Rate limits bite at scale:** Cloudflare's 100k requests sounds huge until a stuck webhook loops 50k times in an hour. I added a Redis-backed rate limiter (Upstash free tier: 10k requests/day) after the second incident.

**No SLA, no support:** When GitHub Actions had a 3-hour outage last year, my Monday invoices sent Thursday. Clients didn't care — but they would if I promised "automated delivery."

## The Trade-Off I Accept

**I trade operational maturity for zero marginal cost.**

No observability stack, no staging environment, no blue-green deployments, no automated rollback. I push to `main`, it deploys. If it breaks, I revert the commit and redeploy. Mean time to recovery: ~8 minutes.

For a side business generating $3-5k/month with two clients, this is the right call. For a team of five serving enterprise contracts? I'd pay for Temporal, Datadog, and a proper CI/CD pipeline tomorrow.

## Start Here This Weekend

1. **Create a GitHub repo** — private, add a `README.md`
2. **Enable GitHub Actions** — Settings → Actions → General → Allow all actions
3. **Write one workflow** — `.github/workflows/hello.yml`:
   ```yaml
   name: Hello
   on:
     schedule:
       - cron: '0 6 * * 1'  # Monday 6 AM UTC
   jobs:
     run:
       runs-on: ubuntu-latest
       steps:
         - run: echo "It works $(date)"
   ```
4. **Push and wait for Monday** — check the Actions tab

That's your foundation. Next weekend: add a Cloudflare Worker that hits an API and logs to Supabase. The week after: send an email.

Zero-cost automation isn't free. It's paid in hours instead of dollars. For me, that exchange rate still makes sense. Your rate may differ.
