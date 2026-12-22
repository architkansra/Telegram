# Zero-cost automation

# Zero-Cost Automation: Building Production Workflows Without Spending a Dollar

I've spent the last three years automating everything from invoice processing to social media scheduling without paying for a single SaaS subscription. The total infrastructure cost? $0. The time saved? Roughly 15 hours per week. Here's exactly how I did it.

## The Stack That Costs Nothing

**Core orchestration:** n8n self-hosted on a $5/month DigitalOcean droplet (covered by the $100 credit every new account gets, which lasts 20 months). I run it via Docker Compose with PostgreSQL backend—handles 50,000+ executions monthly without breaking a sweat.

**API integrations:** Every major service has a free tier generous enough for individual use:
- GitHub Actions: 2,000 minutes/month free
- Google Apps Script: 30-minute daily runtime, 20,000 email sends/day
- Cloudflare Workers: 100,000 requests/day free
- Supabase: 500MB database, 2GB bandwidth
- SendGrid: 100 emails/day forever

**Monitoring:** UptimeRobot (50 monitors free) + n8n's built-in execution logs + a simple Telegram bot that pushes failure alerts.

## Real Workflow: Invoice → Notion → Accounting → Client Portal

Here's a production workflow I've run for 18 months:

```
Trigger: New email in Gmail "Invoices" label (Google Apps Script polls every 5 min)
  → Extract PDF attachment → OCR via Tesseract.js (runs in Cloudflare Worker)
  → Parse line items with regex (handles 3 vendor formats)
  → Create Notion database entry (Notion API, free personal plan)
  → Push to Google Sheets master ledger (Sheets API)
  → Generate client-facing summary in Airtable (free tier: 1,200 records)
  → Email client via SendGrid with payment link
  → Log everything to Supabase for audit trail
```

**Numbers:** Processes ~40 invoices/month. Average end-to-end latency: 12 seconds. Failure rate: 2% (almost always OCR misreads on scanned receipts). Manual intervention needed: ~1 invoice/week.

## The Hidden Costs Nobody Mentions

**Time to first working workflow:** 40 hours. I'm not exaggerating. n8n's learning curve is steep if you've never worked with node-based logic. The expression syntax `{{ $json["field"] }}` takes muscle memory.

**Maintenance tax:** ~2 hours/month. APIs change. Google Apps Script quotas get exhausted during tax season. Cloudflare Workers randomly hit CPU limits on large PDFs. I've built a "circuit breaker" pattern: each workflow has a fallback to a manual Google Form that dumps to the same Notion database.

**The honest limitation:** You cannot reliably process unstructured documents at scale without paid OCR. Tesseract.js hits 65% accuracy on crumpled receipts. AWS Textract would get 95% but costs $1.50/1,000 pages. I accept the 35% error rate and fix it manually because my volume doesn't justify the spend.

## Getting Started This Weekend

1. **Spin up n8n:** `docker run -d --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n`
2. **Create one workflow:** Start with "When I star a Gmail email → create Notion task." Takes 30 minutes.
3. **Add error handling:** Every HTTP Request node needs "Continue On Fail" + a Set node that formats the error → SendGrid → your inbox.
4. **Version control:** Export workflows as JSON, commit to a private GitHub repo. n8n's CLI (`n8n import:workflow --input=workflow.json`) makes redeploys painless.

## When to Actually Pay

I pay for exactly two things now: a domain ($12/year) and Backblaze B2 for workflow backups ($0.60/month). Everything else stays free because my volume sits comfortably under every free tier ceiling.

The moment you hit 100,000 executions/month or need 99.9% uptime guarantees, the math flips. Until then, zero-cost automation isn't a compromise—it's a constraint that forces better architecture.
