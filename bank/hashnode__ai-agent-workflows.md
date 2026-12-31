# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Ship

I spent six months last year debugging a document-processing pipeline that kept hallucinating invoice totals. The fix wasn't a better prompt—it was restructuring the workflow so no single agent carried too much context. Here's what I learned building agent systems that survive production.

## The Architecture That Works

My current stack: a planner agent, two specialist agents (extraction and validation), and a critic agent that runs before anything hits the database. Each agent has one job and a strict token budget.

**Planner** receives the raw input and outputs a JSON plan: which tools to call, in what order, with what parameters. It never sees document content—only metadata like file type, page count, and a one-sentence description.

**Extraction agent** gets the plan plus the document. It returns structured data only. No reasoning, no commentary. Temperature 0. Top-p 0.1. I enforce this with a Pydantic schema and a retry loop that re-prompts with the validation error if parsing fails.

**Validation agent** receives the extraction output plus the original document. It checks three things: numerical consistency (line items sum to total), required fields present, and no impossible values (negative quantities, future dates on invoices). It returns a pass/fail with specific failure reasons.

**Critic agent** runs last. It compares the validated output against a small set of known-good examples (I keep 50 per document type). If similarity drops below 0.85 on key fields, it flags for human review.

This four-agent chain processes about 2,000 documents a day with a 94% straight-through rate. The 6% that escalate are almost always edge cases: handwritten amendments, multi-currency invoices with missing exchange rates, or scanned pages rotated 90 degrees.

## Tooling Choices That Matter

I use LangGraph for orchestration, not because it's trendy but because its checkpointing lets me resume failed runs at the exact step that crashed. Saved me roughly 40 hours of manual replay last quarter.

For the extraction agent, I switched from GPT-4 to Claude 3.5 Sonnet after benchmarking 500 samples. Sonnet hallucinated 23% fewer numbers on dense tables. Cost per 1K tokens is roughly 40% lower too.

Validation runs on a fine-tuned Llama-3-8B hosted on a single A10G. It's fast (120ms p99), cheap ($0.0002 per call), and catches the specific errors my domain produces. I retrain monthly with the previous month's escalations—about 120 new examples each cycle.

The critic uses sentence-transformers/all-MiniLM-L6-v2 for embeddings. 384 dimensions, 22M parameters, runs on CPU. Good enough for similarity scoring without a GPU bill.

## Where This Breaks

The honest limitation: this architecture assumes documents map to a known schema. When a vendor sends a completely new invoice format—new fields, new layout, new language—the planner produces a garbage plan, extraction hallucinates, validation passes because the numbers internally consistent, and the critic sees high similarity to... nothing useful.

I've tried adding a "schema discovery" agent that proposes new fields. It works about 60% of the time and creates more work than it saves. For now, new formats mean a human writes a new extraction prompt and adds 20 examples to the critic's reference set. Takes ~2 hours per format.

If your documents are wildly heterogeneous, this pipeline isn't the answer. But for high-volume, semi-structured docs—invoices, purchase orders, shipping manifests, medical claims—it's the only thing I've found that stays maintainable past the demo phase.
