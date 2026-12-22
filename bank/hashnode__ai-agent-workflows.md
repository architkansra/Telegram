# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Work in Production

I spent six months last year debugging why my document-processing agent would randomly hallucinate invoice totals. The fix wasn't a better prompt. It was adding a deterministic validation step that caught the errors before they reached downstream systems.

Here's what I've learned building agent workflows that run unattended for weeks.

## The Architecture That Survives Contact with Reality

Most tutorials show a single LLM call with a tool loop. Production systems need three layers:

**Orchestration layer** — handles retries, timeouts, state persistence, and human-in-the-loop checkpoints. I use Temporal for this. A 500-step invoice extraction workflow survives worker restarts because every step's output is persisted.

**Execution layer** — the actual agent logic. Each agent is a small, focused function with a clear contract: input schema, output schema, side effects documented. No "do whatever seems right" prompts.

**Validation layer** — deterministic checks that run *after* the LLM but *before* any external effect. This is where most projects fail.

## A Concrete Workflow: Invoice Extraction

Here's the actual flow I run for a client processing 2,000 invoices monthly:

```
1. PDF → text extraction (pdfplumber, 95% accuracy on their templates)
2. LLM extracts structured fields (vendor, line items, totals, dates)
3. Deterministic validation:
   - Line item sums equal subtotal ± $0.02
   - Subtotal + tax = total ± $0.02
   - Date formats parse correctly
   - Vendor exists in approved vendor table
4. If validation passes → write to PostgreSQL
5. If validation fails → queue for human review with diff highlights
6. Human reviewer corrects → re-run validation → write
7. Metrics emitted: extraction accuracy, validation failure rate, review time
```

Step 3 catches ~18% of extractions. The LLM isn't "wrong" — it's extracting what it sees, but OCR errors on smudged PDFs create math that doesn't add up. The validation layer is 50 lines of Python. No LLM needed.

## Tool Selection: What I Actually Use

| Layer | Tool | Why |
|-------|------|-----|
| Orchestration | Temporal | Durable execution, built-in retries, visibility |
| LLM calls | Instructor + Pydantic | Structured output with validation, retries built in |
| Validation | Pure Python + Great Expectations | Fast, testable, no token costs |
| Human review | Custom React dashboard + WebSocket | Tailored to their review workflow |
| Observability | Langfuse + Prometheus | Traces + metrics in one view |

I tried LangGraph. It's elegant for research prototypes. For production, I needed Temporal's guarantees around exactly-once execution and visibility into 3-week-old workflow runs.

## The Prompt Pattern That Reduces Variance

Every extraction prompt follows this structure:

```python
SYSTEM = """You are an invoice extraction specialist.
Extract ONLY fields defined in the schema.
If a field is not present, use null.
Never infer or calculate values."""
```

```python
USER = f"""Extract from this invoice text:
{invoice_text}

Schema:
- vendor_name: string | null
- invoice_number: string | null
- invoice_date: ISO date | null
- line_items: list of {{description, quantity, unit_price, total}}
- subtotal: number | null
- tax_amount: number | null
- total: number | null"""
```

Key constraints: no chain-of-thought in the output, no conversational filler, strict JSON. Instructor handles the parsing and retries. I get ~99.2% valid JSON on first try.

## Where This Breaks

**Multi-page tables split across pages.** pdfplumber loses column alignment. I've tried LayoutLMv3, pdfplumber+table-transformer, and commercial OCR. None handle "continued from previous page" reliably without template-specific logic.

My workaround: a pre-processing step that detects table continuation headers and merges pages before extraction. It's brittle. Adding a new vendor template takes ~2 hours of tuning.

**Currency ambiguity.** "1.234,56" vs "1,234.56" — the LLM guesses wrong ~3% of the time on European vendors. Validation catches it because the math fails, but it still routes to human review unnecessarily.

## Metrics I Watch

- **Extraction accuracy**: fields correct / fields attempted (target > 97%)
- **Validation catch rate**: validation failures / total extractions (currently 18%)
- **Human review time**: median minutes per invoice (target < 3 min)
- **End-to-end latency**: PDF → database (p95 < 45 seconds)
- **Cost per invoice**: ~$0.03 at current volumes

## One Honest Trade-off

I could push extraction accuracy higher with few-shot examples per vendor template. But each template adds 50-100 tokens to every call. At 2,000 invoices/month, that's ~$15-30/month *per template*. With 40+ vendors, the marginal cost exceeds the review time savings.

So I accept 18% validation failure rate. The human reviewers are fast. The math works.

---

**If you're building this:** start with the validation layer. Write the deterministic checks first. Then build the extraction to satisfy them. The LLM is the fuzzy component — constrain it with structure, not hope.
