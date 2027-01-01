# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a document processing pipeline that kept hallucinating invoice numbers. The fix wasn't a better prompt—it was restructuring how the agents talked to each other.

Here's what I learned building production agent systems.

## The Architecture That Works

**Three layers, no more.**

```
┌─────────────────────────────────────┐
│         Orchestration Layer         │  (decides what runs when)
├─────────────────────────────────────┤
│           Agent Layer               │  (specialized workers)
├─────────────────────────────────────┤
│           Tool Layer                │  (deterministic functions)
└─────────────────────────────────────┘
```

The orchestration layer is just a state machine. I use **LangGraph** for this—it handles cycles, retries, and human-in-the-loop checkpoints without fighting me. The agent layer contains 3-5 specialized agents max. More than that and debugging becomes nightmare fuel. The tool layer is pure Python functions with type hints and unit tests. No LLM calls there.

## Concrete Agent Definitions

My invoice pipeline uses four agents:

| Agent | Responsibility | Tools | Failure Mode |
|-------|---------------|-------|--------------|
| Classifier | Routes document type | `pdfplumber`, regex patterns | Misroutes 2% of weird layouts |
| Extractor | Pulls structured fields | `pytesseract` + custom prompts | Misses handwritten totals |
| Validator | Cross-checks math | Python `decimal` arithmetic | Can't fix source errors |
| Formatter | Outputs JSON/CSV | `pydantic` models | Schema drift upstream |

Each agent gets a **single system prompt under 500 tokens**. The extractor prompt is 347 tokens. I counted. Longer prompts don't improve accuracy—they just make debugging harder when something breaks.

## The Handoff Protocol

Agents don't chat. They pass **validated Pydantic models**.

```python
class ExtractedInvoice(BaseModel):
    vendor_name: str
    invoice_number: str
    line_items: list[LineItem]
    subtotal: Decimal
    tax: Decimal
    total: Decimal
    confidence: float  # 0.0-1.0, set by extractor
```

The validator receives this, runs deterministic checks (does subtotal + tax == total?), and either passes a `ValidatedInvoice` downstream or returns a `ValidationError` with specific field paths. The orchestrator routes errors back to the extractor with the error context—max two retries before escalating to human review.

This eliminated the "agent argues with itself" loops I saw with free-form JSON passing.

## Tool Design Rules

Every tool in the tool layer follows three rules:

1. **Pure function** — same input, same output, no side effects
2. **Typed signature** — `def extract_tables(pdf_bytes: bytes) -> list[Table]`
3. **Under 100 lines** — if it's longer, it's two tools

My OCR wrapper is 47 lines. The table normalizer is 83. The currency parser is 31. Each has ≥90% test coverage with real production samples, not synthetic data.

## Observability That Catches Things

I log **four metrics per agent run**:

- `latency_ms` (p50, p95, p99)
- `token_count` (input + output)
- `confidence_score` (from the agent's self-assessment)
- `error_type` (enum: `VALIDATION`, `PARSING`, `TIMEOUT`, `UNKNOWN`)

A daily cron job alerts me when any agent's p95 latency exceeds 2x its 7-day baseline or when confidence drops below 0.72 on >5% of runs. That 0.72 threshold came from analyzing 3 months of human-reviewed cases—below that, human correction rate jumps from 12% to 67%.

## The Honest Limitation

**This architecture fails on genuinely novel document types.**

When a vendor sends a completely new invoice layout—different table structure, weird column ordering, handwritten annotations—the extractor confidence tanks and the validator rejects everything. The system correctly escalates to human review, but then a human has to write new regex patterns or few-shot examples. I don't have a good automated way to handle *structural* novelty, only *content* variation within known structures.

If your documents follow consistent templates, this works reliably. If every document is a snowflake, you'll spend more time maintaining the tool layer than the agents save you.

## What I'd Build Next

A **layout clustering step** before classification. Group incoming documents by visual structure (using perceptual hashing on rendered pages), then route each cluster to a specialist extractor trained on that layout. New clusters auto-flag for human labeling. That would push the "novel structure" problem from runtime to a manageable labeling queue.

But that's a v2 problem. The current system processes ~12,000 documents/month with 94% straight-through rate. Good enough to ship.
