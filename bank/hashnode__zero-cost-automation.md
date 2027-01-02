# Zero-cost automation

# Building a Production-Ready Automation Engine Without Spending a Dime

Subscription fatigue is the fastest way to kill a fledgling digital revenue stream. When you are testing out micro-services, affiliate aggregation, niche newsletters, or automated programmatic sites, a stack of recurring $20-to-$50 SaaS bills—Zapier, Make, managed databases, dedicated VPS hosting—eats your margins before you prove proof of concept.

I run several automated side pipelines that generate revenue every month without paying a single dollar in infrastructure costs. You do not need enterprise integration platforms to glue the internet together. By leveraging generous developer tiers and combining distinct cloud primitives, you can build a resilient, fully automated data pipeline that costs exactly $0.00 to run.

Here is the exact blueprint I use, along with the operational compromises you need to understand before deploying it.

---

## The Zero-Cost Architecture

Most automation fails when creators try to do everything within a single tool. Zapier gets expensive because they charge per execution step. The key to zero-cost engineering is splitting your workload into three specific layers:

1. **The Edge Listener (Ingestion):** Cloudflare Workers
2. **The Heavy Compute Engine (Batch Processing):** GitHub Actions
3. **The State Store (Database):** Supabase (PostgreSQL) or Cloudflare D1
4. **The Interface (Alerts & Manual Overrides):** Telegram Bot API

```
   [ Webhook / Event ]
            │
            ▼
┌─────────────────────────┐
│   Cloudflare Worker     │  <-- Free (100k requests/day)
│  (Validates & Filters)  │
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│      GitHub Action      │  <-- Free (2,000 mins/month)
│  (Heavy Scraping & AI)  │
└───────────┬─────────────┘
            │
      ┌─────┴─────┐
      ▼           ▼
┌───────────┐ ┌───────────────┐
│ Supabase  │ │ Telegram Bot  │
│ (State/DB)│ │ (Alerts/Admin)│
└───────────┘ └───────────────┘
```

---

## Step 1: The Edge Listener (Cloudflare Workers)

Never run polling scripts on your local machine or pay for a lightweight server just to wait around for incoming webhooks. 

Cloudflare Workers provide 100,000 free requests every single day on their free plan. I use a Worker as a bouncer. It intercepts webhooks (such as Stripe payments, Gumroad sales, or raw RSS updates), validates payloads, strips unnecessary metadata, and decides whether an event warrants firing up a heavier process.

Here is a minimal TypeScript snippet running at the edge:

```typescript
export default {
  async fetch(request: Request, env: any): Promise<Response> {
    if (request.method !== "POST") {
      return new Response("Method not allowed", { status: 405 });
    }

    const payload = await request.json();

    // Deduplication or lightweight validation
    if (!payload.event || payload.secret !== env.SHARED_SECRET) {
      return new Response("Unauthorized", { status: 401 });
    }

    // Trigger GitHub Action via repository dispatch
    const ghResponse = await fetch(
      `https://api.github.com/repos/${env.GH_OWNER}/${env.GH_REPO
