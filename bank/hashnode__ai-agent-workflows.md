# AI agent workflows

# Building a 4-Agent Research Workflow That Actually Ships

I run a small content pipeline, and the single biggest change in output quality came from stopping the one-big-prompt approach and splitting the work across four specialized agents with a shared state. This is the exact workflow I use, the tools, the numbers, and the one trade-off that still bugs me.

## The shape of the workflow

Four agents, one shared state object, one retry loop:

1. **Planner** — turns a topic into 3 to 5 sub-questions.
2. **Researcher** — answers each sub-question with cited sources.
3. **Writer** — drafts from the research bundle only, never from parametric memory.
4. **Critic** — verifies every claim against the sources; routes failures back to the Researcher.

The state is a single JSON document passed between nodes: topic, sub-questions, research bundle, draft, critique notes, retry count. Keeping it explicit is what makes debugging possible.

## Tools I actually use

- **LangGraph** for the state machine and conditional edges.
- **OpenAI GPT-4o** for Planner, Writer, and Critic; **GPT-4o-mini** for the Researcher's extraction step.
- **Tavily** for search, capped at 5 results per sub-question.
- **Firecrawl** for scraping the top 2 results per sub-question.
- **SQLite** for checkpointing state between runs, so a failed run resumes instead of restarting.

## Step-by-step

### 1. Planner: 3 to 5 sub-questions, no more

The Planner prompt is short: given the topic, produce 3 to 5 sub-questions a careful reader would want answered, each self-contained. I cap at 5 because beyond that the Researcher's cost and latency grow linearly while quality plateaus. Output is a JSON array of strings.

### 2. Researcher: search, scrape, extract

For each sub-question:

- Run Tavily with `search_depth: advanced`, max 5 results.
- Scrape the top 2 URLs with Firecrawl.
- Pass the raw text to GPT-4o-mini with an extraction prompt: return 4 to 8 bullet facts, each with the source URL and a one-line quote or paraphrase.

The Researcher never writes prose. Its only job is structured facts with provenance. This single constraint eliminated most hallucinations in my pipeline.

### 3. Writer: draft from the bundle only

The Writer receives the topic plus the full research bundle and must cite every factual claim with a source URL inline. Target length is 900 to 1,300 words. I instruct it to skip any sub-question with fewer than 2 solid sources rather than pad with filler.

### 4. Critic: verify, then either approve or retry

The Critic checks each claim in the draft against the research bundle. For unsupported claims it emits a list of "fixes" pointing at specific sentences. If fixes exist, the run loops back to the Researcher with the fix list (max 2 retries). After 2 retries the run ships with the Critic's notes appended as a disclaimer block.

## A concrete run

Topic: "how to choose a standing desk."

- Planner output: 4 sub-questions (ergonomics, motor types, stability, price-to-value).
- Researcher: 4 searches, 8 scrapes, 24 cited bullets.
- Writer: 1,120-word draft, 14 inline citations.
- Critic: flagged 2 claims on "calorie burn" as unsupported. One retry. Final draft shipped clean.

End-to-end: about 40 seconds and roughly $0.35 in API costs per article on my machine.

## The honest trade-off

The Critic loop is where the money and time go. A clean run costs ~$0.35 and 40 seconds; a run that retries twice lands near $1.00 and 2 minutes. Worse, the Critic is only as good as the research bundle — if Tavily returns SEO spam, the Critic will happily verify claims against garbage. My mitigation is an allowlist of ~60 domains (manufacturer sites, peer-reviewed journals, established review publications) that the Researcher prefers, with a fallback to the open web when allowlisted results are thin.

## When I would not use this

For anything that fits in a single well-structured prompt — a product description, a short email, a FAQ entry — the agent overhead is pure waste. I only reach for this workflow when the output needs multiple verified facts and I would otherwise spend 20+ minutes researching by hand. The rule of thumb: if I cannot name the sub-questions in 10 seconds, the topic is complex enough to justify the pipeline. If I can
