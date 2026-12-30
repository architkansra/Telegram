# Zero-cost automation

# The Zero-Dollar Automation Stack: Replacing Paid SaaS with Free Compute

Every recurring subscription on a small web project is a tax on experimentation. When I audited my tooling expenses across several utility micro-services, I noticed a frustrating pattern: I was paying roughly $75 every month across Zapier, a basic VPS, and a hosted database simply to move JSON payloads between third-party APIs and run a few scheduled cron scripts.

None of these tasks required dedicated multi-core hardware. They processed lightweight text records, transformed schemas, and dispatched notifications. 

I rebuilt that entire pipeline using a combination of generous free tiers that have remained rock-solid fixtures of the developer ecosystem. Here is the exact zero-cost architecture I use to run reliable background automations, scrapers, and sync engines without spending a single cent on infrastructure.

---

## The Architectural Blueprint

Instead of relying on an all-in-one low-code automation tool, I split the pipeline into three distinct operational responsibilities:

1. **Scheduled Batch Processing:** GitHub Actions (Free tier: 2,000 Linux build minutes per month for private repositories; unlimited for public ones).
2. **Instant Edge Webhooks & Routing:** Cloudflare Workers (Free tier: 100,000 requests per day).
3. **State Storage & Relational Data:** Supabase (Free tier: 500MB PostgreSQL database) or Cloudflare D1/KV.
4. **User Interface and Alerting:** Telegram Bot API (Completely free, bidirectional, mobile-native).

```
[ External Event / Webhook ] 
             │
             ▼
   [ Cloudflare Worker ]  ───(Instant payload validation & quick write)───┐
             │                                                             │
             ▼                                                             ▼
   [ Supabase / Postgres ] ◄──(Batch processing & complex queries)── [ GitHub Actions ]
             ▲                                                             │
             │                                                             ▼
             └──────────────────(Status & Alerts)──────────────────► [ Telegram Bot ]
```

---

## Step 1: Handling Inbound Webhooks with Cloudflare Workers

If you need an endpoint to catch inbound webhooks (from payment processors, contact forms, or third-party webhooks), you do not need an active server listening on a port. A Cloudflare Worker spins up in single-digit milliseconds at the edge.

Here is a minimalist TypeScript worker that validates an incoming payload and logs it directly into a free-tier database:

```typescript
export default {
  async fetch(request: Request, env: any): Promise<Response> {
    if (request.method !== "POST") {
      return new Response("Method Not Allowed", { status: 405 });
    }

    const authHeader
