# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Ship

I spent six months last year debugging agent loops that refused to terminate. The pattern was always the same: an agent would call a tool, get a result, hallucinate a next step, call another tool, and spiral into a 47-step cascade that cost $12 in API calls before I killed it. Here's what I learned building workflows that finish.

## The Architecture That Works

My production agents run on a three-layer stack:

**Layer 1: Planner** — A single LLM call that receives the user goal and returns a structured plan: steps, required tools, success criteria, and a hard step limit. I use JSON Schema validation with `pydantic` to reject malformed plans before they execute.

```python
class AgentPlan(BaseModel):
    steps: List[Step]
    max_steps: int = Field(le=15)
    success_criteria: str
    rollback_strategy: str
```

**Layer 2: Executor** — Runs steps sequentially. Each step gets exactly one tool call. The executor tracks state in a SQLite database with a `runs` table (run_id, step_index, tool_name, input, output, latency_ms, status). This gives me full replay capability.

**Layer 3: Verifier** — After each step, a lightweight validator checks the output against the step's success criteria. If it fails, the executor either retries (max 2), invokes the rollback strategy, or escalates to human review.

## Tool Design Rules I Enforce

Every tool in my registry follows three constraints:

1. **Idempotency keys** — All mutating tools accept an `idempotency_key` parameter. The executor generates one per step (run_id + step_index). This prevents duplicate charges, duplicate emails, duplicate database writes.

2. **Explicit failure modes** — Tools return structured results, never raise exceptions for expected failures. `{"success": false, "error_code": "RATE_LIMITED", "retry_after_seconds": 30}` beats a 500 error every time.

3. **Deterministic outputs for testing** — Each tool has a `test_mode` flag that returns canned responses. My CI pipeline runs 200+ scenario tests against test-mode tools before any deployment.

## The Loop That Doesn't Spiral

The critical insight: **agents don't need reasoning loops. They need state machines.**

My executor implements this transition table:

| Current State | Condition | Next State |
|---------------|-----------|------------|
| PLANNING | plan_valid | EXECUTING |
| EXECUTING | step_success & steps_remaining | EXECUTING |
| EXECUTING | step_success & no_steps_remaining | COMPLETED |
| EXECUTING | step_failed & retries_remaining | EXECUTING (retry) |
| EXECUTING | step_failed & no_retries | ROLLING_BACK |
| ROLLING_BACK | rollback_complete | FAILED |
| ANY | step_limit_exceeded | FAILED |

No "let me think about what to do next" prompts. The planner decides once. The executor follows the script.

## Concrete Numbers From Production

- **Average steps per successful run**: 4.2 (median 3)
- **Step limit**: 15 (hard ceiling — catches the 0.3% of runs that would spiral)
- **Tool latency p95**: 2.3 seconds (external APIs dominate)
- **Cost per completed run**: $0.08–$0.45 depending on tool mix
- **Human escalation rate**: 1.1% (mostly ambiguous success criteria)

## The Honest Trade-off

This architecture sacrifices flexibility for reliability. My agents **cannot** handle "figure out the best approach" tasks. They execute pre-defined workflows: "reconcile these three data sources using these specific transformation rules" works. "Optimize my marketing spend" doesn't.

If you need open-ended reasoning, this isn't the pattern. But if you need 10,000 invoice reconciliations per night with zero manual intervention, this ships.

## What's In My Tool Registry

| Tool | Purpose | Avg Latency | Failure Modes |
|------|---------|-------------|---------------|
| `sql_query` | Read-only SELECT with row limit | 180ms | TIMEOUT, ROW_LIMIT_EXCEEDED |
| `http_request` | REST calls with circuit breaker | 1.2s | RATE_LIMITED, INVALID_RESPONSE |
| `send_email` | Transactional via SendGrid | 450ms | QUOTA_EXCEEDED, INVALID_ADDRESS |
| `write_sheet` | Google Sheets append | 600ms | PERMISSION_DENIED, QUOTA_EXCEEDED |
| `transform_data` | Pandas operations in sandbox | 320ms | MEMORY_LIMIT, SYNTAX_ERROR |

Each tool has a corresponding rollback: `sql_query` has none (read-only), `http_request` calls a compensating endpoint, `send_email` logs for manual follow-up, `write_sheet` deletes the appended rows.

## Debugging Workflow

When a run fails, I run:

```bash
python -m agent.replay --run-id RUN_12345 --step 3 --interactive
```

This drops me into a REPL with the exact tool inputs, outputs, and state at step 3. I can re-run the tool with modified parameters, inspect intermediate data, and test fixes against the recorded state. Reduced my mean-time-to-diagnosis from 45 minutes to 6 minutes.

## Start Small

Don't build the framework first. Pick one painful manual workflow. Hard-code the plan. Wrap each step in a function with the three tool constraints above. Add logging. Run it 50 times. *Then* extract the executor pattern.

My first agent was 200 lines of procedural Python that moved CSV data between two systems. It saved 3 hours/week. The framework grew from there.

---

*Running agents in production? I'd love to hear what failure modes you've hit. Drop a comment or reach out — I'm @practitioner_handle on most platforms.*
