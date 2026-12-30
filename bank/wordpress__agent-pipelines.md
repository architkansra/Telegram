# Agent pipelines

# Building Agent Pipelines That Don't Break at 3 AM

I've spent the last eighteen months stitching together LLM agents for a document-processing workflow that handles about 12,000 PDFs a month. The first version was a single prompt chain. It worked fine until it didn't—then debugging meant reading 4,000-token traces to figure out which step hallucinated a clause number.

What follows is the architecture I settled on after three rewrites. It's not elegant. It's reliable.

## The Shape of the Problem

Most "agent" tutorials show a single loop: plan → act → observe → repeat. That's fine for a chatbot. It falls apart when you have:

- **Deterministic steps** (OCR, regex extraction, schema validation) that shouldn't burn tokens
- **Probabilistic steps** (classification, summarization, entity resolution) that need retries with different temperatures
- **Human-in-the-loop gates** for low-confidence outputs
- **State that survives crashes** so you can resume without reprocessing

My pipeline processes mortgage documents. Each file hits six stages. Three are pure code. Three call LLMs. The whole thing runs on a Kubernetes cron job with a PostgreSQL backend.

## Stage 1: Ingestion & Normalization (Pure Code)

```
PDF → pdfplumber → raw text + table coordinates
    → Tesseract fallback for scanned pages
    → Layout-aware chunking (max 1,200 tokens, overlap 150)
    → SHA-256 hash stored for idempotency
```

**Tooling:** `pdfplumber==0.11.4`, `pytesseract==0.3.10`, custom chunker using `tiktoken` cl100k_base.

**Why not Unstructured.io or LlamaParse?** Cost. At 12K docs/month, their per-page pricing adds $400–$600. My stack costs $40 in compute. The trade-off: I maintain the OCR fallback logic myself. Scanned pages with handwritten annotations still fail ~3% of the time. I accept that.

## Stage 2: Document Classification (LLM, Single-Shot)

Prompt template (trimmed):

```
You are a document classifier for US mortgage servicing.
Categories: [NOTE, DEED_OF_TRUST, ASSIGNMENT, MODIFICATION, 
             SATISFACTION, POWER_OF_ATTORNEY, OTHER]

Return JSON only:
{"category": "...", "confidence": 0.0-1.0, "reasoning": "..."}

Document text (first 3,000 chars):
{{chunk_1}}
```

**Model:** `gpt-4o-mini` at temperature 0.1. **Cost:** ~$0.0018 per document.

**Confidence threshold:** 0.85. Below that → human review queue (Stage 6).

**Latency:** 1.2s median. I batch 50 at a time with `asyncio.Semaphore(10)` to stay under rate limits.

## Stage 3: Structured Extraction (LLM, Multi-Pass)

This is where most pipelines fail. Single-pass extraction misses fields buried in tables or split across pages.

**Pass 1 (schema-driven):** Extract every field the downstream system needs. Prompt includes a JSON Schema with `required` and `enum` constraints.

**Pass 2 (validation):** Feed the extracted JSON back with the source chunks. Ask: "Which fields are unsupported by the text? Return only the field names."

**Pass 3 (re-extraction):** Re-run Pass 1 on just the missing fields, this time with `temperature=0.3` and the full document context.

**Model:** `gpt-4o` for Pass 1, `gpt-4o-mini` for Passes 2–3.

**Token budget:** ~8,000 input / 1,500 output per document.

**Failure mode:** Pass 2 catches ~22% of hallucinated fields. Pass 3 recovers ~60% of initially missed fields. The remaining 40% go to human review.

## Stage 4: Cross-Document Resolution (Deterministic + LLM)

Mortgage packages contain related docs: a Note and its Modification, an Assignment chain. Fields must agree.

**Step 1 (deterministic):** Join on `loan_number`, `borrower_name` (fuzzy match, `rapidfuzz>0.92`), `property_address`.

**Step 2 (LLM):** For each cluster, prompt:

```
Compare these extracted fields across documents.
Flag contradictions with: field_name, doc_a_value, doc_b_value, severity (HIGH/MEDIUM/LOW).
```

**Output:** A contradiction report. HIGH severity (e.g., principal balance mismatch) blocks the pipeline. MEDIUM/LOW logs a warning.

**Cost:** Negligible—clusters average 2.3 documents.

## Stage 5: Schema Validation & Persistence (Pure Code)

```
Pydantic model (v2) validates:
  - Required fields present
  - Enum values match
  - Date formats (ISO 8601)
  - Numeric ranges (principal > 0, rate 0-30%)
  - Cross-field logic (maturity_date > origination_date)

On failure → structured error log → human review queue
On success → upsert to Postgres (loan_id, doc_id, version, payload, status)
```

**Idempotency key:** `sha256(pdf_bytes) + extraction_prompt_version`. Re-running the pipeline never creates duplicates.

## Stage 6: Human Review Queue (The Escape Hatch)

A simple internal tool (React + FastAPI) shows:
- Document preview (first 3 pages rendered)
- Extracted JSON side-by-side with source highlights
- Confidence scores per field
- "Approve / Reject / Edit" buttons

**SLA:** 4-hour median resolution. Reviewers fix ~150 documents/week. Their corrections feed a fine-tuning dataset (quarterly retrain on `gpt-4o-mini`).

## Orchestration: Temporal, Not Airflow

I started with Airflow. Two problems:
1. **No native retry-with-different-params** (needed for temperature escalation)
2. **State explosion**—each document = one DAG run. 12K runs/day choked the scheduler.

**Temporal (self-hosted, 3-node cluster)** solves both:
- Each document = one Workflow Execution
- Activities = the six stages above
- Retry policies per activity: `max_attempts=3, backoff_coefficient=2.0, non_retryable_error_types=["ValidationError"]`
- Visibility: I can query "all workflows stuck at Stage 3 > 10 min"
