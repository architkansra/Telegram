# Zero-cost automation

# Zero-Cost Automation: Building Workflows Without Spending a Dollar

I've spent the last three years automating repetitive tasks across freelance projects, side hustles, and client work. My total spend on automation tools: $0. Not because I'm cheap—because the free tiers of modern tools are genuinely sufficient for 90% of what I need.

Here's how I build production-grade automations without opening my wallet.

## The Stack That Costs Nothing

**Core orchestration:** n8n (self-hosted on a $5/month VPS, but the software is free) or GitHub Actions for simpler triggers. I started with GitHub Actions because I already had private repos. The 2,000 free minutes/month on private repos handles ~400 workflow runs—plenty for personal use.

**Data movement:** Google Sheets API (free), Airtable free tier (1,000 records/base), Notion API (free personal use). I push/pull data between these constantly.

**Communication:** Slack webhook URLs (free), Discord webhooks (free), Gmail API (free with OAuth). Telegram Bot API (free, no limits I've hit).

**Compute:** GitHub Actions, GitLab CI (400 free minutes), Cloudflare Workers (100,000 requests/day free). I run scheduled scrapers, data transforms, and webhook handlers on Cloudflare Workers—zero cold start, global edge.

**Monitoring:** UptimeRobot (50 monitors free), Healthchecks.io (20 checks free), custom status page on GitHub Pages.

## A Real Example: Client Invoice Pipeline

Every Monday at 9 AM, a GitHub Action triggers:

1. **Fetch** new rows from a Google Sheet where clients log hours (Sheets API, service account auth)
2. **Validate** each row: rate exists, hours > 0, project code matches known list (JavaScript in the action)
3. **Generate** PDF invoices using `@react-pdf/renderer` (runs in the action, no external service)
4. **Upload** PDFs to a Google Drive folder (Drive API, same service account)
5. **Post** summary to a private Slack channel via incoming webhook
6. **Log** run metadata to a second sheet for audit trail

The workflow file is 180 lines of YAML. Runs in ~45 seconds. Costs 1 minute of GitHub Actions compute. I've processed 200+ invoices this way—zero errors, zero cost.

## The Pattern I Reuse

**Trigger → Fetch → Transform → Act → Notify → Log**

Every automation follows this. The transform step is where complexity lives. I write it as a pure function (input JSON → output JSON) so I can test locally with `node transform.js < sample-input.json`. No mocking, no CI debugging cycles.

For transforms heavier than 10 seconds, I move to Cloudflare Workers. A 500-row CSV parse + enrichment + POST to Airtable takes 2.3 seconds on the edge. The Worker code is 60 lines. Deploy: `wrangler deploy`. Done.

## Where Free Tiers Bite

**Rate limits.** GitHub Actions: 2,000 minutes/month private, but concurrent job limit is 20. If I queue 50 webhook triggers simultaneously, 30 wait. Not a problem for scheduled work—fatal for real-time user-facing flows.

**API quotas.** Google Sheets: 500 requests/100 seconds per project. I batch reads/writes (single `batchUpdate` for 100 rows). Airtable: 5 requests/second/base. I queue with exponential backoff in the Worker.

**No SLA.** If GitHub Actions goes down (happens ~twice/year), my Monday invoice run doesn't execute. I have a manual "re-run" button in the Actions tab. For client-critical work, I'd pay for a managed scheduler—but I haven't needed to yet.

## The Trade-Off I Accept

**Maintenance burden.** Self-hosted n8n on a $5 VPS means I patch the OS, rotate certs, monitor disk, debug OOM kills. Managed n8n Cloud starts at €20/month. I've spent ~40 hours over two years on infra maintenance. At my rate, that's "expensive" time—but I learned Linux hardening, systemd, log rotation, and zero-downtime deploys. That knowledge compounds.

If you value time over learning, pay for managed. If you're building a portfolio of automation skills, the free tier friction is the curriculum.

## Start This Week

1. Pick one repetitive task you do weekly (data entry, report generation, file renaming)
2. Write the transform as a pure JS/Python function—test with real sample data
3. Wrap in GitHub Actions with a `schedule` trigger
4. Add a Slack/Discord webhook for success/failure notification
5. Run manually first (`workflow_dispatch`), then let the schedule take over

Your first run will fail. The error message teaches you the next piece. That's the loop.
