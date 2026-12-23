# AI agent workflows

# I Run a 4-Agent Research Pipeline on $0.04 Per Task — Here's the Workflow

I build small AI agent systems for a living, and the single most useful thing I've learned is that "agent" is a misleading word. What actually works is a *workflow*: a small number of specialized agents, each with one job, wired together by a deterministic orchestrator that decides who runs next. This post is the exact pipeline I use for research tasks, with real numbers and the one trade-off that keeps biting me.

## The Shape of the Pipeline

Four agents, one orchestrator. Nothing fancy.

- **Planner** — takes a user question, emits 3 to 5 sub-questions plus a search plan.
- **Researcher** — runs web searches, fetches the top 5 results per sub-question, extracts snippets, dedups by URL, returns a citation list.
- **Writer** — drafts an answer with inline citations like `[1][2]`.
- **Critic** — checks every factual claim against the citation list, flags unsupported statements, requests a rewrite.

The orchestrator is a LangGraph state machine. State is just a typed dict: `query`, `sub_questions`, `sources`, `draft`, `critique`, `iterations`. No vector database, no long-term memory. Each task starts clean. That single decision — stateless per task — is what keeps cost and debugging sane.

## The Numbers

Per task, on a typical 800-word research question:

- Tokens consumed: ~11,000 to 14,000 (median 12,400)
- Cost: ~$0.03 to $0.05 (median $0.04)
- Latency: median 45 seconds, p95 around 2 minutes
- Tool calls: 12 to 18 search/fetch calls

Model split matters more than people expect. Planner and Critic run on a stronger model (GPT-4o class). Researcher and Writer run on a cheaper, faster model (GPT-4o mini class). The strong models do judgment; the cheap models do volume. Swapping the Researcher to the strong model added $0.11 per task and zero measurable quality. Swapping the Critic to the cheap model doubled the hallucination rate. The split is the whole game.

## Step-by-Step Workflow

### 1. Plan (Planner)

Prompt is short and strict: "Given this question, output 3 to 5 sub-questions. Each must be independently searchable. Output JSON only." I parse with a schema validator and reject malformed output. If parsing fails twice, the task aborts with a clear error — no silent retries into infinity.

### 2. Research (Researcher)

For each sub-question: search, take top 5 results, fetch and extract the main text, truncate to ~1,500 tokens per page. Dedup sources by canonical URL. Final bundle: usually 8 to 14 unique sources, ~6,000 tokens total.

Two guardrails here. First, a domain allow/deny list — I block SEO-farm domains that pollute results. Second, a minimum source count: if fewer than 4 unique sources survive, the Researcher returns a `low_evidence` flag and the pipeline stops rather than drafting from thin air.

### 3. Draft (Writer)

Writer gets the question, the sub-questions, and the source bundle. Instructions: write 600 to 900 words, cite every factual claim inline, never cite a source you didn't receive. I add a post-processing check: count citations, and if fewer than 4 appear in an 800-word draft, regenerate once.

### 4. Critique (Critic)

Critic receives the draft and the source bundle. For each claim, it marks `supported`, `partial`, or `unsupported` with a one-line reason. If any `unsupported` exists, it returns a rewrite request listing exactly which sentences to fix. Writer re-drafts. Hard cap: **2 critique loops**. After that, the draft ships with a `needs_review` flag and the unsupported claims are
