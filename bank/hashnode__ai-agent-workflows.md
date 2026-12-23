# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a customer support agent that kept hallucinating refund policies. The breakthrough wasn't a better prompt—it was restructuring how the agent accessed information. Here's what I learned building production agent workflows across three different products.

## The Architecture That Works

**Orchestrator → Specialist Agents → Tools → Memory**

Don't build one massive agent. Build a coordinator that routes to focused specialists. My current stack:

- **Orchestrator**: LangGraph (state machines beat chains for anything with loops)
- **Specialists**: Single-purpose agents—one for SQL, one for API calls, one for document retrieval
- **Tools**: Explicit function definitions with strict schemas, not "figure it out" prompts
- **Memory**: Redis for short-term (conversation context), PostgreSQL for long-term (user preferences, resolved tickets)

## Concrete Example: Order Status Agent

```
User: "Where's my order #84729?"
         │
         ▼
Orchestrator: Classifies intent → "order_status"
         │
         ▼
Specialist: OrderLookupAgent
         │
         ├── Tool: query_orders_db(order_id="84729")
         ├── Tool: query_shipping_api(tracking_number)
         └── Tool: check_recent_tickets(user_id, order_id)
         │
         ▼
Response Builder: Formats tracking + estimated delivery + any open issues
```

Each specialist has a **system prompt under 200 tokens**. The OrderLookupAgent knows: query the database first, then shipping API, then check for tickets. It never decides *whether* to check tickets—that's hardcoded in the workflow.

## The Prompt Pattern That Scales

Every specialist gets this structure:

```python
SYSTEM_PROMPT = """You are the OrderLookupAgent.
Your job: retrieve order status and shipping info.

TOOLS AVAILABLE:
1. query_orders_db(order_id: str) -> Order
2. query_shipping_api(tracking_number: str) -> ShippingStatus
3. check_recent_tickets(user_id: str, order_id: str) -> List[Ticket]

WORKFLOW:
1. ALWAYS call query_orders_db first
2. If order has tracking_number, call query_shipping_api
3. ALWAYS call check_recent_tickets last
4. Return structured JSON only

NEVER: speculate, apologize, offer refunds, contact other departments."""
```

The "NEVER" section matters more than the positive instructions. It prevents the agent from freelancing.

## Handling the Loop Problem

Agents get stuck in loops. LangGraph's `checkpointer` with a step counter solves this:

```python
from langgraph.graph import StateGraph
from langgraph.checkpoint.sqlite import SqliteSaver

builder = StateGraph(AgentState)
builder.add_node("order_lookup", order_lookup_node)
builder.add_node("respond", respond_node)

builder.add_edge("order_lookup", "respond")
builder.set_entry_point("order_lookup")

# Compile with step limit
app = builder.compile(
    checkpointer=SqliteSaver.from_conn_string("sqlite:///checkpoints.db"),
    interrupt_before=["respond"]  # Human review gate
)

# In your node:
def order_lookup_node(state: AgentState):
    if state["step_count"] > 5:
        return {"error": "Max steps exceeded", "escalate": True}
    # ... actual work
    return {"step_count": state["step_count"] + 1, ...}
```

Five steps max. Then escalate to human. This eliminated 90% of my infinite loop tickets.

## Evaluation: The Part Everyone Skips

I run a 50-case eval set before every deploy:

| Metric | Target | Current |
|--------|--------|---------|
| Correct tool selection | 95% | 94% |
| Accurate data retrieval | 98% | 97% |
| No hallucinated policies | 100% | 99.2% |
| Escalation when appropriate | 90% | 88% |

The 0.8% hallucination rate? Almost all "we offer 30-day returns" when policy is 14 days. Fixed by adding a `get_return_policy` tool the agent *must* call before mentioning returns.

## Honest Limitation

**Debugging multi-agent traces is miserable.** When the orchestrator routes to the wrong specialist, or a specialist calls tools in the wrong order, you're reading JSON logs across five services. I've spent more time in LangSmith traces than writing code. Invest in observability *first*—structured logging, correlation IDs, a dashboard that shows the full decision tree. You'll thank yourself at 2 AM.

## What I'd Do Differently

Start with a deterministic workflow (if/else routing, fixed tool sequences). Add agent reasoning *only* where the deterministic version fails. Most "agent" problems are actually workflow problems wearing a costume.
