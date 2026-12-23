# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Work in Production

I've spent the last eighteen months moving AI agents from impressive demos to systems that handle real customer traffic. The gap between "it works on my machine" and "it handles 500 requests a day without hallucinating a refund policy" is wider than most tutorials suggest.

## The Architecture That Held Up

My production setup runs on three layers: a planner, a set of specialized tools, and a verification loop. The planner is a single LLM call with a structured prompt that outputs JSON — no ReAct loops, no multi-turn reasoning chains. Each tool is a deterministic function: query the database, call the payment API, fetch the shipping status. The verification loop runs a second LLM call that compares the tool outputs against the original request and flags contradictions.

This cost me about $0.003 per completed task on GPT-4o-mini. The planner prompt is 1,200 tokens. The verifier is 800. I cache planner outputs for identical requests — about 23% cache hit rate in my logs.

## Tool Design: The Part Everyone Gets Wrong

I started with eleven tools. Now I have four. The others were either too granular (separate `get_user` and `get_user_orders`) or too broad (`do_anything` with a string parameter). The four that survived:

1. **`lookup_order(order_id: str) -> Order`** — hits Postgres, returns typed Pydantic model
2. **`modify_subscription(user_id: str, action: Enum) -> Result`** — wraps Stripe, handles idempotency keys
3. **`check_inventory(sku: str) -> InventoryStatus`** — reads from Redis cache, falls back to SQL
4. **`escalate_to_human(reason: str, context: dict) -> TicketID`** — creates Linear ticket with full conversation history

Each tool has a JSON schema, a timeout (8 seconds), and a retry policy (2 retries with exponential backoff). The schemas live in a shared package so the planner and the type checker stay in sync.

## The Verification Loop That Catches the Silent Failures

The verifier prompt is surprisingly short:

```
You are verifying an agent's work. Compare the user's original request against the tool outputs and the agent's final response. Flag any:
- Factual contradictions
- Missing steps the user explicitly asked for
- Assumptions not grounded in tool output
- Policy violations (refunds > $100, data deletion, etc.)

Return JSON: {"pass": bool, "issues": string[]}
```

It catches things like the agent confirming a refund that the `modify_subscription` tool actually rejected, or promising a shipping date that `check_inventory` showed as out of stock. About 12% of completions get flagged. Most are minor — the agent used "your order" instead of the order ID — but the verifier catches the expensive mistakes.

## Where This Breaks

The planner struggles with compound requests that require conditional logic: "Cancel my subscription and if I'm within 30 days, refund the last charge." It either misses the condition or invents a tool that doesn't exist. I solve this by detecting compound requests upfront (a cheap classifier) and routing them to a hardcoded workflow instead of the planner.

That's the trade-off: flexibility for reliability. The planner handles 78% of requests. The other 22% run through explicit state machines I maintain by hand. I'd rather maintain six state machines than debug why the planner invented a `partial_refund` tool at 2 AM.

## Observability That Pays for Itself

Every request logs: planner input/output, tool calls with latency and status, verifier result, final response. I built a dashboard in Grafana that alerts when:
- Verifier failure rate exceeds 15% over 10 minutes
- Any tool p95 latency exceeds 5 seconds
- Planner output fails JSON parsing more than 3 times in a row

The JSON parsing alert fired twice last quarter. Both times it was a model version change that added markdown code fences to the output. Fixed by adding `"response_format": {"type": "json_object"}` to the API call.

## The Numbers That Matter

- **Median end-to-end latency:** 2.3 seconds
- **Cost per successful task:** $0.0034 (planner + verifier + tools)
- **Human escalation rate:** 4.2%
- **Verifier catch rate on actual bugs:** ~67% (estimated from manual review of 200 flagged cases)

The escalation rate is the number I watch closest. When it creeps above 6%, it usually means a policy change didn't get propagated to the planner prompt or a new edge case appeared in the tools.

## What I'd Do Differently

I'd start with the verifier, not the planner. The verifier forces you to define what "correct" looks like before you build the thing that tries to achieve it. Most teams build the agent first, then realize they have no way to know if it's working.

I'd also version the planner prompt like code. Mine lives in Git with semantic versioning. Every change goes through a 50-case eval set before deploy. The eval set is just JSON files: input, expected tool calls, expected verifier pass/fail. Runs in 40 seconds in CI.

The system isn't elegant. It's a planner, four tools, a verifier, six state machines, and a pile of logs. But it handles real volume with a known error rate and a clear path to debug when things go wrong. That's more than most "agent frameworks" give you out of the box.
