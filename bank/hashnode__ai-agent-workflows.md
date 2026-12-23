# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a customer-support agent that worked perfectly in testing but hallucinated refund policies in production. The problem wasn't the model—it was the workflow architecture. Here's what I learned building systems that survive contact with real users.

## The Architecture That Held Up

My production stack settled on three layers:

**Orchestration**: LangGraph (not LangChain's older executor). The state machine approach means I can pause, inspect, and resume executions mid-flight. Critical when a human needs to approve a refund over $500.

**Memory**: Redis for short-term conversation state (TTL: 4 hours), PostgreSQL with pgvector for long-term user preferences and resolution history. Embedding dimension: 1536 (text-embedding-3-small). Cost per 1M tokens: $0.02.

**Tools**: Each capability is a separate FastAPI service with OpenAPI specs. The agent discovers tools at runtime via a registry. Adding "check inventory" meant deploying one 200-line service and registering it—zero changes to the core agent loop.

## The Prompt Pattern That Reduced Hallucinations 87%

I stopped writing monolithic system prompts. Instead, each workflow stage gets a focused prompt with explicit constraints:

```python
STAGE_PROMPTS = {
    "triage": """
    Classify the user's intent into exactly one category:
    - billing_question
    - technical_issue
    - account_change
    - refund_request
    - other
    
    Output ONLY the category name. No explanation.
    """,
    "refund_eligibility": """
    You have access to: order_id, purchase_date, item_category, return_window_days.
    
    Rules:
    - Electronics: 30 days
    - Clothing: 60 days
    - Final sale items: never eligible
    - Digital goods: never eligible
    
    If eligible, output: {"eligible": true, "reason": "..."}
    If not eligible, output: {"eligible": false, "reason": "..."}
    No other output format accepted.
    """
}
```

The key: **structured output validation at every stage**. I use Pydantic models with `strict=True`. If the model drifts, the workflow halts and routes to human review. My escalation rate dropped from 23% to 3.1%.

## Human-in-the-Loop Without the Bottleneck

I built a Slack integration that posts approval requests with context:

```
🤖 Agent needs approval
User: sarah.chen@company.com
Action: Refund $1,200 (order #847291)
Policy check: Outside 30-day window, but user reports defective hardware
Suggested: Approve as goodwill exception
[Approve] [Deny] [Request more info]
```

The agent *waits* at a LangGraph interrupt node. Median human response: 4 minutes. I track this in Datadog—if approval takes >15 minutes, the workflow auto-escalates to a senior agent with full context.

## Evaluation That Catches Regressions

I maintain a golden dataset of 347 real conversations (anonymized, PII stripped). Every deploy runs through:

1. **Exact match** on final resolution category (target: >95%)
2. **Semantic similarity** on response quality vs. human baseline (target: >0.85 cosine)
3. **Tool call accuracy**—did it call the right APIs with right params? (target: 100%)
4. **Latency** p95 < 3 seconds end-to-end

The dataset grows by ~20 conversations per month from production sampling. I *never* evaluate on synthetic data—it misses the weird phrasing real users bring.

## The Honest Trade-off

**Latency**. A five-stage workflow with two human checkpoints averages 2.8 seconds *without* human wait time. Add a human approval and you're at minutes. I've optimized by running independent stages in parallel (triage + sentiment analysis + account lookup simultaneously), but the fundamental constraint remains: **reliability requires checkpoints, and checkpoints cost time**.

For high-volume, low-stakes tasks (password resets, order tracking), I use a single-shot prompt with no workflow. The architecture earns its keep on complex, multi-step resolutions where errors are expensive.

---

**If you're starting**: Build the evaluation harness *first*. Write 50 golden cases by hand. Only then write the agent. You'll thank me when you catch your first regression before it hits users.
