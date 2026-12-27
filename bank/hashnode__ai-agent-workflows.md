# AI agent workflows

# Building Reliable AI Agent Workflows: A Practitioner's Framework

I built my first autonomous agent workflow because I needed to reduce manual data entry across three different platforms. What started as a simple script turned into a three-stage pipeline I still rely on, and the pattern has held up because it doesn’t depend on any single vendor’s roadmap.

The core structure I settled on follows a consistent loop: **input parsing → decision logic → action execution**. Each stage runs in its own process, which means I can swap out the LLM provider or the destination API without breaking the whole chain. Here’s how I set it up, the specific tools I use, and the one trade-off I’ve learned to live with.

### The Three-Stage Pattern

1. **Input parsing** – I start by normalizing whatever comes in—a form submission, a webhook payload, a CSV row—into a single JSON schema. I validate against that schema before the data ever touches the LLM. This alone catches about 80% of malformed requests before they waste compute cycles.

2. **Decision logic** – A lightweight script (I use Python with `pydantic` for schema enforcement) checks routing rules, rate limits, and user permissions. Only if everything passes does it hand off to the LLM with a tightly constrained prompt. I keep the prompt under 300 tokens and explicitly list allowed outputs; this keeps costs predictable and reduces the chance the model drifts into an unstructured reply.

3. **Action execution** – The LLM’s output triggers a concrete step: writing to a database, posting to Slack, updating a CRM record, or kicking off a background job. I use `httpx` for synchronous calls and `asyncio` with a semaphore to cap concurrent requests at 12. If an action fails, the workflow retries once after a 2-second backoff, then logs the error to a dead-letter queue for manual review.

### Concrete Tools and Numbers That Stay Stable

- **Schema validation**: `pydantic` v2 with JSON Schema. I define required fields once and reuse the model across the whole pipeline.
- **LLM calls**: I’ve settled on a 2-second timeout per call. If the model doesn’t respond in that window, I treat it as a failure and move to the fallback path. This keeps the average end-to-end latency around 3.4 seconds for the typical use case I handle.
- **Rate limiting**: A simple token bucket in Redis caps requests at 50 per minute per agent. I’ve found that capping concurrency at 12 parallel agents prevents the “LLM thrashing” I used to see when 50+ requests hit the same model simultaneously.
- **Error handling**: Dead-letter queue size is capped at 100 entries. Anything beyond that triggers an alert, which has caught exactly two runaway loops in the last 18 months.

### The Honest Trade-Off

The main limitation I’ve accepted is that longer chains increase latency and make error propagation harder to trace. If I add a fourth or fifth stage—say, a post-processing summarizer or a cross-validation step—the total time compounds, and a single failure near the end can mask earlier issues. I keep most workflows to three decisive steps, and when a project genuinely needs more complexity, I break it into separate workflows that communicate via a shared state store instead of one long chain.

If you’re just starting out, I’d recommend prototyping the three-stage pattern first, then adding stages only when the data flow genuinely demands it. The stability comes from keeping each piece small, testable, and replaceable.
