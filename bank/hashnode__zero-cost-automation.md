# Zero-cost automation

# Zero-Cost Automation: How I Built a $0/Month Infrastructure That Handles 50K Tasks Daily

I used to spend $400/month on Zapier, Make, and n8n cloud plans. Then I hit a rate limit during a product launch and watched 3,000 webhook events queue up and fail. That was the day I started moving everything to self-hosted, zero-license tooling.

Twelve months later, my automation layer runs on a $6/month VPS and handles roughly 50,000 executions daily across webhook ingestion, data transformation, notifications, and database syncs. The software licenses cost exactly zero dollars.

Here's the stack, the architecture, and the one trade-off nobody mentions in the tutorials.

## The Stack (All MIT/Apache 2.0 Licensed)

**Orchestration:** n8n self-hosted (Docker)
**Message Queue:** Redis (Valkey fork)
**Database:** PostgreSQL 16
**Reverse Proxy:** Caddy (automatic HTTPS)
**Monitoring:** Uptime Kuma + custom n8n webhook to Telegram
**Backups:** restic to Backblaze B2 ($0.005/GB)

Total monthly infrastructure: $6 for a 2 vCPU / 4 GB RAM VPS at Hetzner. Backblaze costs me about $0.30/month for 60 GB of encrypted backups.

## Architecture That Actually Scales

### 1. Separate the Queue from the Worker

Default n8n runs everything in one process. At 50K executions/day, that single Node.js event loop becomes the bottleneck.

```yaml
# docker-compose.yml excerpt
services:
  n8n-main:
    image: n8nio/n8n:latest
    environment:
      - EXECUTIONS_MODE=queue
      - QUEUE_BULL_REDIS_HOST=redis
      - QUEUE_BULL_REDIS_PORT=6379
      - N8N_HOST=automation.example.com
      - WEBHOOK_URL=https://automation.example.com/
    depends_on: [redis, postgres]

  n8n-worker:
    image: n8nio/n8n:latest
    command: worker
    environment:
      - EXECUTIONS_MODE=queue
      - QUEUE_BULL_REDIS_HOST=redis
      - QUEUE_BULL_REDIS_PORT=6379
    deploy:
      replicas: 3
    depends_on: [redis, postgres]

  redis:
    image: valkey/valkey:8-alpine
    command: valkey-server --maxmemory 512mb --maxmemory-policy allkeys-lru
    volumes: [redis-data:/data]

  postgres:
    image: postgres:16-alpine
    environment:
      - POSTGRES_DB=n8n
      - POSTGRES_USER=n8n
      - POSTGRES_PASSWORD_FILE=/run/secrets/postgres_password
    volumes: [postgres-data:/var/lib/postgresql/data]
    secrets: [postgres_password]
```

Three workers consume from Redis. The main instance only handles the UI, webhook reception, and scheduling. CPU stays under 40% even during bursts.

### 2. Webhook Idempotency Without a Dedicated Store

External services retry. Stripe, GitHub, SendGrid—they all resend webhooks on non-2xx responses. I needed idempotency without adding another database table.

Solution: Redis SET with NX flag and 24-hour TTL, checked in a custom n8n "Function" node at the start of every webhook workflow.

```javascript
// Function node: "Check Idempotency"
const key = `idempotent:${$json.headers['stripe-signature'] || $json.headers['x-github-delivery'] || $json.body.id}`;
const client = $getRedisClient(); // helper I added to n8n global

const acquired = await client.set(key, '1', 'NX', 'EX', 86400);
if (!acquired) {
  return [{json: {duplicate: true, skipped: true}, noExecute: true}];
}
return [{json: $json}];
```

Cost: one Redis round-trip per webhook. At 50K/day, that's negligible.

### 3. Batch Processing for High-Volume Sources

One integration pushes 15K events/hour during peak. Individual n8n executions would overwhelm the queue.

Pattern: Webhook → Redis List (LPUSH) → Scheduled workflow (every 2 min) → LPOP batch of 500 → Process in single execution.

```javascript
// Batch processor Function node
const batchSize = 500;
const items = [];
for (let i = 0; i < batchSize; i++) {
  const item = await client.rpop('webhook:batch:stripe');
  if (!item) break;
  items.push(JSON.parse(item));
}
return items.map(item => ({json: item}));
```

This reduced executions from 15K/hour to 30/hour. Queue depth stays flat.

## Monitoring That Catches Real Problems

Uptime Kuma pings the health endpoint every 30 seconds. But the real signal comes from a workflow that runs every 5 minutes:

1. Queries n8n's internal `execution_entity` table for failed runs in last 10 minutes
2. Groups by workflow name
3. Sends Telegram alert if any workflow has >3 failures or failure rate >10%

```sql
-- Query inside n8n "Postgres" node
SELECT 
  w.name as workflow_name,
  COUNT(*) as total_runs,
  COUNT(*) FILTER (WHERE e.finished = true AND e.status = 'error') as failed_runs
FROM execution_entity e
JOIN workflow_entity w ON e.workflow_id = w.id
WHERE e.started_at > NOW() - INTERVAL '10 minutes'
GROUP BY w.name
HAVING COUNT(*) FILTER (WHERE e.finished = true AND e.status = 'error') > 3
   OR (COUNT(*) FILTER (WHERE e.finished = true AND e.status = 'error')::float / 
       NULLIF(COUNT(*) FILTER (WHERE e.finished = true), 0)) > 0.1
```

I get about one alert per month. Usually a third-party API changed their response format.

## Backups: Tested, Not Just Configured

restic to Backblaze B2 runs daily at 3 AM via systemd timer on the VPS.

```bash
# /etc/systemd/system/restic-backup.service
[Unit]
Description=Backup n8n data to B2
Requires=network-online.target
After=network-online.target

[
