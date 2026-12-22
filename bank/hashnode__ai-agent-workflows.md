# AI agent workflows

# Building AI Agent Workflows That Actually Work in Production

I've spent the last eighteen months moving AI agents from notebook experiments into systems that handle real traffic. The gap between "it works on my machine" and "it handles 500 requests a day without hallucinating a refund policy" is wider than most tutorials suggest.

## The Architecture That Held Up

My production setup runs on three layers:

**Orchestration layer**: LangGraph (not LangChain's older AgentExecutor). The state machine approach means I can pause, inspect, and resume workflows mid-execution. Critical when a payment API times out at step four of seven.

**Execution layer**: A pool of eight workers pulling from a Redis queue. Each worker runs a single agent instance with its own memory context. I learned the hard way that sharing a single agent instance across requests leaks context between users—cost me a week debugging why User A saw User B's order history.

**Observability layer**: LangSmith for tracing, plus custom metrics pushed to Datadog. Every agent decision logs: tool called, input tokens, output tokens, latency, success/failure. Without this, you're flying blind when the agent starts looping.

## Concrete Patterns That Survived Contact with Reality

### 1. Explicit State Schemas

```python
class OrderState(TypedDict):
    user_id: str
    order_id: Optional[str]
    items: List[LineItem]
    shipping_address: Optional[Address]
    payment_intent_id: Optional[str]
    current_step: Literal["collect_items", "validate_address", "process_payment", "confirm"]
    retry_count: int
    error: Optional[str]
```

Every workflow step receives and returns this exact schema. No loose dictionaries. The type checker catches missing fields before deployment.

### 2. Tool Contracts with Retry Logic

Each external call wraps in a standardized tool:

```python
@tool(args_schema=PaymentInput)
def charge_customer(input: PaymentInput) -> PaymentResult:
    for attempt in range(3):
        try:
            return stripe.charge(input.amount_cents, input.payment_method_id)
        except StripeError as e:
            if attempt == 2:
                raise ToolError(f"Payment failed after 3 attempts: {e}")
            sleep(2 ** attempt)  # exponential backoff
```

The agent never sees raw exceptions—only structured `ToolError` objects it can reason about.

### 3. Human-in-the-Loop Gates

High-stakes steps (refunds over $100, account deletions, shipping address changes) pause the workflow and create a review task in Linear. The agent summarizes context: "User requests refund for order #8472. Reason: 'item damaged.' Order value: $147. Policy allows refund within 30 days. Awaiting approval." A human clicks approve/deny, the workflow resumes.

This added 4 hours of development but prevented three catastrophic errors in the first month.

### 4. Memory Scoping

Each user gets a dedicated conversation buffer (last 20 turns) plus a persistent profile (preferences, order history, open tickets). The agent *cannot* access other users' buffers. Implemented via a simple wrapper:

```python
def get_user_memory(user_id: str) -> ConversationBufferMemory:
    key = f"memory:{user_id}"
    data = redis.get(key)
    return ConversationBufferMemory(messages=data) if data else ConversationBufferMemory()
```

### 5. Deterministic Fallbacks

When the agent fails to parse a tool result or exceeds token limits, it doesn't retry the same approach. It falls back to a deterministic rule-based handler. Example: if the LLM can't extract a tracking number from a messy carrier response, a regex pattern extracts it 94% of the time. The agent only handles the happy path.

## Numbers from Production

- **Average workflow latency**: 3.2 seconds (p50), 8.7 seconds (p95)
- **Token cost per completed workflow**: $0.018 average, $0.047 p95
- **Human escalation rate**: 2.3% of workflows
- **Agent loop detection triggers**: 0.8% of runs (max 5 iterations before forced exit)
- **Uptime**: 99.91% over six months (excluding scheduled maintenance)

## The Honest Trade-off

**Debugging agent reasoning is exponentially harder than debugging code.**

When a deterministic function fails, you read the stack trace. When an agent decides to call `update_shipping_address` instead of `validate_address` because the user said "change my address" in a frustrated tone, you're reading a 40-step trace trying to understand *why*. The LLM's reasoning is opaque. I've added `reasoning` fields to every tool call log, but it's post-hoc rationalization, not ground truth.

We mitigate this by:
- Constraining the agent's tool set to 12 functions max per workflow
- Writing integration tests that simulate 200 common user paths
- Keeping a "golden set" of 50 traced successful runs for regression comparison

But fundamentally, you trade debuggability for flexibility. If your workflow never changes, write it as code. Agents earn their keep only when the decision tree is too large or too fluid to hardcode.

## What I'd Build Differently

If starting over, I'd invest earlier in **eval-driven development**. Not "vibe checks"—a test suite that runs 500 synthetic conversations against the agent nightly, scoring each turn against expected tool calls and final outcomes. We built this at month eight. It caught a regression where a model update made the agent skip address validation 12% of the time. Would have caught it at month one.

---

The workflows above handle ~15,000 user requests monthly across support, billing, and order management. They're not magic. They're careful engineering around a probabilistic core. The probabilistic part is the smallest, most contained piece of the system—and that's the only way I sleep at night.
