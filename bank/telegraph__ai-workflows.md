# AI workflows

# Building AI Workflows That Actually Ship

I spent six months last year stitching together LangChain chains, custom prompts, and vector stores for a client project. The prototype worked in a notebook. Production was a different story.

## The Architecture That Held

Three components carried the weight:

**Orchestration layer**: Temporal.io. Not because it's trendy—because retries, timeouts, and visibility into stuck executions saved us during the inevitable third-party API failures. We defined each step as an activity with explicit retry policies: 3 attempts, exponential backoff starting at 2 seconds, max 30 seconds. Dead letter queues caught the rest for manual review.

**Context management**: A dedicated PostgreSQL table with `session_id`, `step_name`, `input_json`, `output_json`, `tokens_used`, `latency_ms`, `created_at`. Every workflow execution writes one row per step. Cost tracking became a `SELECT SUM(tokens_used) * 0.002` query. Debugging became "show me the last 50 rows for this session."

**Evaluation harness**: 200 golden-set inputs stored as JSONL. Each workflow change triggers a GitHub Action that runs the full set against the new code, compares outputs to expected outputs using a semantic similarity threshold (0.85 cosine on embeddings), and fails the build if regression exceeds 5%. We caught a prompt regression that would have cost $400/day in bad outputs before it hit staging.

## Concrete Patterns

**Parallel fan-out with bounded concurrency**: When a workflow needs to call an LLM 50 times for different document chunks, we use Temporal's `ActivityOptions` with `MaxConcurrentActivities: 10`. Prevents rate limit 429s and keeps memory predictable.

**Structured output enforcement**: Every LLM call uses a Pydantic model as the response schema. The prompt includes the JSON schema. We wrap the call in a validator that retries once on parse failure with a "your previous output failed validation, here's the error" message. Parse failure rate dropped from 12% to under 0.3%.

**Human-in-the-loop checkpoints**: For high-stakes steps (legal clause generation, medical summary), the workflow pauses and writes a `review_required` record. A simple internal dashboard shows pending reviews. Reviewer clicks approve/edit/reject. Workflow resumes with their input. Average review time: 4 minutes. We process ~200/day this way.

## The Trade-off

Temporal adds operational complexity. You need a cluster (we run 3 nodes on EKS), you need to understand workflow determinism constraints (no random, no `time.Now()` inside workflow code), and debugging a stuck workflow requires reading event histories. For a team of two engineers, the first month was slower than writing raw Python scripts. Month two onward, we moved faster than any script-based approach would have allowed.

## What I'd Do Differently

Start with the evaluation harness before writing a single workflow step. The golden set forces you to define what "correct" looks like upfront. We retrofitted ours after 3 weeks of vibe-based testing—wasted time and shipped two regressions we caught only because a user complained.

---

*Running this stack: ~$180/month infrastructure (Temporal on EKS, RDS Postgres, Redis), ~$2,200/month LLM costs at current volume. One on-call rotation. Zero vendor lock-in on the orchestration layer.*
