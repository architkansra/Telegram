# AI workflows

# Building AI Workflows That Actually Save Time

I spent six months stitching together language models, vector databases, and automation tools before realizing I'd built a Rube Goldberg machine that broke every Tuesday. Here's what I kept.

## The Core Pattern That Works

Every reliable AI workflow I've built follows the same skeleton: **ingest → enrich → route → act → verify**. Skip any step and the failure rate jumps from 2% to 40%.

**Ingest** pulls raw input—emails, PDFs, Slack messages, form submissions. I use n8n for this because it handles 200+ integrations natively and self-hosts on a $5 DigitalOcean droplet. Zapier works too but costs $300/month at my volume.

**Enrich** adds context. A customer email gets tagged with account tier, purchase history, and open ticket count. I store this in Supabase (PostgreSQL + vector extension) because I need both relational queries and similarity search. Pinecone is faster for pure vector work but $70/month minimum.

**Route** decides which model handles what. Simple classification → GPT-3.5-turbo ($0.002/1K tokens). Complex reasoning → GPT-4 ($0.03/1K tokens). Code generation → Claude 3 Opus. I route with a lightweight classifier I fine-tuned on 3,000 labeled examples—costs $12 to train, saves $200/month in model fees.

**Act** executes the output. Draft reply, create Jira ticket, update Notion page, trigger webhook. This is where most workflows fail: the model hallucinates a Jira field name and the whole chain stops. I wrap every action in a validation schema (Zod for TypeScript, Pydantic for Python) that rejects malformed output before it hits the API.

**Verify** runs a shadow check. Did the ticket actually create? Does the draft reply reference the right order number? I log every input/output pair to a separate audit table. Once a week I sample 50 runs and grade them. My target: 95% pass rate.

## Tools I Actually Pay For

| Tool | Monthly Cost | What It Replaces |
|------|-------------|------------------|
| n8n (self-hosted) | $5 (VPS) | Zapier, Make |
| Supabase Pro | $25 | Airtable + Pinecone |
| OpenAI API | ~$80 | Various SaaS AI features |
| LangSmith | $39 | Custom logging/debugging |
| Browserbase | $50 | Selenium/Playwright infrastructure |

Total: ~$200/month for workflows that handle ~15,000 tasks. The SaaS equivalents would run $2,000+.

## A Concrete Example: Support Triage

**Before:** 3-person team manually routing 200 tickets/day. Average first response: 4.2 hours.

**After:** Workflow ingests via Gmail API → enriches with Supabase customer data → routes by issue type (billing → GPT-3.5, technical → GPT-4, feature request → Claude) → drafts reply in Gmail drafts → human reviews → sends.

**Results:** 180/200 tickets auto-drafted. Human review takes 90 seconds/ticket. First response: 22 minutes. One support hire deferred indefinitely.

**The catch:** Hallucinated refund amounts. GPT-3.5 invented $47.50 refunds on $29 plans. Fixed by adding a "refund calculator" tool the model must call—hardcoded logic, zero model discretion on money.

## The Honest Limitation

These workflows degrade silently. A model update changes output format slightly. A vendor API adds a required field. The validation schema catches it, but the task sits in "failed" state until someone notices. I have no automated alerting that distinguishes "transient API blip" from "structural break." My weekly audit catches it, but that means up to 7 days of silent failures.

I've tried automated regression tests against golden datasets. They catch 60% of breaks. The other 40% are semantic—output validates but means something wrong. No tooling solves this yet. Budget 2 hours/week for manual review if you run this in production.

## What I'd Build Next

A "workflow health score" dashboard: success rate, latency p95, token cost per task, human intervention rate. Alert when any metric shifts >2 standard deviations from 30-day baseline. But that's a month of engineering work, and the weekly audit works well enough for now.

---

*Running these workflows since 2023. Stack evolves monthly. Principles haven't changed.*
