# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I've spent the last two years moving from "let's see what this prompt does" to running agent pipelines that process thousands of tasks weekly. The gap between a clever demo and a production workflow is wider than most tutorials suggest. Here's what I've learned the hard way.

## The Architecture That Stuck

After three major rewrites, my team settled on a pattern that looks boring but works: **orchestrator → specialized agents → shared memory → validation gate**.

```
User Request → Orchestrator (plans + routes) → Specialist Agents (execute) → 
Shared Context Store → Validator (accept/reject/retry) → Response
```

The orchestrator doesn't execute. It only plans and routes. This separation matters because when execution logic leaks into planning, you get circular reasoning loops that burn tokens and time.

### Concrete Stack Choices

- **Orchestration**: LangGraph (state machines beat free-form chains for debuggability)
- **Specialist agents**: Single-purpose prompts with strict JSON schemas, called via function calling
- **Context store**: Redis with TTL — 4 hours for active sessions, 30 days for audit logs
- **Validation**: Pydantic models + custom business logic validators
- **Observability**: LangSmith traces + custom metrics dashboard (latency, token cost, retry rate, success rate)

We evaluated AutoGen, CrewAI, and custom graphs. LangGraph won because state transitions are explicit — you can see exactly where a workflow stalled without guessing.

## Specialist Agent Design

Each agent does one thing. Not "research and summarize." Research. Or summarize. The prompt template is always:

```python
SYSTEM = """You are a {role}. 
Input: {input_schema}
Output: {output_schema} (strict JSON)
Constraints: {hard_constraints}
Failure mode: Return {{"error": "reason", "retryable": bool}}"""
```

Example — the **Extractor** agent:
- Input: raw HTML + CSS selectors
- Output: `{"fields": {"title": str, "price": float, "in_stock": bool}, "confidence": float}`
- Constraint: confidence < 0.7 → mark retryable
- Cost: ~$0.003 per call (GPT-4o-mini)

We version these prompts like code. `extractor_v3` handles dynamic pricing widgets that `v2` missed. Rollback is one config change.

## The Shared Context Problem

Early versions passed full conversation history between agents. Token costs exploded. Now we use a **context manifest**:

```json
{
  "session_id": "abc-123",
  "artifacts": {
    "raw_html": "s3://bucket/abc-123/raw.html",
    "extracted": "s3://bucket/abc-123/extracted.json",
    "enriched": "s3://bucket/abc-123/enriched.json"
  },
  "metadata": {
    "extractor_version": "v3",
    "extractor_confidence": 0.91,
    "enricher_latency_ms": 340
  }
}
```

Agents read only what they need from S3. The manifest stays in Redis (< 2KB). This cut inter-agent token transfer by 94%.

## Validation Gates

Every workflow ends at a validator. Not an LLM judge — deterministic code.

```python
def validate_product_extraction(result: ExtractionResult) -> ValidationResult:
    errors = []
    if result.price <= 0:
        errors.append("price must be positive")
    if result.confidence < 0.75:
        errors.append("confidence below threshold")
    if not result.in_stock and result.price > 1000:
        errors.append("high-value item marked out of stock — manual review")
    
    return ValidationResult(
        passed=len(errors) == 0,
        errors=errors,
        requires_human=len(errors) > 0 and result.price > 1000
    )
```

LLM-as-judge is too inconsistent for production. We use it only for **escalation triage** — routing failed validations to the right human queue.

## Retry Logic That Doesn't Loop Forever

```python
MAX_RETRIES = 3
BACKOFF_BASE = 2  # seconds

def execute_with_retry(agent, input_data, context):
    for attempt in range(MAX_RETRIES):
        result = agent.run(input_data, context)
        if result.success:
            return result
        if not result.retryable:
            return result  # fail fast
        
        # Exponential backoff with jitter
        sleep = BACKOFF_BASE ** attempt + random.uniform(0, 1)
        time.sleep(sleep)
        
        # Escalate context for next attempt
        context.add_retry_context(attempt, result.error)
    
    return FailureResult("max retries exceeded", context)
```

Key insight: **pass retry context to the agent**. The extractor gets told "attempt 2: previous error was 'selector mismatch on price element'." It adjusts selectors. Success rate on retry 2 jumps from 12% to 67%.

## Metrics We Actually Watch

| Metric | Target | Alert Threshold |
|--------|--------|-----------------|
| End-to-end latency (p95) | < 8s | > 15s |
| Token cost per task | < $0.08 | > $0.15 |
| First-attempt success | > 85% | < 75% |
| Human escalation rate | < 3% | > 5% |
| Validator false positive | < 1% | > 2% |

We don't track "agent accuracy" in isolation. It's meaningless without cost and latency context.

## The Honest Limitation

**Long-horizon planning still fails.** 

If a task requires more than 7-8 sequential agent steps with conditional branching, the orchestrator's plan quality degrades sharply. We've tried chain-of-thought prompting, tree-of-thought, and fine-tuned planners. None reliably handle "if step 3 returns X, do Y, else do Z, then merge results" beyond shallow depth.

Our workaround: **decompose into sub-workflows with human checkpoints**. The orchestrator plans at the milestone level (research → extract → enrich → validate), not the micro-step level. Humans approve milestone transitions for complex flows. It's not fully autonomous, but it ships.

## What's Next for Us

- **Structured output enforcement**: Moving from JSON schema prompts to guided decoding (llama.cpp / outlines) to eliminate parse failures entirely
- **Cost-aware routing**: Simple tasks → Haiku / 4o-mini; complex reasoning → Sonnet / 4o; only the hardest → Opus
- **Regression test suite
