# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a document-processing pipeline that kept hallucinating invoice totals. The fix wasn't a better model—it was adding a deterministic validation step that caught errors before they reached the database. That lesson reshaped how I design every agent workflow since.

## The Architecture That Works

Every production agent system I've built follows the same pattern: **plan → execute → validate → compensate**. Skip any step and you'll pay for it in debugging hours.

### 1. Planning with Structured Output

Don't let the model free-form its way through a task. Force JSON.

```python
from pydantic import BaseModel
from typing import List, Optional

class ExtractionPlan(BaseModel):
    document_type: str
    fields_to_extract: List[str]
    validation_rules: List[str]
    confidence_threshold: float = 0.85

plan = client.beta.chat.completions.parse(
    model="gpt-4o-2024-08-06",
    messages=[{"role": "system", "content": SYSTEM_PROMPT},
              {"role": "user", "content": document_text}],
    response_format=ExtractionPlan
)
```

The `confidence_threshold` field alone eliminated 40% of my downstream validation failures. When the model admits uncertainty, route to human review instead of guessing.

### 2. Execution with Tool Boundaries

Give agents exactly three tools. No more. My standard set:

| Tool | Purpose | Timeout |
|------|---------|---------|
| `extract_text` | OCR + layout preservation | 30s |
| `query_database` | Read-only lookups | 10s |
| `write_audit_log` | Immutable trail | 5s |

Any workflow needing more tools gets split into multiple agents. I learned this after a single agent with twelve tools spent 20 minutes in a loop calling `search_web` → `summarize` → `search_web` because it couldn't decide what "relevant" meant.

### 3. Validation That Isn't Vibes

Deterministic checks first. LLM-as-judge second. Never reverse the order.

```python
def validate_invoice(extracted: Invoice, original: bytes) -> ValidationResult:
    # Deterministic: math must close
    line_total = sum(line.amount for line in extracted.line_items)
    if abs(line_total - extracted.subtotal) > 0.02:
        return ValidationResult.fail("Line items don't match subtotal")
    
    # Deterministic: required fields present
    for field in ["vendor_name", "invoice_number", "date", "total"]:
        if not getattr(extracted, field):
            return ValidationResult.fail(f"Missing required field: {field}")
    
    # LLM judge: semantic consistency
    return llm_validate_consistency(extracted, original)
```

The deterministic layer catches 78% of errors in my logs. The LLM judge handles the rest—currency mismatches, vendor name variations, date format ambiguities.

### 4. Compensation Without Rollback

You can't "undo" an API call to Stripe or an email sent to a customer. Design for compensation instead:

```python
@dataclass
class CompensationAction:
    action_type: Literal["refund", "void", "notify", "escalate"]
    reference_id: str
    reason: str
    executed_at: datetime  # populated on execution

def compensate(failed_step: Step, context: WorkflowContext) -> List[CompensationAction]:
    actions = []
    if failed_step.name == "charge_customer":
        actions.append(CompensationAction(
            action_type="refund",
            reference_id=context.charge_id,
            reason=f"Downstream failure at {failed_step.name}"
        ))
    if failed_step.name == "send_confirmation":
        actions.append(CompensationAction(
            action_type="notify",
            reference_id=context.customer_email,
            reason="Order processing failed after confirmation sent"
        ))
    return actions
```

Every compensation action writes to an append-only log. My on-call rotation reviews that log weekly—it's caught three vendor API bugs before customers complained.

## Concrete Numbers From Production

| Metric | Before Structure | After Structure |
|--------|------------------|-----------------|
| Hallucination rate | 12% | 0.8% |
| Human escalation rate | 34% | 6% |
| Mean time to recovery | 4.2 hours | 18 minutes |
| Cost per 1k documents | $47 | $23 |

The cost drop came almost entirely from eliminating retry loops. When validation fails fast, you don't burn tokens re-processing the same bad extraction.

## The Honest Limitation

This architecture assumes **you can define "correct" upfront**. 

For creative tasks (drafting marketing copy, generating design variations, brainstorming features), the plan→execute→validate→compensate loop adds friction without value. I still use a simpler pattern there: generate → human review → iterate. No deterministic validation exists for "compelling headline."

If your task has ground truth—math, schema compliance, business rules, regulatory requirements—structure pays for itself. If it doesn't, you're building process theater.

## What I'd Build Next

A **validation rule registry** shared across teams. Currently every squad reinvents "valid email format" or "ISO 4217 currency code." A central service with versioned rules, tested against production data, would eliminate a whole class of inconsistencies.

But that's a platform problem, not an agent problem. The agent pattern above works today with the tools you already have.
