# AI agent workflows

# How I Built a Three-Stage AI Agent Workflow That Actually Ships

I spent four months running AI agents like a slot machine — one prompt in, one answer out, hope for the best. The output was impressive in demos and useless in production. The fix wasn't a better model. It was a workflow.

Here's the architecture I landed on after breaking things repeatedly.

## The Problem With Single-Shot Agents

A single agent asked to "research competitors, draft a comparison page, and publish it" will usually produce something that looks right and is subtly wrong. It hallucinates a pricing tier. It invents a feature. It skips a step because the context window filled up. You don't notice until a customer points at the wrong number.

The issue is cognitive load, not capability. One agent doing five things is worse than three agents each doing one thing with handoffs.

## The Three-Stage Pipeline

I split every workflow into **Plan → Execute → Verify**. Each stage is a separate agent call with a clean context.

### Stage 1: Plan

The first agent reads the task and produces a structured plan. Not code, not content — a plan. A JSON object with fields like `goal`, `inputs_needed`, `steps`, `success_criteria`, `risks`.

Example for a "write a competitor comparison" task:

```json
{
  "goal": "Comparison page: our product vs. Competitor X vs. Competitor Y",
  "inputs_needed": ["our pricing page", "competitor X pricing URL", "competitor Y pricing URL"],
  "steps": [
    "fetch all three pricing pages",
    "extract feature matrices",
    "identify gaps where competitor X is cheaper",
    "draft markdown table",
    "write 300-word summary"
  ],
  "success_criteria": ["all prices match source", "no invented features", "table renders"],
  "risks": ["pricing pages may be JS-rendered"]
}
```

Why this matters: the plan is now auditable. I can read it in 15 seconds and catch a bad assumption before any work happens. When I skipped this stage, I wasted tokens generating content that answered the wrong question.

### Stage 2: Execute

The executor gets only the plan plus the inputs it needs. Nothing else. Its prompt is narrow: "Complete step 1 of this plan. Return only the extracted data. Do not interpret."

I run execute as a loop — one step per call, feeding the output of step N into step N+1. Yes, it's more API calls. For a five-step task, that's five calls instead of one. My bill went up roughly 2.3x. My error rate dropped from "embarrassing" to "almost zero." The math works.

Tool use lives here. The executor has access to whatever it needs — a web fetcher, a file reader, a database query tool. The planner doesn't. Separation of powers.

### Stage 3: Verify

This is the stage everyone skips and the one that saved me. A third agent — different system prompt, ideally a different model — receives the original goal, the plan, and the final output. Its only job: check against `success_criteria`.

```python
verify_prompt = f"""
Goal: {plan['goal']}
Success criteria: {plan['success_criteria']}
Output to check:
{final_output}

For each criterion, respond PASS or FAIL with one sentence.
If any FAIL, list exactly what needs fixing.
"""
```

I've caught invented statistics, dropped sections, and wrong currency conversions at this stage. The verifier is cheap because it's reading, not generating. I spend maybe $0.02 per verification.

## Memory Across Runs

Agents forget everything between sessions. I tried three approaches to fix this:

1. **Full transcript injection** — bloated context, drifted answers. Abandoned.
2. **Summary of prior runs** — workable but lossy. Good for status updates, bad for exact values.
3. **Structured state file** — what I use now. A small JSON file the agent reads at start and writes at end. Fields: `completed_tasks`, `open_questions`, `learned_facts`, `pending_decisions`.

The state file stays under 2KB. Anything bigger, and the agent starts treating it as content to summarize rather than facts to use.

## Where It Breaks

The honest limitation: this pipeline assumes the task can be decomposed into discrete, verifiable steps. Open-ended creative work — "write a brand voice guide" — doesn't fit. I tried forcing it through the three stages and got a robotic, checklist-driven document that had none of the nuance I wanted. For generative tasks, I fall back to a single agent with a strong system prompt and heavy human editing. The workflow is for production tasks where correctness beats creativity.

## What I'd Do Differently Starting Over

Skip the fancy orchestration frameworks for the first month. I spent two weeks wiring up a graph-based agent framework before I understood my own failure modes. Plain Python with `openai` or `anthropic` SDK calls, a few functions, and a JSON state file got me to 90% of the value. Frameworks earn their keep once you have five or more workflows and need observability — traces, cost tracking, retry logic. Before that, they're overhead.

Start with one workflow. Make it boring. Make it reliable. Then multiply.

---

*Written by a practitioner who broke enough things to earn the right to write this.*
