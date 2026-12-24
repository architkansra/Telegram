# AI agent workflows

# A Practical AI Agent Workflow I Actually Trust

I build agent systems for repetitive knowledge work, and the pattern that survived real use is not the cleverest one. It is the one with strict boundaries. My most reliable workflow turns a single content brief into a reviewed outline, and it does that by treating the agent like an unreliable employee with a very clear job description.

## The Core Problem I Kept Hitting

My early agents failed in boring ways. They would call tools in the wrong order, repeat the same search, invent a fact, then confidently write a final answer around it. The model was not the main problem. The workflow was.

I fixed most of that by adding four constraints:

- One outcome per run
- A fixed tool list
- A written state object
- A human approval gate before anything is published

## The Workflow I Use

Here is the exact shape of a run for a research-and-outline agent.

### 1. Define one outcome

The run has one sentence for success:

> Produce a 7-section article outline for one target query, with sources, gaps, and a suggested title.

No "research and write and publish and promote." One outcome. If the task grows, I split it into another run.

### 2. Give the agent a small toolbox

I limit the agent to these tools:

- `search_web(query)` for candidate pages
- `fetch_page(url)` for full text
- `extract_headings(text)` for structure
- `save_note(key, value)` for memory inside the run
- `finish(outline)` to end the run

Five tools is my usual ceiling. Past seven, tool selection gets sloppy. The tool descriptions are written like API docs, not like marketing copy.

### 3. Use a state object, not vibes

I keep state in a simple structure. In Python, that looks like this:

```python
class RunState(BaseModel):
    query: str
    candidate_urls: list[str] = []
    fetched_pages: dict[str, str] = {}
    headings: list[str] = []
    sources: list[dict] = []
    outline: str = ""
    errors: list[str] = []
```

The agent must update state through tools, not through hidden reasoning. If a value is not in state, it does not exist for the next step.

### 4. Cap the run

I set hard limits:

- Maximum 8 tool calls
- Maximum 90 seconds wall-clock time
- Maximum 2 retries for a failed fetch
- Maximum 5 source pages

These numbers are not magic. They are guardrails that stop runaway loops. If the agent hits the cap, it stops and returns a partial result with an error note.

### 5. Validate before finishing

Before `finish()` is accepted, I run checks:

- At least 3 unique domains in `sources`
- Outline has exactly 7 sections
- Each section has 2 to 4 bullet points
- No source URL is duplicated
- Every factual claim in the outline links to a source index

If validation fails, the agent gets one repair attempt. If it fails again, the run ends with `status: needs_review`.

### 6. Add a human gate

Nothing is published from the agent directly. The final output is a markdown file with three parts:

1. Proposed outline
2. Source list
3. Agent notes, including errors and low-confidence areas

I review that file in 5 to 10 minutes. The agent does the gathering. I make the judgment call.

## A Concrete Run

Here is what a normal run looks like for the query "how to build a habit tracker."

1. Agent calls `search_web("habit tracker system")`.
2. It saves 6 candidate URLs.
3. It fetches 5 pages.
4. It extracts headings from each page.
5. It deduplicates similar headings.
6. It notices that most guides skip "failure recovery."
7. It builds a 7-section outline and includes that missing section.
8. Validation passes.
9. Output lands in `runs/habit-tracker-outline.md`.

The useful part is not the outline itself. It is the gap detection. A human reading five pages might miss that pattern. The agent, forced to compare headings, tends to find it.

## Logging and Replay

Every tool call is written to SQLite with:

- timestamp
- tool name
- input
- output summary
- run ID

When a run behaves strangely, I replay it by feeding the same inputs back through the tool layer. That usually reveals whether the problem was model reasoning, bad tool output, or a vague instruction.

I also store the final state as JSON. If a run fails halfway, I can restart from the last valid state instead of starting over.

## The Honest Limitation

This workflow still cannot be trusted with niche facts. If the topic is medical, legal, financial, or highly specialized, the agent can assemble plausible-sounding structure around weak sources.
