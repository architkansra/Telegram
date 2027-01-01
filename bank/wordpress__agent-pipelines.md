# Agent pipelines

# Building Agent Pipelines That Actually Work in Production

I've spent the last two years wiring up agent pipelines for everything from customer support triage to code review automation. Most tutorials show you a clean diagram with three boxes and arrows. Reality looks more like a plate of spaghetti where the sauce is error handling.

Here's what I've learned the hard way.

## The Architecture That Survives Contact With Reality

My production pipeline runs on three distinct layers, each with its own failure domain:

**Layer 1: Ingestion & Normalization**
Every incoming request hits a FastAPI endpoint that validates against a Pydantic schema, assigns a correlation ID, and writes to a Redis stream. I use `redis-py` with connection pooling (max 20 connections) and a 5-second timeout. The schema enforces: `request_id`, `payload`, `priority` (1-5), `source_system`, and `callback_url`. Anything that fails validation gets logged to a dead-letter table in Postgres with the raw payload for manual replay.

**Layer 2: Agent Orchestration**
This is where the actual work happens. I run a pool of 8 worker processes using `multiprocessing` (not threading—GIL kills CPU-bound agent work). Each worker pulls from the Redis stream with `XREADGROUP` using a consumer group named after the pipeline version. This gives me exactly-once processing semantics without Kafka's operational overhead.

Each agent is a class with a single `execute(context: AgentContext) -> AgentResult` method. The context carries the normalized payload, the correlation ID, and a `shared_state` dict that persists across agents in the same pipeline run. I serialize shared_state as JSON in Redis with a TTL of 4 hours—long enough for human-in-the-loop steps, short enough to not leak memory.

**Layer 3: Output & Callback**
Results get written to a results table (Postgres, partitioned by date) and a callback fires to the `callback_url` with a signed JWT containing the result payload. The signature uses RS256 with a rotating key pair stored in AWS Secrets Manager. Retry logic: exponential backoff starting at 2 seconds, max 5 attempts, then alert via PagerDuty.

## Concrete Tool Choices & Why

| Component | Tool | Why Not The Alternative |
|-----------|------|------------------------|
| Stream | Redis Streams | Kafka: operational burden. RabbitMQ: no consumer groups with exactly-once. |
| Workers | Python multiprocessing | Celery: adds broker dependency, harder to debug. Ray: overkill for <50 concurrent pipelines. |
| State | Redis + Postgres | Pure Redis: no durability for audit. Pure Postgres: too slow for high-throughput intermediate state. |
| Observability | OpenTelemetry + Jaeger | Datadog: cost at scale. Custom logging: invisible during incidents. |

## A Pipeline That Failed (And How I Fixed It)

Last quarter I built a pipeline for automated PR reviews. Three agents: `static_analysis`, `security_scan`, `style_check`. Each called an external API (SonarQube, Semgrep, custom linter).

The problem: `security_scan` took 45-120 seconds. The other two took 3-8 seconds. My worker pool sat blocked on the slow agent, throughput collapsed to 2 PRs/minute.

**Fix:** I split the pipeline into two stages. Stage 1 runs `static_analysis` and `style_check` in parallel (they're fast and independent). Stage 2 runs `security_scan` as a separate pipeline triggered by a Redis key expiration event—when stage 1 completes, it writes a key `security_scan:{pr_id}` with TTL 30 seconds. A dedicated consumer group picks these up. Throughput jumped to 18 PRs/minute.

The trade-off: added complexity. Now I have two pipelines to monitor, two sets of dead-letter queues, and a race condition where stage 1 might complete but the TTL key expires before the stage 2 consumer picks it up. I mitigate this with a reconciliation cron that runs every 5 minutes and re-queues orphaned PRs. It's ugly but it works.

## The One Limitation I Haven't Solved

**Shared state across pipeline restarts is brittle.**

If a worker dies mid-pipeline (OOM, segfault, host maintenance), the correlation ID and shared_state sit in Redis. On restart, a new worker picks up the stream message but the `shared_state` might be stale—another worker could have partially processed the same request before the first one died. I use optimistic locking with a `version` field in shared_state, but it only catches conflicts at write time. True distributed transactions would require a saga pattern with compensating actions, and that's a whole other layer of complexity I haven't justified yet.

For now: I accept occasional duplicate work (idempotent agents help) and manual cleanup of the reconciliation queue. It happens maybe twice a month.

## Starter Template

If you're building your first pipeline, copy this structure:

```
pipeline/
├── __init__.py
├── config.py          # Pydantic Settings, all env-driven
├── models.py          # Request, AgentContext, AgentResult, SharedState
├── stream.py          # Redis stream client, consumer group helpers
├── agents/
│   ├── __init__.py
│   ├── base.py        # Abstract Agent class with execute()
│   ├── static_analysis.py
│   └── ...
├── orchestrator.py    # Worker loop, error handling, metrics
├── callbacks.py       # JWT signing, retry logic, dead-letter
└── reconciliation.py  # Cron job for orphaned work
```

Run workers with: `python -m pipeline.orchestrator --concurrency 8 --pipeline-version v3`

Monitor: `redis-cli XINFO GROUPS pipeline:v3` shows lag per consumer. Alert if lag > 100 for 5 minutes.

---

This isn't the cleanest architecture. It's the one that pages me at 2 AM the least.
