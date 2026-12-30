# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Work in Production

I've spent the last eighteen months moving AI agents from impressive demos to systems that handle real customer traffic. The gap between "it works on my machine" and "it handles 10,000 requests a day without hallucinating a refund policy" is wider than most tutorials suggest.

## The Architecture That Survived Contact With Reality

My production agents run on a three-layer pattern I arrived at after burning through three previous architectures.

**Layer 1: Deterministic Orchestration**
LangGraph (not LangChain's older executor) manages the control flow. Every agent state transition is explicit: `RETRIEVE → VALIDATE → EXECUTE → CONFIRM`. No hidden loops. No "let the LLM decide what to do next" ambiguity. The graph compiles to a state machine I can visualize, debug, and unit test.

**Layer 2: Specialized Micro-Agents**
Each node in the graph is a focused agent with a single responsibility and a strict output schema. My order-status agent only returns `OrderStatusResponse` objects—never free text. My refund-policy agent only returns `PolicyDecision` enums. I enforce this with Pydantic models and a custom output parser that rejects anything not matching the schema, then retries once with a correction prompt.

**Layer 3: Tool Contracts With Idempotency Keys**
Every external call (Stripe, Shopify, internal APIs) goes through a wrapper that generates idempotency keys from the conversation ID and step number. If the agent crashes mid-refund and restarts, the wrapper sees the key already exists and returns the cached result instead of charging twice. This saved me during a Kubernetes pod OOM kill storm last quarter.

## Concrete Numbers From My Logs

- **94.2% first-pass success rate** on structured output parsing (up from 67% with raw prompting)
- **2.3 second median latency** end-to-end for a five-step workflow (P95: 4.1s)
- **$0.0034 average cost per resolved conversation** using GPT-4o-mini for routing and GPT-4o only for the final response synthesis
- **Zero double-charge incidents** in six months since adding idempotency wrappers

## The Prompt Pattern That Reduced Hallucinations 80%

Every micro-agent uses this system prompt template:

```
You are a [SPECIFIC_ROLE]. You receive [INPUT_SCHEMA] and must return ONLY [OUTPUT_SCHEMA].

Rules:
1. If information is missing, return MISSING_FIELD error with the field name.
2. If input contradicts policy, return POLICY_VIOLATION with the rule reference.
3. Never infer, assume, or create information not in the input.
4. Output must validate against the provided JSON schema.
```

I store these prompts as versioned files in the repo, not in the database. When I need to change behavior, I open a PR, run the eval suite (200 golden cases), and deploy. No prompt engineering in production.

## Evaluation: The Part Most People Skip

I run three eval layers on every change:

1. **Schema validation** — automated, runs in CI, fails build on any parsing error
2. **Golden set accuracy** — 200 representative conversations with expected outputs, measured by exact-match on structured fields
3. **Adversarial suite** — 50 hand-crafted edge cases: conflicting policies, missing data, malicious injection attempts, ambiguous pronouns

A change merges only if golden set accuracy stays ≥ 92% and adversarial passes 100%.

## The Honest Trade-Off

This architecture adds **~40% more boilerplate** than a simple ReAct loop. You write more code: schemas, wrappers, graph definitions, eval harnesses. For a prototype or internal tool, it's overkill. I'd use a simpler pattern there.

But for customer-facing workflows where errors cost money or trust, the boilerplate pays for itself in debuggability. When something breaks at 2 AM, I open the LangGraph Studio trace, see exactly which node failed and why, fix the schema or prompt, run evals, and deploy. No guessing what the LLM "meant to do."

## What I'd Build Next

If I started over, I'd invest earlier in **streaming structured outputs**. Currently I wait for each micro-agent to finish before passing to the next. Streaming partial validated objects would cut perceived latency in half for multi-step flows. The tooling (Pydantic partial validation, LangGraph streaming) exists now—it just needs wiring.

---

*Running this in production? I've open-sourced the idempotency wrapper and eval harness at github.com/yourhandle/agent-workflows-core. Issues and PRs welcome.*
