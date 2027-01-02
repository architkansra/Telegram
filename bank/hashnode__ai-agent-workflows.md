# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a fleet of agents that worked perfectly in isolation but collapsed the moment they touched production traffic. The pattern was always the same: each agent passed its unit tests, the orchestration layer looked clean on the whiteboard, and then a real user asked something slightly off-script and the whole chain hallucinated its way into a recursive loop that burned $400 in API costs before I killed it.

Here's what I learned building workflows that survive contact with reality.

## The Architecture That Held

**Single-responsibility agents with explicit contracts.** Not "research agent" and "writing agent." Instead: `fetch_competitor_pricing`, `normalize_currency`, `calculate_margin`, `format_table`. Each agent does one deterministic thing and returns structured JSON with a schema I can validate.

```python
class PricingAgent:
    def run(self, input: PricingInput) -> PricingOutput:
        raw = self.scraper.fetch(input.competitor_urls)
        normalized = [normalize_currency(r, input.target_currency) for r in raw]
        return PricingOutput(prices=normalized, source_urls=input.competitor_urls)
```

The contract is the schema. If `normalize_currency` returns a string instead of a float, the pipeline fails fast at the validation layer—no silent corruption propagating downstream.

## Orchestration: Explicit Over Emergent

I tried LangGraph. I tried custom DAG runners. What worked: a simple state machine with three states per step—`PENDING`, `RUNNING`, `COMPLETED`, `FAILED`—and a SQLite table tracking every transition.

```sql
CREATE TABLE agent_runs (
    id TEXT PRIMARY KEY,
    workflow_id TEXT,
    agent_name TEXT,
    status TEXT,
    input_json TEXT,
    output_json TEXT,
    error TEXT,
    started_at TIMESTAMP,
    completed_at TIMESTAMP
);
```

Every agent writes its input and output to this table before returning. Debugging becomes: `SELECT * FROM agent_runs WHERE workflow_id = 'abc' AND status = 'FAILED'`. No distributed tracing infrastructure required.

**The key constraint:** agents never call other agents directly. The orchestrator reads the DAG, checks dependencies, dispatches ready agents, and writes results. Agents are pure functions with side effects logged, not hidden.

## Memory That Doesn't Leak

Long-running workflows accumulate context. My first attempt stuffed everything into the prompt window—by step 12, the planner was attending to irrelevant details from step 3 and making worse decisions.

**Solution: scoped memory with TTL.**

```python
class ScopedMemory:
    def __init__(self, redis_client, ttl_seconds=3600):
        self.redis = redis_client
        self.ttl = ttl_seconds
    
    def write(self, scope: str, key: str, value: dict):
        self.redis.hset(f"mem:{scope}", key, json.dumps(value))
        self.redis.expire(f"mem:{scope}", self.ttl)
    
    def read(self, scope: str, key: str) -> Optional[dict]:
        val = self.redis.hget(f"mem:{scope}", key)
        return json.loads(val) if val else None
```

Each workflow gets a scope (`workflow:abc123`). Agents declare what they need: `memory.read("workflow:abc123", "competitor_pricing")`. Anything older than an hour evaporates automatically. The planner only sees what's relevant to the current decision.

## Human-in-the-Loop Without the Bottleneck

Some decisions need a person. Pricing approvals, legal review, brand voice sign-off. I built a generic approval step that pauses the workflow and creates a Linear ticket with a structured payload:

```json
{
  "workflow_id": "pricing_2024_03_15_001",
  "step": "pricing_approval",
  "context": {
    "proposed_prices": [...],
    "margin_analysis": {...},
    "competitor_data": [...]
  },
  "options": ["approve", "reject", "request_changes"],
  "callback_url": "https://api.internal/workflows/resume"
}
```

The human clicks a button in Linear, the webhook hits `/resume`, and the workflow continues. No Slack pings to chase down. No context lost. The ticket *is* the audit trail.

**Trade-off:** this adds 15-45 minutes of latency per approval step. For high-volume workflows, I pre-approve within guardrails (margin > 18%, no brand term violations) and only escalate exceptions. The guardrail logic lives in a separate `policy_check` agent that runs before the approval gate.

## Testing: Replay Over Mock

Unit tests with mocked LLMs give false confidence. The failure modes are in the *interactions*—how Agent B handles Agent A's slightly malformed output, how the orchestrator retries on timeout, what happens when the scraper returns 429.

**I record golden sessions.** Run the workflow end-to-end with real APIs once, capture every input/output/error to JSONL. Then replay:

```python
def test_pricing_workflow_replay():
    with open("golden/pricing_workflow_20240315.jsonl") as f:
        sessions = [json.loads(line) for line in f]
    
    for session in sessions:
        result = orchestrator.replay(session["workflow_id"])
        assert result.final_output == session["expected_output"]
        assert result.cost_usd < session["max_cost_usd"] * 1.1  # 10% variance tolerance
```

When an agent changes, I re-record the golden session. The test suite catches regressions in *behavior*, not just output format.

## Cost Control That Doesn't Require Spreadsheets

Every agent declares its model and estimated token budget upfront:

```python
@dataclass
class AgentSpec:
    name: str
    model: str  # "gpt-4o-mini", "claude-3-haiku"
    max_input_tokens: int
    max_output_tokens: int
    estimated_cost_usd: float
```

The orchestrator sums these before execution. If the workflow exceeds $2.50, it requires explicit override. In practice, this caught a runaway summarization agent that was re-processing the same 50KB document 12 times per run—a bug that would have cost $180/day at scale.

## The Limitation I Haven't Solved

**Non-deterministic routing.** Sometimes the planner correctly chooses `fetch_competitor_pricing` → `normalize_currency` → `calculate_margin`. Other times, given identical input, it inserts a `validate_sources` step that adds 3 seconds and $0.08 with zero quality improvement. I've tried few-shot examples
