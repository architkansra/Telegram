# AI agent workflows

# Building Reliable AI Agent Workflows: What Actually Works in Production

I spent six months last year debugging a multi-agent system that processed insurance claims. The architecture looked clean on the whiteboard: a classifier agent routed documents, an extractor pulled structured data, a validator checked completeness, and an approver made the final decision. In practice, the classifier hallucinated document types 12% of the time, the extractor missed fields on rotated PDFs, and the validator couldn't distinguish between "missing" and "zero." The approver inherited every upstream error.

Here's what I learned building agent workflows that actually hold up under load.

## The Architecture That Survives Contact With Reality

**Single-responsibility agents with explicit contracts.** Each agent does one thing and returns a structured result or a typed error. No "smart" agents that make decisions and take actions. The classifier only classifies. The extractor only extracts. If an agent needs to make a decision, that's a separate agent with its own contract.

```
ClassifierOutput = {
    document_type: Enum["claim_form", "medical_record", "police_report", "other"],
    confidence: Float,
    routing_hint: String  # for downstream debugging
}
```

Every agent validates its input against a schema before processing. If validation fails, it returns a structured error with the exact field and reason. This prevents garbage from propagating.

**Explicit state machine, not implicit chaining.** I used to wire agents together with function calls. Now I define the workflow as a state machine with explicit transitions:

```python
WORKFLOW_STATES = [
    "INGESTED",
    "CLASSIFIED", 
    "EXTRACTED",
    "VALIDATED",
    "APPROVED",
    "REJECTED",
    "ESCALATED",
    "FAILED"
]

TRANSITIONS = {
    "INGESTED": ["CLASSIFIED", "FAILED"],
    "CLASSIFIED": ["EXTRACTED", "ESCALATED", "FAILED"],
    "EXTRACTED": ["VALIDATED", "ESCALATED", "FAILED"],
    "VALIDATED": ["APPROVED", "REJECTED", "ESCALATED", "FAILED"],
}
```

Each transition is a separate, auditable step. The orchestrator (a simple loop, not an agent) enforces transitions and handles retries. This makes debugging trivial—you always know exactly where a document is and why.

## Tooling Choices That Paid Off

**Structured output enforcement.** I use `instructor` with Pydantic models for every agent call. The model either returns valid JSON matching the schema or raises a validation error. No parsing, no regex extraction, no "please return JSON" prompting.

```python
from instructor import patch
from pydantic import BaseModel, Field

class ExtractionResult(BaseModel):
    claimant_name: str = Field(min_length=1)
    claim_amount: float = Field(gt=0)
    incident_date: date
    injuries: List[str] = Field(default_factory=list)

client = patch(OpenAI())
result = client.chat.completions.create(
    model="gpt-4o",
    response_model=ExtractionResult,
    messages=[...]
)
```

**Deterministic preprocessing.** Agents fail on bad inputs. I run every document through a deterministic pipeline before any LLM sees it: OCR with Tesseract (configured for tables), PDF rotation detection, page count limits, file type verification. This cut agent errors by roughly 40% in my case.

**Observability built for agents, not requests.** Standard APM tools trace HTTP requests. I needed to trace agent decisions. I log every agent invocation with: input hash, output schema version, latency, token count, confidence score, and the exact prompt template version. When the classifier started misrouting police reports, I could diff the prompt template against the previous version and see exactly what changed.

## The Retry Strategy That Doesn't Make Things Worse

Naive retries amplify errors. If an agent hallucinates, retrying with the same prompt usually produces the same hallucination. My retry policy:

1. **First failure:** Retry once with temperature 0 (deterministic)
2. **Second failure:** Retry with a stricter prompt template (added examples, explicit negative constraints)
3. **Third failure:** Escalate to human review queue with full context

I cap total workflow latency at 30 seconds. If retries would exceed that, escalate immediately. This prevents the "retry storm" where a stuck workflow consumes capacity while users wait.

## One Honest Trade-off

**Structured outputs and explicit state machines add latency.** A simple function-call chain might complete in 2-3 seconds. My workflow averages 8-12 seconds with retries and validation. For batch processing, this is fine. For user-facing chat, it's unacceptable. I've had to build separate "fast path" workflows for interactive use cases—single agent, no validation loop, accept lower accuracy. You can't have both reliability and speed in the same pipeline.

## What I'd Do Differently Next Time

Start with the failure modes, not the happy path. List every way each agent can fail (wrong classification, missing fields, low confidence, timeout, schema violation). Design the error handling and escalation for each before writing the success logic. Most workflows I've seen optimize for the 90% case and collapse on the 10%.

Also: version your prompt templates like code. Store them in git, tag releases, and include the template version in every log entry. When behavior drifts, you'll know exactly which change caused it.
