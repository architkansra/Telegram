# AI agent workflows

# How I Built a 4-Stage AI Agent Workflow That Actually Ships Work

I spent three weeks last year trying to get an AI agent to autonomously handle client research reports. The first version hallucinated sources, missed half the deliverables, and confidently handed me garbage. After rebuilding it into a four-stage pipeline with explicit checkpoints, it now produces usable first drafts about 85% of the time. Here's the architecture.

## Why Single-Agent Loops Fail

The naive approach is one agent with a system prompt and a tool list. You tell it "research this topic and write a report," and it spirals. It searches once, reads two articles, then writes 2,000 words of confident nonsense.

The problem isn't the model. It's the lack of structure. A human researcher doesn't do everything in one mental step either. They scope, they gather, they synthesize, they draft. So I built the workflow to mirror that.

## The Four Stages

**Stage 1: Scoping agent.** This agent takes the raw request and produces a structured brief. It outputs a JSON object with three fields: `research_questions` (list of 3-5 specific questions), `source_types` (what kinds of sources to prioritize), and `deliverable_format` (length, sections, tone). I constrain it to output valid JSON with a schema enforced through function calling. If the JSON doesn't parse, the workflow halts rather than continuing with garbage.

**Stage 2: Research agent.** This agent receives only the scoping output, never the original prompt. It has access to two tools: a web search API and a page fetcher. The critical detail is that I set a hard token budget of 4,000 tokens per search result summary. Without that cap, the agent would pull entire articles and burn through context. It produces a `research_notes` object with each claim linked to a source URL.

**Stage 3: Synthesis agent.** This one takes the research notes and the original brief, and produces a structured outline with evidence assignments. Each outline section references specific research notes by index. This is the step that killed hallucinations. When the drafting agent has explicit evidence assignments, it can't wander off into invented facts.

**Stage 4: Drafting agent.** Takes the outline plus evidence references, writes the actual document. I give it a 3,000-token target and instruct it to cite sources inline using bracketed numbers.

## The Checkpoint Between Each Stage

Between every stage, I run a validation function. Not another agent, a plain function. Stage 1 output must have at least 3 research questions. Stage 2 output must have at least 5 source URLs. Stage 3 must reference at least 60% of available research notes. Stage 4 must include at least half the planned citations.

If any checkpoint fails, the workflow stops and returns an error with the stage number and what failed. No silent failures. No partial output that looks complete.

## The Honest Limitation

This system requires roughly 6x the token cost of a single-agent approach. A report that cost me $0.12 with one agent costs about $0.75 with the pipeline. For high-stakes client deliverables, that's trivial. For bulk content generation where quality tolerance is lower, the math doesn't work. I still use the single-agent approach for internal drafts and brainstorming where errors are cheap.

## What I'd Do Differently

I'd add a fifth stage for fact-checking earlier. I added it later as an optional post-processing step, and it catches about 12% of remaining issues. Building it in from the start would have saved me a rewrite.

The architecture isn't clever. It's just sequential decomposition with validation gates. That's the whole insight.
