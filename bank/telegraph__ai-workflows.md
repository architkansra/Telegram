# AI workflows

# Building AI Workflows That Actually Work in Production

I've spent the last two years stitching language models into real business processes. Not demos. Not prototypes. Systems that process thousands of documents a week, route support tickets, extract structured data from messy PDFs, and flag compliance issues before they reach legal review.

Most writing on this topic treats workflows as prompt chains. That's not wrong, but it's incomplete. A workflow is a prompt chain plus error handling, observability, version control, and a rollback plan. The prompt is the easiest part to change. The infrastructure around it is what determines whether you're still running it in six months.

Here's what I've learned building these systems.

---

## The Mental Model: Pipes, Not Chains

Stop thinking in chains. Think in pipes.

A chain implies linear dependency: step A feeds step B feeds step C. One failure breaks everything. A pipe implies a contract: input schema in, output schema out, side effects declared. Pipes can run in parallel. Pipes can be swapped. Pipes can be monitored independently.

My standard pipe structure:

```
Input Validator → Classifier → Specialist Model → Output Formatter → Persistence
```

Each stage is a separate deployable unit with its own prompt, its own model, its own retry logic, its own cost profile.

**Concrete example:** Invoice extraction. The classifier routes by vendor type (utility, SaaS, contractor, expense report). Each vendor type gets a specialist prompt tuned to that layout. The formatter normalizes to a canonical schema: `vendor_name`, `invoice_number`, `date`, `line_items[]`, `total`, `currency`, `tax_id`. Persistence writes to Postgres and emits a Kafka event for downstream accounting.

When the utility vendor changes their PDF layout, I update one specialist prompt. The classifier, formatter, and persistence layers don't know anything changed.

---

## Tooling That Survives Contact With Reality

### Orchestration: Temporal or Prefect

I started with LangChain's LCEL. It's fine for notebooks. In production, you need durability. If the model API times out at 3 AM, you need automatic retry with exponential backoff. If the workflow crashes halfway through, you need to resume from the failed step, not restart from the beginning. If you need to reprocess 10,000 documents from last month because a prompt bug was fixed, you need idempotency keys.

Temporal gives you all of this. The learning curve is real—expect two weeks to feel comfortable—but the operational payoff is immediate. Prefect is a lighter alternative if your team is Python-heavy and you don't need multi-language support.

**What I actually run:** Temporal Cloud (self-hosted is fine too) with a Python SDK. Each pipe stage is an Activity. The workflow definition handles retries, timeouts, and compensation logic.

### Model Gateway: LiteLLM or Portkey

Hardcoding `openai.ChatCompletion.create()` everywhere is technical debt. You will want to:
- Fall back from GPT-4o to Claude 3.5 Sonnet when OpenAI has an outage
- Route simple classification to a cheaper model (Haiku, GPT-4o-mini)
- Enforce organization-wide rate limits and budgets
- Log every request/response for debugging and eval

LiteLLM handles this with a single config file. Portkey adds a better UI and caching. Both sit between your code and the model APIs.

**My config snippet:**
```yaml
model_list:
  - model_name: classifier
    litellm_params:
      model: anthropic/claude-3-haiku-20240307
      max_tokens: 100
      temperature: 0
  - model_name: extractor
    litellm_params:
      model: openai/gpt-4o-2024-08-06
      max_tokens: 4000
      temperature: 0.1
  - model_name: fallback_extractor
    litellm_params:
      model: anthropic/claude-3-5-sonnet-20241022
      max_tokens: 4000
      temperature: 0.1
```

The workflow code references `classifier`, `extractor`, `fallback_extractor`—never raw model names.

### Observability: Langfuse or Helicone

You cannot debug what you cannot see. Langfuse captures traces, spans, token counts, costs, user feedback, and eval scores in one place. It integrates with Temporal via a custom propagator so a single workflow execution appears as one trace across all pipe stages.

**What I track per execution:**
- Total latency (p50, p95, p99)
- Token usage by model and stage
- Cost in USD
- Structured output validation pass/fail
- Human feedback (thumbs up/down on results)
- Eval scores against golden set

Alerting: PagerDuty fires when p95 latency exceeds 30 seconds or when validation failure rate exceeds 2% over a 15-minute window.

### Evaluation: Custom Harness + Braintrust

Unit tests for prompts don't exist. You need evals. I maintain a golden set of 500 representative inputs per workflow with expected outputs. Every prompt change runs against this set before merging.

**Eval criteria per stage:**
- Classifier: accuracy, confusion matrix
- Extractor: field-level F1, exact match on critical fields (invoice_number, total)
- Formatter: schema validation pass rate
- End-to-end: business metric (e.g., "invoices requiring manual review" < 5%)

Braintrust runs these evals in CI and comments on PRs with score deltas. If critical field F1 drops > 1%, the build fails.

**Honest limitation:** Evals measure known cases. They miss novel failure modes. I still do manual error analysis on a random 50 samples weekly. Automation catches regressions; humans catch new failure classes.

---

## Prompt Engineering as Software Engineering

### Version Control Everything

Prompts live in the repo alongside code. Not in a database. Not in a SaaS dashboard. In `prompts/extractor/v2/invoice.md` with a corresponding `prompts/extractor/v2/invoice.test.yaml` for eval cases.

**Directory structure:**
```
prompts/
  classifier/
    v1/
      prompt.md
      test.yaml
    v2/
      prompt.md
      test.yaml
  extractor/
    utility/
      v1/
        prompt.md
        test.yaml
    saas/
      v1/
        prompt.md
        test.yaml
```

Deployment: CI runs evals on changed prompts. If passes, a Git
