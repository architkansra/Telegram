# Agent pipelines

# How I Build Agent Pipelines That Don't Fall Apart at Step Four

The first agent pipeline I shipped to production died on step four. It could classify a request, fetch documents, and draft an answer, but the moment I added a verification pass it started looping: verify, revise, verify, revise, until the token bill looked like a phone number. That failure taught me more than any tutorial did.

An agent pipeline is just a state machine where some nodes are language models. The model is not the hard part. The hard part is deciding what counts as "done," how many retries are allowed, and who pays for the ambiguity.

## The Shape I Use

I build almost every pipeline on the same four-node skeleton:

1. **Classify** — route the request to a plan.
2. **Retrieve** — pull the minimal context needed.
3. **Draft** — produce the artifact.
4. **Verify** — check against explicit rules, not vibes.

Each node gets a strict contract: typed input, typed output, a token budget, and a timeout. My defaults are 2,000 tokens for classify, 4,000 for retrieve, 1,500 for draft, 500 for verify, with a 15-second timeout per node and two retries before escalation. Those numbers are not sacred; they are the point where cost and quality stopped arguing.

The verify node is where most pipelines break, so I write it as a checklist of boolean checks rather than a free-form "is this good?" prompt. Good checks look like: "Does the answer cite at least one source document?" "Is the output under 400 words?" "Does it avoid the banned phrases list?" Models are terrible at holistic judgment and decent at counting.

## State, Not Memory

I keep state in a single typed object that flows through the graph. In LangGraph that means a `TypedDict` with fields like `intent`, `sources`, `draft`, `errors`, and `attempts`. Every node returns a partial update; the framework merges. Two rules keep this sane:

- Nodes are pure functions of state plus external calls. No hidden globals.
- Every external call (database, search, model) is wrapped with a circuit breaker that opens after three consecutive failures.

For persistence I checkpoint to Postgres after every node. If a run dies at step three, resuming costs nothing extra. That single decision has saved more debugging hours than any logging tool.

## The Tooling Stack

- **LangGraph** for the graph and checkpointing. I prefer it over CrewAI or AutoGen because the control flow is explicit; I can read the edges in one file.
- **Redis** for short-term memory keyed by user session, TTL 30 minutes.
- **Postgres** for checkpoints and an audit table of every run.
- **OpenTelemetry** traces with one span per node, tagged with token counts and latency. Without this, debugging a 9-step run is guesswork.
- **LangSmith** or an equivalent eval store for regression tests.

## Failure Modes I Plan For

**Looping.** I cap total iterations at six. Past that, the run escalates to a human queue with the full trace attached. Six is arbitrary but honest: if it cannot converge in six passes, the task is either underspecified or the model is the wrong one.

**Cost spikes.** I set a per-run budget of roughly $0.05 in token costs. The pipeline checks cumulative spend after each node and aborts gracefully if exceeded. A graceful abort returns a partial result plus a reason, not a 500.

**Stale retrieval.** Sources older than 90 days get a freshness penalty in ranking. I do not delete them; I just rank them lower. This avoids the pipeline confidently citing a policy that changed two years ago.

**Silent degradation.** Models get swapped or quantized upstream without notice. I run a 50-example eval suite nightly against a golden dataset and alert if accuracy drops more than 3 points.

## The Eval Harness

This is the unglamorous part that matters most. I keep a folder of 50 to 200 real inputs with expected outputs, plus a scoring function per task type. The scoring is not LLM-as-judge for everything; where a deterministic check exists (JSON validity, word count, citation presence), I use it. LLM-as-judge is reserved for tone and helpfulness, and even then I sample 20% for human review.

I run evals on every prompt change, every model change, and every retrieval index rebuild. A pipeline with no eval harness is a demo, not a product.

## One Honest Limitation

Agent pipelines are hard to debug because the failure is rarely in one node. It is usually an interaction: the classifier routes slightly wrong, retrieval returns a plausible-but-off document, the draft leans on it, and verify passes because the checks were too weak. You will not catch this with unit tests. You catch it by reading traces, lots of them, and by keeping the verify node strict enough to hurt. The trade-off is real: stricter verification means more escalations and higher latency. I accept roughly a 12% escalation rate as the cost of not shipping confident garbage. If your product cannot tolerate that, you need a human in the loop
