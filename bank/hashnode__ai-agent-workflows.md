# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Ship

I spent six months last year debugging a document-processing pipeline that kept hallucinating invoice totals. The problem wasn't the model—it was the workflow architecture. Here's what I learned building systems that run unattended in production.

## The Architecture That Works

My production agents follow a three-layer pattern: **planner**, **executor**, **verifier**. Each layer is a separate prompt chain with its own model and temperature setting.

```
User Request → Planner (gpt-4o, temp 0.1) → Structured Plan
Structured Plan → Executor (gpt-4o-mini, temp 0) → Raw Output
Raw Output → Verifier (gpt-4o, temp 0.1) → Validated Result / Retry Signal
```

The planner emits JSON with explicit tool calls and success criteria. The executor runs tools sequentially, passing context forward. The verifier checks output against the original criteria and either approves or returns a structured retry reason.

This cost me about $0.03 per successful document at current pricing. The verifier catches roughly 12% of executor errors before they reach downstream systems.

## Concrete Tool Integration

I use a thin wrapper around function calling that enforces schemas:

```python
class ToolResult(BaseModel):
    success: bool
    data: dict | None = None
    error: str | None = None
    retryable: bool = False

def execute_tool(name: str, args: dict) -> ToolResult:
    try:
        result = TOOL_REGISTRY[name](**args)
        return ToolResult(success=True, data=result)
    except ValidationError as e:
        return ToolResult(success=False, error=str(e), retryable=False)
    except TransientError as e:
        return ToolResult(success=False, error=str(e), retryable=True)
```

Every tool returns this structure. The executor checks `retryable` before deciding whether to re-plan or escalate. Non-retryable failures (bad input, missing permissions) bubble up immediately. Retryable ones (rate limits, temporary network issues) trigger exponential backoff with a max of three attempts.

## State Management That Survives Restarts

I store workflow state in PostgreSQL with a simple schema:

```sql
CREATE TABLE workflow_runs (
    id UUID PRIMARY KEY,
    status VARCHAR(20), -- pending, running, completed, failed, retrying
    current_step INT,
    plan JSONB,
    context JSONB,      -- accumulated tool outputs
    error_history JSONB,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);
```

The `context` column accumulates every tool result. When a verifier requests a retry, the planner receives the full context plus the failure reason. This means retries don't start from scratch—they continue with accumulated knowledge.

A typical invoice extraction run touches 4-7 tools and completes in 18-45 seconds. The longest pole is usually OCR on scanned PDFs.

## The Limitation Nobody Talks About

**Context window pressure breaks multi-step agents silently.**

After 8-10 tool calls, the accumulated context plus the original plan plus the conversation history pushes against the 128k limit on gpt-4o. The model starts dropping early tool results from attention, causing it to re-request information it already fetched. I've seen this add 3-5 unnecessary tool calls per run.

My workaround: a summarization step that runs every 5 tool calls, compressing `context` into a 2k token summary while preserving critical extracted values (invoice numbers, totals, dates). It adds one extra LLM call but saves 3-5 tool calls net. The summarizer prompt is brutally specific:

> Extract only: vendor name, invoice number, date, line items (description, qty, unit_price, total), tax, grand_total. Discard everything else.

This works for my domain. It won't work for open-ended research agents where "everything else" might matter later.

## Observability That Pays For Itself

I log every workflow run to a separate analytics table with these fields:

- `total_tool_calls`
- `retry_count`
- `verifier_rejections`
- `total_latency_ms`
- `total_cost_usd`
- `final_status`

A weekly query surfaces regressions:

```sql
SELECT 
    date_trunc('week', created_at) as week,
    AVG(total_tool_calls) as avg_tools,
    AVG(retry_count) as avg_retries,
    COUNT(*) FILTER (WHERE final_status = 'failed')::float / COUNT(*) as failure_rate
FROM workflow_runs
GROUP BY 1
ORDER BY 1 DESC;
```

When `avg_tools` jumps from 5.2 to 7.8 without a corresponding feature change, something in the planner prompt drifted. This caught a regression last quarter where a model update made the planner verbose—it started emitting explanatory text instead of pure JSON, confusing the executor.

## Starting Template

If you're building your first production agent workflow, start here:

1. **Define one concrete task** with measurable success criteria (e.g., "extract 12 fields from invoices with 99% accuracy on test set of 200")
2. **Build the verifier first** — write the validation logic that determines success/failure before you write the planner
3. **Use the smallest model that passes verification** — gpt-4o-mini handles my executor layer; only the planner and verifier need gpt-4o
4. **Instrument everything** — you cannot debug what you cannot measure
5. **Plan for context compression** from day one if your workflow exceeds 5 tool calls

The workflow pattern isn't magic. It's disciplined engineering: clear contracts between stages, observable state, and a verifier that has teeth. Skip any of those and you'll be debugging hallucinated invoice totals at 2 AM.
