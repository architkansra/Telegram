# Zero-cost automation

# Building Production Automation Without Spending a Dollar on Tools

I've run a solo consulting practice for six years. For the first three, I paid for Zapier, Make, and a handful of SaaS subscriptions that added up to $400/month. Then a client project forced me to build the same workflows on infrastructure I already controlled. The monthly bill dropped to zero. The reliability went up.

Here's what I actually use and how it fits together.

## The Stack That Costs Nothing

**GitHub Actions** — 2,000 free minutes/month on private repos. That's roughly 66 hours of compute. I've never hit the limit.

**Cloudflare Workers** — 100,000 free requests/day. The KV store gives 1 GB free. Durable Objects are included. This handles all my webhook endpoints and scheduled jobs.

**Supabase** — Free tier includes 500 MB database, 1 GB file storage, 2 GB bandwidth. Postgres with real-time subscriptions and edge functions.

**Resend** — 3,000 emails/month free. Transactional only, but that's what automation needs.

**UptimeRobot** — 50 monitors free, 5-minute intervals. Good enough for alerting on critical endpoints.

**Healthchecks.io** — 20 cron monitors free. Pings me when a scheduled job doesn't run.

That's the entire control plane. No credit card required on any of them.

## A Real Workflow: Client Invoice Processing

Every month I receive 15-20 PDF invoices from subcontractors. They land in a dedicated Gmail label. Here's the pipeline:

### 1. Email → Webhook (GitHub Actions)

A scheduled workflow runs every 15 minutes:

```yaml
# .github/workflows/check-invoices.yml
on:
  schedule:
    - cron: '*/15 * * * *'
jobs:
  fetch:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Fetch unread invoices
        run: python scripts/fetch_invoices.py
        env:
          GMAIL_APP_PASSWORD: ${{ secrets.GMAIL_APP_PASSWORD }}
          WEBHOOK_URL: ${{ secrets.CLOUDFLARE_WEBHOOK_URL }}
```

The Python script uses `imaplib` — standard library, no dependencies. It searches for unread messages with PDF attachments in the "Invoices" label, downloads them, and POSTs each to a Cloudflare Worker endpoint. Marks messages read on success.

### 2. PDF → Structured Data (Cloudflare Worker)

The Worker receives the PDF, extracts text with `pdf-parse` (bundled), and runs a regex pipeline:

```javascript
// workers/invoice-parser/index.js
import { parse } from 'pdf-parse';

export default {
  async fetch(request, env) {
    const formData = await request.formData();
    const pdf = formData.get('file');
    const buffer = await pdf.arrayBuffer();
    
    const data = await parse(Buffer.from(buffer));
    const text = data.text;
    
    // Vendor-specific extraction
    const vendor = detectVendor(text);
    const extracted = extractors[vendor](text);
    
    // Validate required fields
    if (!extracted.amount || !extracted.invoiceNumber || !extracted.date) {
      return new Response(JSON.stringify({ error: 'Missing required fields' }), { status: 400 });
    }
    
    // Store in Supabase
    await env.SUPABASE.from('invoices').insert(extracted);
    
    return new Response(JSON.stringify({ ok: true }));
  }
}
```

Each vendor has a small extraction function. Adding a new one takes ~20 lines. I have 12 vendors mapped.

### 3. Validation → Human Review (Supabase + Email)

A database trigger flags anything with confidence < 0.85 or amount > $5,000. A daily GitHub Action queries flagged rows and sends a summary email via Resend:

```
Subject: 3 invoices need review (2024-01-15)

1. ACME Corp #INV-2241 — $12,500 — Low confidence on line items
2. Beta LLC #7892 — $800 — Missing PO number
3. Delta Inc #4451 — $3,200 — Date parsing ambiguous

Review: https://my-admin.example.com/invoices?status=flagged
```

I click through, fix the two or three fields that need human eyes, mark approved. Another Action picks up approved rows and pushes to QuickBooks via their API.

### 4. Observability

Every step logs to a `pipeline_logs` table in Supabase with `step`, `status`, `duration_ms`, `error`. A Cloudflare Worker cron runs nightly and alerts via Healthchecks.io if any step failed more than 3 times in 24 hours.

Total monthly cost: $0. Total maintenance: ~2 hours/year updating vendor regexes.

## Where This Breaks Down

**File size limits.** GitHub Actions runners have 14 GB RAM but Cloudflare Workers cap request bodies at 100 MB. One client sends 200 MB PDFs. I work around it by having the Actions script split large PDFs page-by-page before sending, but it's fragile. If you regularly process files > 50 MB, you need a different ingress path — maybe direct upload to R2 (Cloudflare object storage, 10 GB free) and pass the key to the Worker.

**Cold starts.** Cloudflare Workers are fast (~0ms cold start), but Supabase edge functions can take 500-2000ms on first invocation after idle. For user-facing flows this matters. For batch automation it doesn't.

**No visual debugger.** You're reading logs, not clicking through a flowchart. When a regex fails on a weird PDF layout, you add logging, re-run, adjust. It's slower than Zapier's step-by-step replay for the first week. After that it's faster because you own the code.

## The Migration Path

If you're on Zapier/Make today, don't rewrite everything at once. Pick one workflow that:

- Runs frequently (high ROI)
- Has stable inputs (same vendors, same formats)
- Doesn't need complex branching

Build it in this stack. Run both in parallel for two weeks. Compare logs. Switch when the new one has zero failures for 10 consecutive runs.

I moved 12 workflows this way over four months. The only one I kept on Zapier triggers on Stripe webhooks and updates Notion — the Notion API rate limits are painful to handle manually, and Zapier's built-in retry logic handles it cleanly. That's the honest trade-off: some SaaS integrations are
