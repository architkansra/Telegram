# AI agent workflows

# A Three-Agent Workflow That Took My Research-to-Draft Time From Four Hours to Under Five Minutes

I used to block out an entire afternoon to produce one technical article. Research, outline, draft, fact-check, polish. Four hours on a good day, six on a bad one. The single-agent setups I tried first did not fix this — they just moved the bottleneck around. The workflow below did. It is a three-agent pipeline I have been running for long-form technical writing, and it is the first thing I have built with agents that I trust enough to put in front of my own name.

## Why single-agent loops stalled

My first version was one agent with a long system prompt and a set of tools: search, scrape, write. It worked for short pieces. On anything over 1,500 words it would lose the thread, repeat itself, or confidently invent a citation. The problem was not the model. It was that research, writing, and editing are different cognitive modes, and asking one context window to do all three at once produces the usual failure modes: premature drafting, shallow research, and no real self-critique.

So I split the job.

## The three agents

**1. Researcher.** Its only job is to produce a grounded brief. It has access to search, a scraper, and a notes store. Its output is a structured document: key claims, supporting quotes with URLs, open questions, and a suggested outline. It is not allowed to write prose. System prompt rule I added after the third hallucinated statistic: "Every claim must be attached to a source URL or flagged as unverified. No exceptions."

**2. Writer.** It receives only the brief. No tools, no search, no browsing. Its job is to turn the brief into a draft in my voice, following a style guide I keep as a short markdown file. Temperature low. It must flag any place where the brief is thin rather than fill gaps.

**3. Editor.** It receives the draft and the brief. It checks three things: factual alignment with the brief, clarity and structure, and voice consistency against the style guide. It returns a revised draft plus a list of changes. It is explicitly told not to add new facts.

## Wiring them together

I use a small state graph. The state object carries four fields: `brief`, `draft`, `edits`, `status`. Each agent is a node.

```
state = { brief: None, draft: None, edits: None, status: "start" }

researcher node  -> fills brief, sets status "researched"
writer node      -> fills draft, sets status "drafted"
editor node      -> fills edits + final draft, sets status "done"
```

Two details that mattered more than the architecture:

- **Hard handoffs.** The writer cannot see the researcher's tool calls, only its final brief. The editor sees both brief and draft. This containment is what stopped the writer from going back to search mid-draft.
- **A retry edge.** If the editor finds more than three factual mismatches, the run routes back to the researcher with a list of gaps instead of publishing. This loop has caught roughly one in four runs.

## What the numbers look like

Across thirty runs on technical topics I had already written by hand:

- Wall-clock time: 3-5 minutes, down from about four hours.
- Cost per run: roughly $0.15-$0.22, depending on research depth.
- Usable first drafts: 24 of 30 needed only light editing. The other 6 needed a rewrite of at least one section.
- Hallucinated facts that reached the final draft: zero that I caught. The brief-flagging rule earned its keep.

The part that surprised me was not speed. It was consistency. The editor pass removes the "I wrote this at 11pm"
