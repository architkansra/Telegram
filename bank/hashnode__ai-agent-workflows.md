# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I've spent the last year moving from "cool demo" to "production system" with AI agents. The gap is wider than most tutorials suggest. Here's what I've learned building workflows that run unattended for weeks.

## The Architecture That Works

My production stack: **LangGraph** for orchestration, **PostgreSQL** for state persistence, **Redis** for the message queue, and **OpenTelemetry** for observability. I started with LangChain's higher-level abstractions but ripped them out—too much magic, too little control.

The core pattern: a supervisor agent routes to specialized workers, each with a single responsibility. My invoice processing pipeline has five agents: classifier, extractor, validator, enricher, and notifier. Each fails independently. The whole thing runs on a $40/month VPS.

## State Management Is Everything

Early versions lost context between retries. Now every agent writes to a `workflow_state` table with this schema:

```sql
CREATE TABLE workflow_state (
  run_id UUID PRIMARY KEY,
  current_step VARCHAR(50),
  payload JSONB,
  retry_count INT DEFAULT 0,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

The `payload` column carries everything—extracted fields, validation errors, API responses. Agents read the full state, mutate what they own, write back. No hidden context. Debugging a failed run means one `SELECT *` query.

## Retry Logic That Doesn't Spiral

I learned this the hard way: exponential backoff with a ceiling, plus a dead-letter queue after three failures.

```python
MAX_RETRIES = 3
BASE_DELAY = 30  # seconds

def calculate_delay(retry_count: int) -> int:
    return min(BASE_DELAY * (2 ** retry_count), 300)  # cap at 5 minutes
```

Critical: the retry count lives in the database, not memory. If the worker pod restarts mid-retry, it picks up where it left off. I also track `last_error` in the state row—saves hours when something breaks at 3 AM.

## Human-in-the-Loop Without Bottlenecks

The validator agent flags low-confidence extractions (confidence < 0.85) for review. But I don't want humans in the critical path. Solution: a separate review queue with a 4-hour SLA. The workflow pauses, writes a `review_required` flag, and a Slack bot notifies the team. If no one picks it up in 4 hours, it auto-approves with a warning flag.

Reviewers see a simple internal tool: original PDF, extracted fields highlighted, one-click approve/edit/reject. Average review time: 47 seconds. The workflow resumes automatically via webhook.

## Observability That Catches Drift

Every agent emits structured logs with `run_id`, `step`, `duration_ms`, `token_usage`, and `model_version`. I dashboard three metrics in Grafana:

1. **End-to-end latency** (p50, p95, p99)
2. **Cost per successful run** (including retries)
3. **Field-level accuracy** (sampled human eval vs. ground truth)

The accuracy metric caught model drift when gpt-4o-mini started misclassifying "net 30" vs "net 15" payment terms. Switched the classifier to a fine-tuned 4o-mini—cost went up 3x, error rate dropped from 12% to 2%. Worth it.

## The Honest Limitation

**Context window management remains manual.** My enricher agent calls three external APIs and feeds results to an LLM for synthesis. When the combined context exceeds 128k tokens (happens with 20+ page contracts), I truncate aggressively—drop the middle pages, keep first and last. This loses nuance. I've experimented with RAG and hierarchical summarization; both add latency and complexity that hasn't justified the marginal gain. For now, I accept the truncation and flag those runs for human review.

## What I'd Build Differently

If starting over: **Temporal.io** instead of custom Redis queue. The built-in replay, visibility, and exactly-once semantics would have saved two months of infrastructure work. But the current system processes ~15,000 invoices/month at $0.08 average cost. It's boring, reliable, and lets me sleep through the night. That's the goal.
