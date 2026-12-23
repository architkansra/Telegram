# AI agent workflows

# How I Actually Build AI Agent Workflows That Don't Break in Production

The first agent workflow I shipped to production was a customer-support triage agent. It worked beautifully in my local tests, passed every demo, and then quietly started misclassifying tickets about billing as "general inquiries" within the first week. The reason wasn't a bad prompt. It was that I'd built it as a single monolithic chain instead of treating it like a system with boundaries, failure modes, and observability.

This is the approach I use now after that mistake.

## The Architecture I Actually Use

I stopped building agents as one big prompt. Instead, every workflow I build now has four distinct layers:

1. **Intent classifier** — small, cheap model, single job
2. **Router** — code, not AI, that decides which tool path to take
3. **Specialist agents** — one per task domain, each with its own prompt and tool set
4. **Verifier** — a separate model call that checks the output before it reaches the user

The classifier and verifier both run on Claude Haiku or GPT-4o-mini. The specialists run on Sonnet or GPT-4o. This split alone cut my token costs by roughly 60% compared to running everything through the largest model.

## A Concrete Example: Invoice Processing

Here's a real workflow I built for a client processing ~400 invoices monthly. Total budget was tight, so latency and cost both mattered.

**Step 1 — Classifier (Haiku, ~$0.001 per call):**
Takes OCR text from the invoice PDF and outputs one of: `standard_invoice`, `credit_note`, `purchase_order`, `receipt`, `unknown`.

**Step 2 — Router (Python, deterministic):**
Maps the classification to a specialist. `unknown` routes to a human review queue. No model involved. This single decision point eliminated an entire class of hallucinated routing errors I'd seen before.

**Step 3 — Specialist (Sonnet):**
Extracts vendor name, invoice number, line items, tax, total. Outputs structured JSON matching a Pydantic schema I defined in code. I use LangChain's `with_structured_output()` but honestly, native function calling from OpenAI or Anthropic works just as well and is easier to debug.

**Step 4 — Verifier (Haiku, ~$0.002 per call):**
Checks the specialist output against rules: does the sum of line items equal the total? Is the vendor name non-empty? Is the invoice date within the last 90 days? If any check fails, the invoice goes to human review.

Total cost per invoice: about $0.015. Processing time: 8-12 seconds. Human review rate dropped from 100% (manual) to roughly 12%.

## The Three Things That Actually Matter

### 1. Structured Output Over Free-Form Generation

If your agent outputs free text that you then parse with regex or string matching, you will have a bad time. Force JSON. Use schemas. Validate with Pydantic or Zod. When the model fails to conform, retry with the validation error fed back as context. This retry-with-error pattern catches roughly 80% of format failures on the second attempt.

### 2. Observability Before Optimization

I log every single agent call: input, output, model, tokens, latency, and the routing decision. I use LangSmith for this, but Phoenix by Arize works too and is open source. Without this, when something breaks at 3 AM, you're guessing. With it, you can replay the exact failing case, modify the prompt, and re-test in minutes.

### 3. Idempotency in Tool Calls

Any tool that modifies state — sending an email, creating a database record, charging a card — must be idempotent or gated behind a confirmation step. I learned this the hard way when a retry loop in my error handling fired the same "send notification" tool 47 times to the same customer in one night. Now every state-changing tool takes an idempotency key derived from the input hash.

## The Honest Limitation

Here's the trade-off nobody talks about enough: **this architecture is slower to build and harder to debug than a single-prompt agent.** A monolithic chain takes an afternoon to prototype. The layered approach takes a week. You'll write boilerplate routing code, you'll maintain schemas, you'll manage multiple prompt templates.

For a prototype or an internal tool used by 5 people, the single-prompt approach is genuinely the right choice. I still use it for things like meeting summarizers and draft email generators. But the moment the workflow touches money, customer-facing output, or compliance requirements, the layered approach isn't optional — it's the only thing that survives contact with real users.

## My Starter Checklist

When I begin a new agent project now, I go through this before writing any prompt:

- What are the failure modes, and which ones are acceptable?
- What's the human review rate I'm willing to tolerate?
- Which steps genuinely need AI, and which are just code pretending to be AI?
- How will I replay a failed run to debug it?
- What's the cost ceiling per execution?

If I can't answer the first two questions, I'm not ready to build yet. That discipline alone has saved me more hours than any framework or tool ever has.

The tools will change. The models will get faster and cheaper. But the principle of separating concerns, adding verification steps, and treating AI calls as unreliable network requests rather than deterministic functions — that part stays constant.
