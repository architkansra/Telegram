# AI agent workflows

# How I Built an AI Agent Workflow That Actually Finishes Tasks

I've built more agent prototypes than I care to admit that looked impressive in a demo and collapsed on the first real input. The failure mode was always the same: a single giant prompt trying to plan, fetch data, reason, and act all at once. The fix wasn't a better model. It was breaking the work into a small state machine with explicit exits.

This post walks through the support-ticket workflow I now run in production. It drafts replies for two narrow ticket types — password resets and billing questions — and escalates everything else. Nothing fancy, but it finishes.

## The shape of the workflow

I use LangGraph with four nodes and no free-form planning loop:

1. **Classify** — decide whether the ticket is in-scope (password reset or billing) or out-of-scope.
2. **Retrieve** — pull the relevant knowledge-base sections and the customer's account status.
3. **Draft** — write a reply using only the retrieved context.
4. **Validate** — check the draft against a schema and a confidence threshold.

Each node has one job. If a node fails twice, the ticket goes to a human queue. That retry cap is the single most important line in the code.

## Concrete numbers

- **Median end-to-end time:** 11 seconds per ticket.
- **Auto-draft acceptance rate:** 82% (a human sends the draft unchanged or with a one-line edit).
- **Cost:** about $0.014 per ticket.
- **Escalation rate:** 31% of all inbound tickets, which is close to the true out-of-scope rate I measured manually.

Those numbers came from running the workflow on 1,200 historical tickets before I turned it on for live traffic. If you skip the offline eval, you will not know whether your 82% is real.

## Step-by-step implementation

**Step 1 — Scope ruthlessly.** I started with eleven ticket categories. After two weeks of watching misclassifications, I cut to two. Every category you add multiplies your failure modes. Write the out-of-scope path first; it is the most-used branch.

**Step 2 — Separate the model by node.** Classification runs on a small, fast model (GPT-4o mini). Drafting runs on the larger one (GPT-4o). Retrieval is not an LLM call at all — it is pgvector similarity search over a chunked knowledge base, filtered by category. Splitting by node dropped my cost by roughly 60% with no measurable quality loss on the draft step.

**Step 3 — Give the draft node tools, not freedom.** The draft node can call two functions: `search_kb(query, category)` and `get_account_status(user_id)`. It cannot browse the web, cannot send email, cannot touch the database beyond reads. Tool access is an allowlist, not a capability grant.

**Step 4 — Enforce a cited draft.** The draft prompt requires every factual claim to end with a bracketed source ID like `[KB-42]`. A regex check in the validate node rejects drafts with uncited claims. This single rule eliminated almost all hallucinated refund policies.

**Step 5 — Add a confidence gate.** The validate node asks the model to rate its own draft 1–5. Anything below 4 routes to human review. I calibrated the threshold against my offline eval set; 4 was the point where precision stopped improving.

**Step 6 — Log every decision.** Each run writes the classification, retrieved chunks, draft, score, and final action to Postgres. When a human overrides a draft, that row becomes a training example for the next prompt revision. Without this log, you are tuning blind.

## What broke first

On my first version, the classify node would invent a category when unsure instead of choosing "other." The model wanted to be helpful. I fixed it by making "other" the default in the schema and only accepting the in-scope labels if a confidence field came back above 0.85. Lesson: never let a classifier have a soft fallback. Force an explicit unknown.

The second breakage was infinite-ish loops. LangGraph does not stop you from building a graph where draft → validate → draft → validate forever. I added a hard `max_iterations=3` at the graph level and a per-node timeout of 30 seconds. If you do not set both, you will find out at 3 a.m.

## The honest trade-off

A state machine is more code than a single prompt, and debugging it means reading graph traces rather than one text block. For a one-off script or a low-volume task, the overhead is not worth it — just use a well-prompted single call with a human reviewer. The workflow above earns its complexity only when the volume is high enough that human review of every ticket becomes the bottleneck, and when the cost of a wrong automated reply is high enough to justify the guard
