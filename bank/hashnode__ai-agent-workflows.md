# AI agent workflows

# How I Build AI Agent Workflows That Don't Collapse After the Demo

The first agent workflow I shipped was a mess. It worked flawlessly in a 30-second Loom video and fell apart the moment a real user typed a sentence with a typo. That gap between demo and production is where most agent projects die, and I want to walk through the patterns that actually closed it for me.

## What an "agent workflow" means to me

I stopped using the word "agent" as a marketing term and started defining it operationally: a loop where a model reads state, decides on an action, calls a tool, observes the result, and decides again. The key difference from a single LLM call is the loop. The key difference from a script is that the model chooses the next step, not me.

That choice is also the source of most failures. When I treat the model as a deterministic function, I get burned.

## A concrete workflow: triaging support tickets

Here's a real one I run. Incoming ticket → classify intent → pull relevant account data → draft response → route to human if confidence is low → log outcome. Five steps, two tools, one human in the loop.

The tools are a Postgres query against our accounts table and a search over our docs. The model is Claude, accessed through a simple wrapper. I deliberately keep the tool count low. Every additional tool is another branch the model can misfire on.

```python
# simplified
def triage(ticket_text):
    intent = classify(ticket_text)        # LLM
    account = lookup_account(intent.email) # tool
    docs = search_docs(intent.topic)       # tool
    draft = draft_reply(ticket_text, account, docs)  # LLM
    if draft.confidence < 0.75:
        return escalate(ticket_text, draft)
    return send_draft(draft)
```

The confidence threshold of 0.75 came from logging two weeks of decisions and checking which ones I'd have approved by hand. Lower than 0.7 and I was rubber-stamping bad drafts; higher than 0.8 and nothing got through.

## The patterns that actually mattered

**Bounded loops, not open loops.** I cap iterations at 5. If the agent hasn't resolved after 5 tool calls, I escalate. Open-ended agents will spin until your token budget cries. Five is arbitrary but defensible; I've never wanted more than 3 in practice, and the buffer caught exactly two runaway cases in six months.

**Structured outputs, not prose parsing.** Every LLM step returns JSON validated against a schema. I use function calling where the provider supports it, and a regex-plus-pydantic fallback where it doesn't. Parsing free text for a field that drives a database query is how you get SQL injection or a silent None.

**Idempotent tools.** Every tool call must be safe to retry. My `lookup_account` caches by email for 60 seconds; `search_docs` is read-only; `send_draft` writes to a drafts table, not the outbox, so a duplicate call creates a duplicate draft row I can dedupe later rather than a duplicate customer email.

**Logging the full trace, not just the answer.** Each run stores the entire message history: system prompt, each model turn, each tool result, the final decision. When something goes wrong three days later, the trace is the only thing that tells me *which* step failed. Without it I was guessing.

## Failure modes I hit, in order of frequency

1. **Tool argument hallucination.** The model invents an email format or a doc ID. Fix: validate arguments before execution, return a structured error, let the loop retry once.
2. **Context drift across turns.** By turn 4, the model forgets the original ticket. Fix: re-inject the ticket text into every user turn, not just the first.
3. **Overconfident classification.** The model rates everything 0.9. Fix: force a "reasoning" field before the confidence score; it calibrates better.
4. **Silent tool failures.** A 500 from Postgres got swallowed. Fix: tools raise, the loop catches, the model sees the error string.

## The honest trade-off

The limitation I live with: these workflows are slow. A triage that a human does in 30 seconds takes 8–14 seconds of model calls plus 2 seconds of tool latency. For high-volume inbound, that latency matters and I batch differently. I don't use agents where a classifier plus a template would do the job in 200ms. The agent earns its keep only when the path through the data is genuinely ambiguous — which, in my experience, is maybe 30% of cases. The other 70% I handle with plain code and reserve the agent for the long tail.

## Where I'd start if you're building one

Pick one workflow with a clear success metric and a human reviewer who can label 50 examples. Build the loop with bounded iterations, structured outputs, and full tracing before you touch any prompt cleverness. Prompt tuning on an untraced system is debugging blind. The tracing investment paid back in the first week; nothing else came close.

If you've shipped an agent workflow, I'd be curious which failure mode hit you hardest — the tool hallucination problem is the one that surprised me most.
