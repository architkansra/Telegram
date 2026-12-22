# AI agent workflows

# How I Design AI Agent Workflows That Actually Ship

I spent three months building a single-prompt system that summarized customer feedback. It worked 60% of the time. Then I switched to an agent workflow with three small steps, and the success rate hit 94% within two weeks. The difference wasn't the model. It was the architecture.

Here's the pattern I use now, with the tools, numbers, and one failure mode I haven't fully solved.

## Why One Prompt Fails on Multi-Step Work

A single prompt asked to "read these 40 support tickets, extract themes, rank them, and draft a roadmap" tries to do four jobs at once. The model compresses. It skips steps. It hallucinates themes that sound plausible but never appeared.

Splitting the work into discrete agent steps forces each output to be verifiable before the next step consumes it. That's the whole principle.

## The Three-Role Architecture I Use

Every workflow I ship has exactly three roles, each a separate prompt with a narrow contract.

**1. Planner.** Takes the user goal and produces a numbered plan in JSON. No execution. No opinions. Just steps.

```
{
  "goal": "extract top 5 complaint themes from 40 tickets",
  "steps": [
    "parse tickets into structured records",
    "cluster by complaint type",
    "rank clusters by frequency",
    "draft one-line summary per cluster"
  ]
}
```

**2. Executor.** Runs one step at a time. Receives the previous step's output as context. Returns only the requested artifact.

**3. Verifier.** Compares the executor's output against a schema or checklist. Returns pass/fail with a reason string. On fail, the loop re-runs the executor with the reason appended.

That's it. No fourth "critic" role, no recursive self-improvement loop. Three roles. I tried five and the latency tripled for a 2% accuracy gain.

## A Concrete Build: Support Ticket Triage

Here's a real workflow I run weekly.

- Input: 30 to 60 raw support tickets as JSON (id, body, timestamp, plan_tier).
- Planner prompt: 180 tokens. Output plan with 4 steps.
- Executor step 1 (parse): 900 tokens in, 1,200 tokens out. Extracts fields: issue_type, severity, affected_feature, customer_sentiment.
- Executor step 2 (cluster): 1,400 tokens in, 600 out. Groups by issue_type, merges near-duplicates.
- Executor step 3 (rank): 800 tokens in, 300 out. Sorts by count, then by ARR at risk.
- Executor step 4 (summarize): 600 tokens in, 400 out. One sentence per cluster plus a suggested owner.
- Verifier: checks cluster count <= 8, each has an owner, no empty summaries. Pass rate after two weeks: 94%.

Total token cost per run: roughly 5,800 tokens. On GPT-4o that's about $0.017 per run. I run it weekly, so the monthly cost is under a dollar.

## Tools I Actually Use

I keep the stack boring on purpose.

- **Orchestration:** LangGraph. The state machine model maps cleanly to planner/executor/verifier. I tried CrewAI first; the role abstraction leaked too much context between agents.
- **Model:** GPT-4o for planner and summarizer, GPT-4o-mini for parsing and clustering. Splitting models by step cut cost 60% with no measurable accuracy loss on parse/cluster.
- **Validation:** Pydantic schemas on every executor output. The verifier is literally `schema.model_validate(output)` plus three custom checks.
- **Storage:** Postgres for raw tickets, Redis for intermediate artifacts so failed runs resume instead of restart.
- **Observability:** Langfuse. I trace every step with token counts and latency. Without traces I would have missed that clustering was 70% of total latency.

## The Honest Limitation

The verifier is the weakest link, and I'll say why plainly.

My verifier catches format errors and obvious omissions. It does not catch semantic errors. If the cluster step merges "billing error" and "pricing complaint" into one bucket, the verifier sees a valid schema and passes it. I've measured this: roughly 8% of runs contain a merge error I would have caught by hand.

I compensate with a weekly manual review of 10 randomly sampled outputs, which takes about 20 minutes. I haven't automated that review because every automated "semantic critic" I've built added latency and hallucinated false positives. If you have a working semantic verifier for clustering tasks, I'd genuinely like to know how you built it.

## Getting Started in One Afternoon

If you want to try this pattern on your own data, here's the order I'd do it.

1. Pick one task you currently do by hand weekly. Don't start with something novel. Start with something boring.
2. Write the planner prompt first. Test it on 5 inputs. If it produces sensible plans, move on.
3. Build step 1 of the executor with a strict Pydantic schema. Run it 20 times. Fix the prompt until schema failures drop below 5%.
4. Add step 2 only after step 1 is stable. Repeat.
5. Add the verifier last. Make it return a reason string, not just boolean.
6. Add tracing before you add features. You cannot debug what you cannot see.

## Closing

The shift from single-prompt to agent workflow felt like moving from a generalist contractor to a small team with defined roles. Each role is worse at the others' jobs, and that's the point. The model stops trying to do everything at once and starts doing one thing well enough to hand off.

If you build something with this pattern, start small, measure, and resist the urge to add a fifth role. I haven't found a case where I needed one yet.
