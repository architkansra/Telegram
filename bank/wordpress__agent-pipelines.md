# Agent pipelines

# Building Agent Pipelines That Don't Break at 3 AM

I've built six production agent pipelines over the last two years. Three failed silently. Two worked until they didn't. One has been running for 14 months with zero manual intervention.

Here's what the successful one looks like, and why the others died.

## The Architecture That Survived

**Core principle: every agent writes to a log, not to the next agent.**

My working pipeline has four stages, each a separate process communicating through Redis streams:

```
Ingestion → Classification → Enrichment → Routing
```

Each stage is a consumer group reading from one stream, writing to the next. No direct HTTP calls between agents. No shared databases. If enrichment crashes, classification keeps filling its stream. When enrichment restarts, it picks up where it left off.

### Stage 1: Ingestion (Python, ~200 lines)

Pulls from three sources: Gmail API, Slack webhook, and a webhook endpoint for manual submissions. Normalizes everything to a single JSON schema:

```json
{
  "id": "msg_abc123",
  "source": "gmail|slack|webhook",
  "raw": {...},
  "text": "extracted plain text",
  "attachments": ["s3://bucket/key1", "s3://bucket/key2"],
  "received_at": 1699999999
}
```

Writes to `stream:ingestion`. Acknowledges source only after Redis confirms write. Gmail messages get marked read. Slack gets a reaction emoji. Webhook returns 202.

**Cost:** $0.003 per 1,000 messages (Lambda + Redis).

### Stage 2: Classification (Python + spaCy, ~400 lines)

Reads from `stream:ingestion`, writes to `stream:classified`.

Uses a fine-tuned spaCy textcat model (3.7MB, loads in 120ms cold). Nine labels: `invoice`, `support_request`, `feature_request`, `bug_report`, `spam`, `newsletter`, `meeting_request`, `reference`, `other`.

Confidence threshold: 0.82. Below that, writes to `stream:needs_review` instead. About 12% of messages land there.

Model retrains monthly from the review queue. Last retrain improved F1 from 0.87 to 0.91.

### Stage 3: Enrichment (Node.js, ~600 lines)

Reads from `stream:classified`. For each message, runs 3-7 enrichment tasks in parallel with a semaphore (max 4 concurrent):

- **Entity extraction** (spaCy NER): vendors, amounts, dates, ticket numbers
- **Thread reconstruction**: fetches Gmail thread history, Slack thread replies
- **Attachment OCR**: Tesseract on PDFs, Textract on images > 2MB
- **CRM lookup**: HubSpot API for known contacts/companies
- **Knowledge base search**: Pinecone vector search for similar past messages
- **Sentiment**: VADER for support tickets, custom model for sales
- **Priority scoring**: weighted formula (source weight × sentiment × keyword matches × customer tier)

Writes enriched payload to `stream:enriched`. Failed enrichments get retried 3x with exponential backoff, then dead-lettered to `stream:enrichment_failed`.

**Key detail:** enrichment tasks are pure functions. No external state. Makes retries idempotent and testing trivial.

### Stage 4: Routing (Go, ~300 lines)

Reads from `stream:enriched`. Routes to destinations based on classification + enrichment:

| Classification | Priority | Destination |
|----------------|----------|-------------|
| invoice | any | Xero API + Slack #finance |
| support_request | high | Linear ticket + PagerDuty |
| support_request | low | Linear ticket only |
| bug_report | any | Linear + GitHub issue |
| feature_request | any | Productboard + Slack #product |
| meeting_request | any | Calendly link reply + Calendar event |
| spam/newsletter | any | Archive, no notification |

Each route is a separate function with its own error handling. Xero failures retry 5x over 4 hours. Linear failures alert on-call. Slack failures log and continue—never block the pipeline.

## The Monitoring That Catches Things

Three dashboards (Grafana, free tier):

1. **Lag dashboard**: consumer group lag per stream. Alert if > 100 messages or > 5 minutes.
2. **Dead letter dashboard**: count and sample of messages in each `_failed` stream.
3. **Cost dashboard**: Lambda invocations, Redis memory, API calls per source.

One PagerDuty rule: "ingestion lag > 10 minutes for 5 minutes." Has fired twice in 14 months. Both times: Gmail API quota exhaustion.

## The Honest Trade-off

**This architecture adds 2-4 seconds of latency per message.**

Ingestion → classification → enrichment → routing averages 3.2 seconds end-to-end. For my use case (async email/Slack processing), that's invisible. If you need sub-second response—like a chatbot or real-time fraud check—this pattern adds too much overhead. You'd need synchronous calls, shared memory, or a completely different design.

I tried building a synchronous version first. It failed because one slow API (HubSpot, 8-second p99) blocked everything upstream. The async stream approach isolates slowness. But you pay in latency and operational complexity: four services to deploy, monitor, and debug instead of one.

## What I'd Change Next Time

- **Structured logging from day one.** I added correlation IDs (trace_id propagated through all stages) six months in. Debugging before that was guessing.
- **Local development parity.** Running the full stack locally requires Docker Compose with Redis, LocalStack (for AWS mocks), and ngrok for webhooks. It works but takes 15 minutes to spin up. A lighter-weight mock mode for unit tests would save hours.
- **Schema registry.** Message schemas live as TypeScript interfaces in the routing service and Python dataclasses in ingestion. They've drifted twice. A shared Protobuf or Avro schema would prevent that.

## The Numbers After 14 Months

- **Messages processed:** 2.3 million
- **Manual interventions:** 0 (dead letters auto-retried after upstream fixes)
- **Uptime:** 99.97% (two 15-minute outages, both Gmail quota)
- **Monthly cost:** $34 (Lambda, Redis, Pinecone, Textract)
-
