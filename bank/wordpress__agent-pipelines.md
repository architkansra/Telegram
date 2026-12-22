# Agent pipelines

# Building Agent Pipelines That Actually Ship

I spent six months last year debugging a pipeline that worked perfectly in my notebook but fell apart the moment real users touched it. The problem wasn't the agents — it was the plumbing between them.

## What an Agent Pipeline Actually Is

An agent pipeline chains multiple LLM calls together where each step's output becomes the next step's input. Simple in theory. In practice, you're managing context windows, error propagation, latency budgets, and the particular ways each model fails.

My current production pipeline runs four stages: classify → extract → validate → format. Each stage uses a different model because I learned the hard way that one model cannot do all four well.

## The Stack I Settled On

**Classification**: `gpt-4o-mini` at temperature 0.1. Costs roughly $0.00015 per request. Handles 94% of routing decisions correctly on my test set of 2,300 samples.

**Extraction**: `claude-3.5-sonnet` with a 200k context window. I feed it full documents — contracts, invoices, emails — and pull structured JSON. Runs about $0.003 per document at current pricing.

**Validation**: A deterministic Python layer, not an LLM. Regex, schema checks, business rules. This caught 23% of extraction errors in my last audit. LLMs hallucinate; code doesn't.

**Formatting**: `gpt-4o-mini` again. Takes validated JSON and produces the final output format — HTML, Markdown, or a Notion API payload.

Total latency: 2.3 seconds median, 4.1 seconds p95. Cost per document: ~$0.004.

## The Architecture That Held Up

```
Input → Classifier → Router → Extractor → Validator → Formatter → Output
              ↓
         Error Queue (dead letter)
```

Every stage writes its input, output, and metadata to Postgres. I can replay any document through any stage independently. This saved me when the extractor started misreading tables in scanned PDFs — I patched the prompt, reprocessed 847 documents, and shipped the fix without touching the classifier or formatter.

**Key decision**: Each stage is a separate Celery task with its own retry policy. Classifier retries 3x with exponential backoff. Extractor retries 1x (it's expensive). Validator never retries — it's deterministic. Formatter retries 2x.

## Prompt Engineering That Scales

I version prompts like code. Each prompt lives in a YAML file with metadata:

```yaml
version: "2.3"
model: "claude-3.5-sonnet"
temperature: 0.0
max_tokens: 4000
test_cases: 47
last_eval_score: 0.91
```

The extractor prompt is 340 lines. It includes 12 few-shot examples covering the edge cases that broke production: handwritten annotations, multi-column tables, currency symbols in three formats, and the weird way one vendor puts totals at the top of invoices.

I evaluate prompts with a held-out test set every time I change them. If the score drops below 0.88, the PR blocks. This caught a regression where adding "be thorough" to the prompt made the model invent line items that didn't exist.

## Observability That Paid For Itself

Every pipeline run emits structured logs: stage, model, latency_ms, tokens_in, tokens_out, cost_usd, success_bool, error_type. I pipe this to ClickHouse.

Three queries I run weekly:

1. **Cost per stage** — caught the extractor using 2.3x expected tokens after a prompt change
2. **Error rate by error_type** — revealed the validator rejecting valid dates in European format (dd/mm/yyyy vs mm/dd/yyyy)
3. **Latency percentile by document_size** — showed the formatter timing out on documents over 50k tokens

## The Honest Trade-off

**This architecture requires maintaining four different model integrations.** When Anthropic deprecates an API version or OpenAI changes pricing, I touch multiple files. A single-model pipeline would be simpler to operate — but it would cost 3x more and score 0.15 lower on extraction accuracy. I chose the operational burden over the quality hit.

## What I'd Do Differently

I'd build the validator as a compiled WebAssembly module instead of Python. The cold-start penalty on serverless adds 180ms per document. Not catastrophic, but annoying at scale.

I'd also invest earlier in a proper eval framework. I built mine from pytest fixtures and it works, but adding new test cases still takes 20 minutes of manual JSON wrangling. A dedicated tool like LangSmith or Braintrust would have paid for itself in week two.

---

The pipeline processes ~12,000 documents monthly. Uptime over the last 90 days: 99.7%. The 0.3% downtime was entirely me deploying a bad prompt version on a Friday afternoon. Don't do that.
