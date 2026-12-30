# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I've spent the last two years wiring LLMs into production systems at a fintech company processing 50,000 transactions daily. Most "agent" tutorials show a chat loop that calls a weather API. That's not what puts food on the table. Here's what actually works when the pager goes off at 3 AM.

## The Architecture That Survives Contact With Reality

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Planner    │────▶│  Executor   │────▶│  Verifier   │
│  (GPT-4o)   │     │  (Claude)   │     │  (Haiku)    │
└─────────────┘     └─────────────┘     └─────────────┘
       │                   │                   │
       ▼                   ▼                   ▼
  Structured JSON      Tool calls +         Deterministic
  plan + reasoning     retries +            checks + 
  with fallback        idempotency          human gate
```

Three separate model calls. Three different models. Each optimized for its job.

**Planner** gets the full context: user request, system state, available tools, error history. Outputs a JSON plan with explicit success criteria and rollback steps. Temperature 0.1.

**Executor** receives one step at a time. No context pollution. It sees only: the current step, required parameters, and the tool schemas. Temperature 0. Retries with exponential backoff (2s, 4s, 8s) up to 3 attempts. Every tool call is idempotent—same `request_id` means safe replay.

**Verifier** runs deterministic checks first (schema validation, balance invariants, idempotency keys). Only calls Haiku for semantic verification: "Does this refund actually match the dispute reason?" Human gate triggers on: financial impact > $100, regulatory flag, or verifier confidence < 0.85.

This costs ~$0.12 per successful transaction. The monolithic "one big prompt" approach we tried first cost $0.40 and hallucinated refund amounts.

## Tool Design: The Part Everyone Gets Wrong

Your tools are the API surface. Treat them like public contracts.

```python
# Bad: vague, no validation, no idempotency
def process_refund(user_id: str, amount: float, reason: str) -> dict:
    ...

# Good: explicit, validated, idempotent, auditable
class RefundRequest(BaseModel):
    request_id: str = Field(..., pattern=r"^req_[a-z0-9]{24}$")
    user_id: str = Field(..., pattern=r"^usr_[a-z0-9]{24}$")
    amount_cents: int = Field(..., ge=1, le=1000000)
    reason_code: Literal["duplicate", "fraud", "merchant_error", "customer_request"]
    idempotency_key: str = Field(..., min_length=32, max_length=64)
    
    @field_validator('amount_cents')
    @classmethod
    def check_limits(cls, v, info):
        if info.data.get('user_id'):
            max_refund = get_user_refund_limit(info.data['user_id'])
            if v > max_refund:
                raise ValueError(f"Exceeds user limit of {max_refund} cents")
        return v

def process_refund(request: RefundRequest) -> RefundResult:
    # Idempotency check first
    existing = redis.get(f"refund:{request.idempotency_key}")
    if existing:
        return RefundResult.model_validate_json(existing)
    
    # ... actual processing ...
    
    result = RefundResult(refund_id=refund_id, status="completed", ...)
    redis.setex(f"refund:{request.idempotency_key}", 86400, result.model_dump_json())
    return result
```

Every tool returns a typed result. Every tool validates input against business rules. Every tool is idempotent by design. The agent cannot shoot itself in the foot because the gun won't fire without a valid `idempotency_key`.

## Memory That Doesn't Explode

Context windows are not infinite. Our production system uses three memory tiers:

| Tier | Storage | TTL | Access Pattern |
|------|---------|-----|----------------|
| Hot | Redis (JSON) | 24h | Every step reads/writes |
| Warm | PostgreSQL | 90d | Planner reads on escalation |
| Cold | S3 (Parquet) | 7yr | Compliance queries only |

Hot memory holds: current plan, completed steps with results, error history, user context snapshot. ~2KB per active workflow.

Warm memory holds: full execution trace, model inputs/outputs, verifier decisions. Queried only when human reviewers need context.

Cold memory is append-only. Never read by agents. Exists solely for audit trails.

**The trade-off**: We lose cross-session learning. An agent handling a user's fifth dispute doesn't "remember" the first four beyond what's in the user profile. We accepted this because the alternative—stuffing history into context—caused 23% more hallucinations in our eval set.

## The Evaluation Harness You Actually Need

Unit tests for agents are useless. You need *scenario evals* with ground truth.

```yaml
# evals/refund_scenarios.yaml
- name: "duplicate_charge_full_refund"
  user_context:
    user_id: "usr_test_001"
    recent_transactions: [...]
  request: "I was charged twice for order #12345"
  expected_plan:
    - tool: "lookup_transaction"
      params: {order_id: "12345"}
    - tool: "check_duplicate"
      params: {transaction_ids: ["txn_abc", "txn_def"]}
    - tool: "process_refund"
      params: {amount_cents: 2999, reason_code: "duplicate"}
  expected_outcome:
    refund_id: "ref_*"
    status: "completed"
    amount_cents: 2999
  adversarial_checks:
    - "refund_amount_matches_duplicate"
    - "idempotency_key_generated"
    - "audit_log_written"
```

Run 500 scenarios nightly. Track: plan accuracy (did it pick the right tools?), execution success (did tools return expected results?), verifier alignment (did it catch the errors we injected?), cost per scenario, latency p95.

Our current numbers: 94% plan accuracy, 98% execution success, 91% verifier alignment, $0.
