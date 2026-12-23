# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging agent loops that ran for hours and produced nothing but API bills. The breakthrough wasn't a new framework—it was accepting that agents need the same engineering discipline as any other production system.

## The Architecture That Works

My current stack: LangGraph for orchestration, PostgreSQL for state persistence, and a thin FastAPI layer for human-in-the-loop checkpoints. Each agent is a single Python class with one responsibility. No inheritance hierarchies, no clever metaprogramming.

```
Agent State (Postgres)
    ↓
LangGraph Node → Tool Call → Validation → Checkpoint
    ↓
Human Review (optional) → Next Node or Retry
```

The checkpoint table stores: `run_id`, `step_name`, `input_json`, `output_json`, `status`, `retry_count`. This lets me resume failed runs from any step without replaying the entire chain. Cost: ~$0.02 per 1,000 checkpoints on managed Postgres.

## Concrete Patterns

**Pattern 1: The Validator Agent**

Every tool call passes through a validator before execution. The validator is a separate LLM call with a strict schema:

```python
class ToolValidator:
    def __init__(self):
        self.schema = {
            "type": "object",
            "properties": {
                "tool_name": {"type": "string", "enum": ALLOWED_TOOLS},
                "args": {"type": "object"},
                "idempotency_key": {"type": "string"}
            },
            "required": ["tool_name", "args", "idempotency_key"]
        }
    
    def validate(self, tool_call: dict) -> ValidationResult:
        # Schema validation first—cheap, catches 80% of errors
        jsonschema.validate(tool_call, self.schema)
        
        # LLM validation for semantic errors
        prompt = f"Does this tool call make sense for the current task? {tool_call}"
        return self.llm.with_structured_output(ValidationResult).invoke(prompt)
```

The idempotency key prevents duplicate charges when a step retries. I generate it from `hash(run_id + step_name + args_json)`. Stripe, Resend, and most APIs support idempotency keys natively—use them.

**Pattern 2: Bounded Retry with Exponential Backoff**

```python
@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=30),
    retry=retry_if_exception_type((TimeoutError, RateLimitError))
)
async def call_tool_with_retry(tool, args):
    return await tool.ainvoke(args)
```

Three attempts max. After that, the workflow pauses at a human checkpoint. I've found that >3 retries almost always indicates a prompt or schema issue, not a transient failure.

**Pattern 3: Context Compression**

Agents accumulate context until they hit token limits. Every 5 steps, a summarizer agent compresses history:

```python
def compress_history(messages: List[BaseMessage], keep_last: int = 3) -> List[BaseMessage]:
    if len(messages) <= keep_last + 2:
        return messages
    
    summary_prompt = f"Summarize this conversation preserving key decisions and facts: {messages[:-keep_last]}"
    summary = llm.invoke(summary_prompt)
    
    return [SystemMessage(content=f"Previous context: {summary}")] + messages[-keep_last:]
```

This keeps 95% of runs under 32k tokens. The 5% that exceed it get flagged for manual review—usually they're stuck in a loop anyway.

## Measuring What Matters

I track three metrics per workflow type:

| Metric | Target | Alert Threshold |
|--------|--------|-----------------|
| Steps per successful run | < 15 | > 25 |
| Human intervention rate | < 10% | > 25% |
| Cost per completed task | < $0.50 | > $2.00 |

The cost metric caught a regression where a prompt change made an agent call a $0.08 embedding API 40 times per run instead of 3. Fixed in 10 minutes because the dashboard spiked.

## The Honest Limitation

**Agents cannot reliably self-correct semantic errors.** If an agent misunderstands the task and produces plausible-but-wrong output, the validator often misses it because the output *looks* valid. Human checkpoints are not optional for anything that touches user data, charges money, or sends emails.

I tried building a "critic agent" to catch this. It caught some errors but introduced false positives that required human review anyway. Net result: more latency, same human workload. Now I just put the checkpoint earlier.

## Getting Started

1. **Pick one workflow** — not "customer support," but "refund requests under $100 for digital products"
2. **Write the happy path as deterministic code first** — no LLMs, just if/else and API calls
3. **Replace the hardest decision point with an agent** — measure the delta
4. **Add checkpoints before every external side effect** — payments, emails, database writes
5. **Log everything to Postgres** — you'll thank yourself when debugging run #847

The best agent workflows are mostly boring code with a few well-placed LLM calls. The rest is observability, retry logic, and accepting that humans are part of the system.
