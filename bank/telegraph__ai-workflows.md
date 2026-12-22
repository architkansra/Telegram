# AI workflows

# The AI Workflow That Actually Ships: A Practitioner's Guide to Moving Past Prototypes

I've built three production AI systems that handle real traffic. Two failed quietly. One processes 40,000 requests a day and pays for itself. The difference wasn't model choice or prompt engineering—it was workflow discipline.

Here's what I wish someone had told me before I burned six months on clever demos that couldn't survive contact with users.

## The Trap: Optimizing the Wrong Layer

Most developers spend 80% of their time on prompts and model selection. In production, that's maybe 15% of the battle. The rest is ingestion, validation, routing, observability, and the unglamorous work of making unreliable components behave reliably.

My first system used GPT-4 for everything. Classification, extraction, generation, routing—all one big prompt chain. It worked beautifully on my test cases. Then real data arrived: malformed PDFs, mixed languages, adversarial inputs, and the occasional 14MB upload that timed out the API.

The rewrite took three weeks. The original prototype took two days. That ratio holds.

## The Workflow That Survives

### 1. Ingestion Gate (Non-Negotiable)

Every request hits a validation layer before any model sees it. I use a lightweight FastAPI service with Pydantic models that enforce:

- File type via magic bytes, not extensions
- Size limits (2MB hard cap, 500KB soft cap with warning)
- Schema validation on structured inputs
- Rate limiting per API key (100 req/min burst, 1,000/day sustained)

This rejects 23% of malformed requests before they touch a GPU. The logging alone paid for the engineering time.

### 2. Deterministic Routing

Don't ask an LLM to route. Use regex, keyword matching, or a 50KB fastText classifier. My router distinguishes 12 intent categories with 94% accuracy and 3ms latency. The LLM only sees requests it's actually good at.

Cost comparison: router costs $0.000001 per request. GPT-4 routing would cost $0.03. At 40K requests daily, that's $360/month saved for better accuracy.

### 3. Structured Extraction First

Before generation, extract. I run a fine-tuned Llama-3-8B (quantized to 4-bit, running on a single A10G) that outputs strict JSON against a Pydantic schema. Validation failures retry once with a repair prompt, then fall back to a rule-based extractor.

This handles the "creative formatting" problem: users paste tables as markdown, CSV, JSON, and prose paragraphs. The extractor normalizes all of it. The generator only ever sees clean, validated structures.

### 4. Generation with Guardrails

The generation step receives:
- Validated, normalized input
- Retrieved context (max 3 chunks, 800 tokens total)
- A system prompt with explicit output format requirements
- Temperature 0.3, top-p 0.9

Output passes through a second validation layer. Schema violations trigger one retry with an error-injection prompt ("Your previous output failed validation: missing required field 'invoice_number'. Fix this."). Second failure escalates to human review queue.

Escalation rate: 2.1%. Mostly genuinely ambiguous inputs.

### 5. Observability That Isn't Theater

I log every request with: route, model, latency, token counts, validation pass/fail, escalation flag, and a hash of the input for deduplication. No PII.

Dashboards show:
- P50/P95/P99 latency per route
- Cost per 1K requests (model + infrastructure)
- Escalation rate by category
- Validation failure patterns (weekly review catches drift)

This caught a tokenizer mismatch that was inflating costs 18% before the bill arrived.

## The Honest Trade-Off

This architecture adds ~200ms overhead per request versus a single prompt chain. For batch processing, that's negligible. For real-time chat, users feel it.

I accept this because the alternative—debugging why the LLM returned "```json\n{\n  \"error\": \"I cannot...\"" inside a JSON field—costs far more in engineering time. The 200ms is the price of sleep.

## What I'd Build Next

If I started over, I'd invest earlier in:
- A proper evaluation harness (golden dataset + automated regression testing)
- Semantic caching for repeated queries (30% of my traffic is duplicate)
- A lighter-weight fallback model for when the primary is degraded

The workflow above isn't elegant. It's a pile of guardrails around a stochastic core. But it's processed 14 million requests without a single data corruption incident. That's the metric that matters.
