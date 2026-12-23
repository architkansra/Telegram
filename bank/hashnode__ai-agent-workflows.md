# AI agent workflows

# How I Built a Four-Agent Workflow That Ships Weekly Content Without Burning Out

I spent three months failing at content automation before I landed on a setup that actually worked. The problem wasn't the AI models. It was that I treated one agent like it could do everything, and it kept producing mushy, inconsistent output. Splitting the work across four narrowly scoped agents changed everything.

This is the exact workflow I use now.

## The Problem I Was Solving

I publish three long-form pieces a week across a newsletter, a blog, and LinkedIn. Each piece needs research, an outline, a draft, an edit pass, and a distribution snippet. Doing that manually took me roughly 14 hours a week. I wanted it under 4.

## The Four Agents

**Agent 1 — Researcher.** Takes a topic and produces a structured brief: key claims, source links, counterarguments, and a suggested angle. I constrain it to output markdown with fixed headers. No prose summaries. If a claim can't be sourced, it marks it "UNVERIFIED" in red.

**Agent 2 — Outliner.** Consumes the brief and returns a heading skeleton with one sentence per section describing the argument. I added a rule: every section must answer a specific reader question. This killed my habit of writing fluffy transitions.

**Agent 3 — Drafter.** Writes the full piece from the outline. I give it my past writing samples (about 12 articles) as style reference and explicitly tell it to match sentence length variance and paragraph rhythm, not tone adjectives. Tone adjectives like "conversational" never worked. Reference text did.

**Agent 4 — Editor.** Checks the draft against a checklist: factual claims match brief, headings promise what sections deliver, no sentence over 30 words, no repeated openers in consecutive paragraphs, CTA present. It returns a diff-style list of suggested fixes, not a rewritten draft. I make the final call.

## The Glue

I orchestrate with a simple Python script using a framework I picked for state management rather than features. The state object carries the brief, outline, draft, and edit notes through each step. Each agent's output is validated against a JSON schema before passing to the next. This single change — schema validation between steps — reduced my failure rate from roughly one in three runs to about one in twenty.

## What Made It Actually Work

Three things, in order of impact:

1. **Narrow scope per agent.** My first attempt had two agents: "writer" and "editor." The writer tried to research and draft simultaneously and quality collapsed. Four agents, each doing one job, took longer per run but produced usable output on the first pass 85% of the time.

2. **Schema validation between steps.** Agents drift. An agent told to output JSON will occasionally emit prose. Validating structure before the next step catches this immediately instead of producing cascading garbage downstream.

3. **Human-in-the-loop on the edit pass.** I tried full automation once. The Editor agent started "fixing" things that weren't broken, flattening my voice. Keeping the human as final approver preserved the output quality that makes people actually read my stuff.

## The Honest Trade-off

This setup costs me more per piece than a single-agent call. Four API calls instead of one, plus the orchestration overhead. A single piece runs about $0.40 in model costs versus $0.08 before. I accept that because the time savings — from 14 hours to roughly 3 hours a week — are worth far more than the token cost. But if your volume is low, say under two pieces a month, the complexity isn't justified. Just use one agent and edit manually.

## Setup Tips If You Try This

- Start with the Editor agent alone. It's the highest leverage piece. Most people's drafts fail on structure, not prose.
- Keep your state object boring. A plain dict with four string fields beat every fancy memory system I tried.
- Log every run. I keep inputs and outputs in a folder per piece. When something breaks, the log shows exactly which agent drifted.
- Version your prompts separately from your code. I keep them in a `prompts/` directory and treat changes like code changes, with commit messages explaining why.

## The One Thing I'd Do Differently

I waited too long to add schema validation. I spent two weeks debugging "why is the draft weird" when the real problem was the Outliner silently outputting prose instead of a structured skeleton. Validate early. Validate everything.
