# AI workflows

# Building AI Workflows That Actually Ship

I spent six months stitching together language models, vector databases, and orchestration layers before I had a pipeline that didn't break every Tuesday. Here's what worked, what didn't, and the specific stack I'd rebuild today.

## The Architecture That Held

**Ingestion layer**: Apache Airflow pulling from three sources — Confluence (internal docs), Notion (product specs), and a Postgres dump of customer tickets. Each source gets its own DAG with exponential backoff retry logic. The Confluence DAG runs every 4 hours; Notion and Postgres run nightly at 2 AM UTC.

**Chunking strategy**: 512 tokens with 50-token overlap, using LangChain's `RecursiveCharacterTextSplitter` with custom separators for markdown headers, code blocks, and table boundaries. I tested 256, 512, 1024 — 512 gave the best retrieval precision@5 for our query log (0.73 vs 0.61 and 0.68 respectively).

**Embeddings**: `text-embedding-3-small` at 1536 dimensions. Cost: $0.02 per million tokens. We process ~40M tokens monthly across all sources. Switched from `text-embedding-ada-002` after A/B testing showed 4% better recall on technical queries.

**Vector store**: Pinecone serverless, `us-east-1`, single index with namespaces per source. Metadata includes `source`, `last_updated`, `doc_type`, `team_owner`. Query latency p95: 180ms. We pay ~$180/month for 2.3M vectors.

**Reranking**: Cohere Rerank v3.5 on top-20 candidates. Adds 320ms latency but lifts answer accuracy from 71% to 84% on our eval set (200 held-out questions). Worth it for user-facing chat; skipped for internal batch jobs.

**Generation**: GPT-4o-mini with a 12-shot prompt template. Temperature 0.1, max_tokens 1024. System prompt enforces citation format: `[source: namespace/doc_id#chunk]`. We log every generation to ClickHouse for drift detection.

## The Orchestration Glue

A single FastAPI service (`/query`) handles the full chain:
1. Rewrite user query with `gpt-4o-mini` (adds context from conversation history)
2. Embed rewritten query
3. Pinecone query per namespace, merge top-20
4. Cohere rerank top-20 → top-5
5. Build context window (max 8k tokens, truncate oldest chunks first)
6. Generate with citations
7. Return JSON: `{answer, citations, latency_ms, tokens_used}`

Deployed on Fly.io, 3 replicas, autoscaling at 70% CPU. P99 latency: 2.1s. Cost: ~$45/month compute + $180 Pinecone + $80 OpenAI + $25 Cohere.

## Evaluation That Catches Regressions

Weekly automated eval runs 200 golden questions through the pipeline. Metrics tracked:
- **Citation accuracy**: % of claims backed by retrieved chunks (target >90%)
- **Hallucination rate**: LLM-judged on 50-sample (target <5%)
- **Latency p95** (target <2.5s)
- **Cost per query** (target <$0.03)

We use `promptfoo` for the harness, GitHub Actions on schedule. Failures block deployment. Last quarter we caught a regression where a Pinecone index rebuild dropped namespace metadata — citation accuracy fell to 67% before the gate caught it.

## One Honest Trade-off

**We accept stale data for speed.** The nightly Notion/Postgres sync means answers can reflect yesterday's product spec or last week's ticket status. For our use case (internal team assistant), that's fine. If you need real-time accuracy — say, for customer-facing pricing or inventory — this architecture won't work without CDC pipelines and streaming embeddings, which adds 3-4x complexity and cost.

## What I'd Change Next

1. **Hybrid search**: Add BM25 via Elasticsearch for exact-match queries (error codes, SKUs). Dense vectors miss those.
2. **Query classification**: Route simple fact lookups to a smaller model (Haiku or 3.5-turbo) — saves ~60% on generation cost.
3. **Feedback loop**: Capture thumbs-up/down per answer, fine-tune a LoRA adapter monthly. Current eval is static; production distribution drifts.

The stack isn't elegant. It's held together by retries, timeouts, and a lot of logging. But it answers 1,200 queries/day with 84% accuracy and costs less than one senior engineer. That's the bar.
