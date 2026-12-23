# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Work in Production

I spent six months last year debugging a customer support agent that worked perfectly in testing but hallucinated refund policies the moment real users touched it. The problem wasn't the model—it was the workflow architecture. Here's what I learned building agent systems that survive contact with reality.

## The Architecture That Held Up

My production stack settled on three layers:

**Orchestration layer**: LangGraph (not LangChain's older AgentExecutor). The state machine approach means I can inspect, pause, and replay any execution. A typical support ticket flow runs 12-15 nodes before resolution.

**Tool layer**: Custom wrappers around existing APIs with strict schemas. Every tool returns typed Pydantic models, not raw JSON. The refund tool, for example, validates the order exists, checks the 30-day window, confirms the item is returnable, then calls Stripe. Four validation steps before one external call.

**Observability layer**: LangSmith for tracing, but I export to Datadog for alerting. I track token usage per workflow type, latency at each node, and—critically—human escalation rate. My target: under 8% escalation on tier-1 tickets.

## Concrete Patterns That Reduced Failures

**1. Explicit state schemas with validation**

```python
class SupportState(TypedDict):
    ticket_id: str
    customer_tier: Literal["free", "pro", "enterprise"]
    order_history: list[Order]
    proposed_resolution: Optional[Resolution]
    escalation_reason: Optional[str]
    retry_count: int
```

Every node receives and returns this exact shape. No optional fields creeping in. The `retry_count` alone caught a loop where the agent kept re-querying the knowledge base with slightly different phrasing—capped at 3 retries, then escalate.

**2. Tool result caching with TTL**

The product catalog gets queried constantly. I cache tool results in Redis with a 4-hour TTL. Reduced external API calls by 67% and cut average workflow latency from 4.2s to 1.8s. The cache key includes the tool name, parameters hash, and a version tag so I can invalidate selectively when the catalog updates.

**3. Human-in-the-loop as a first-class node**

Not an afterthought. The escalation node packages full context: conversation history, tools attempted, confidence scores, and a suggested resolution draft. My support team resolves escalated tickets in 2.3 minutes average because they're not starting from zero.

**4. Deterministic fallback chains**

For the refund tool: try Stripe API → if timeout, try idempotency key retry → if declined, check manual override table → if nothing, escalate with specific error code. Each step logs structured data. No "try/except pass" anywhere.

## Measuring What Matters

I track three metrics weekly:

| Metric | Target | Current |
|--------|--------|---------|
| End-to-end resolution rate | >85% | 87% |
| Median workflow latency | <3s | 2.1s |
| Hallucination rate (sampled) | <0.5% | 0.3% |

The hallucination rate requires manual review of 200 random conversations per week. Automated evals catch obvious format errors, but only human review catches "sounds right but wrong policy" errors.

## The Honest Trade-off

**Building this way is slower.** A new workflow type takes 2-3 days instead of 4 hours with a prompt-only approach. The state schemas, tool wrappers, tests, and observability instrumentation are real engineering work.

But: I've had zero "agent went rogue" incidents in production. Zero midnight pages. The system fails visibly and recoverably—escalation with context, not silent corruption.

If you're building a demo or internal tool with low stakes, the prompt-only approach is fine. For anything customer-facing where errors cost money or trust, invest in the architecture upfront. The debugging time you save later compounds.
