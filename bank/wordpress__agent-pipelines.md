# Agent pipelines

# Building Agent Pipelines That Actually Ship Work

I burned through six weeks building agent pipelines that produced nothing publishable. The first version could write a thousand words in under a minute, and every single piece was unusable — confident, fluent, and wrong in ways that took longer to fix than writing from scratch. The problem wasn't the models. It was that I treated an agent pipeline like a smarter single prompt instead of what it actually is: a small production system with handoffs, failure modes, and accounting.

This is what changed after I stopped demoing and started shipping.

## What an Agent Pipeline Actually Is

A single LLM call takes a prompt and returns text. An agent pipeline chains multiple calls where each step's output becomes the next step's input, and at least one step can decide what to do next — call a tool, retry, or hand off to another specialized agent. The point isn't more tokens. The point is division of labor: a research agent that only gathers facts, a structuring agent that only outlines, a writer that only drafts from the outline, a checker that only verifies claims against sources.

Each agent gets a narrow job and a narrow context. That constraint is the entire product. Give one agent everything and you get the six-weeks-of-garbage problem again.

## The Pipeline I Run Now

I build these in plain Python with the OpenAI and Anthropic SDKs, orchestrated by a simple queue — Redis for the job list, SQLite for state. No framework. I tried LangChain early on and spent more time debugging the abstraction than the agents. A pipeline is just functions calling functions with a shared state dict.

My current content pipeline has five agents:

1. **Research agent** (Claude Sonnet). Input: a topic and a list of seed URLs I've pre-approved. Output: a JSON object with `claims` (array of {statement, source_url, quote}) and `gaps` (what couldn't be verified). It uses a web fetch tool, capped at 8 page fetches per run. Average cost: about $0.04 per run.

2. **Outline agent** (GPT-4o mini). Input: the claims JSON. Output: a heading structure with each section tagged to specific claim IDs. No prose yet. This step exists because letting the writer invent structure produced essays that buried the lede every time.

3. **Draft agent** (Claude Sonnet). Input: outline + the claims it references. Output: full draft. Prompt is strict: every factual statement must cite a claim ID inline like `[C3]`. Statements without a claim ID are flagged automatically by a regex pass.

4. **Fact-check agent** (GPT-4o). Input: draft + original claims. Output: per-claim verdict — supported, overstated, unsupported, or missing nuance. Anything not "supported" gets a rewrite instruction.

5. **Format agent** (GPT-4o mini). Input: approved draft. Output: final markdown with consistent heading levels, link insertion, and a generated meta description under 155 characters.

End to end: about 4 minutes, roughly $0.11 in API cost per finished piece.

## The Rules That Made It Work

**Cap every tool.** My research agent can fetch at most 8 pages. Without that cap it would happily fetch 40 and blow through the context window, producing a summary of summaries that lost every specific number. Constraints make agents honest.

**Make agents return structure, not prose, whenever possible.** The outline agent returns JSON. The fact-checker returns JSON. Prose is where meaning drifts; structured output is where you can actually validate. I use JSON mode with a schema and reject any response that doesn't parse. Retry once on parse failure, then fail the job rather than silently degrading.

**Give each agent a kill condition.** The draft agent must cite claim IDs. If a paragraph has zero citations, the pipeline doesn't move forward — it loops back to the outline agent with a note about which section was unsupported. This caught the single biggest failure mode I had: agents confidently filling gaps with plausible-sounding filler.

**Log the state dict at every handoff.** When something breaks at 2 AM, I need to see exactly what the research agent handed the outline agent. I store the full state after each step in SQLite with a run ID. Replay is trivial: re-run from any step with the saved input.

**Separate "decide" from "do."** The only agent that gets to make choices is the research agent picking which pages to fetch. Everything else follows a fixed sequence. The moment I let the draft agent decide whether to re-research a topic, runs started taking 40 minutes and costs quadrupled. Autonomy is expensive; I buy it only where it pays.

## The One Honest Limitation

Pipelines compound errors. A small mistake in step 1 — say, the research
