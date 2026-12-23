# AI agent workflows

# AI Agent Workflows That Actually Ship: A Practitioner's Field Notes

I've built around a dozen AI agent workflows over the last two years—some saved me hours a week, two were complete disasters, and one silently cost me $400 in API calls before I noticed. This is what survived.

## What counts as an "agent workflow"

Not a chatbot. An agent workflow is a chain of steps where an LLM makes decisions about which tool to call next, reads the result, and continues until it hits a stop condition. The difference from a plain pipeline: branching. A pipeline runs the same steps every time. An agent chooses.

The simplest version that still earns the name:

```
1. Receive task
2. Plan sub-steps
3. Call tool A
4. Observe result
5. Decide: done, or call tool B?
6. Repeat until stop condition
```

If there's no observe-decide loop, it's just a function chain with an LLM in it. That's fine too—half of what people call "agents" are really this.

## The three patterns I keep coming back to

### 1. The router

One LLM call classifies the input, then routes to a specialized handler. No multi-step reasoning, no tool loops. Just classification plus dispatch.

I use this for customer message triage: bug report, feature request, billing question, spam. A small model (Haiku-class) handles classification at roughly $0.0003 per message. The handlers are plain code. Total latency under 800ms.

Why it works: the LLM does the one thing it's good at (understanding fuzzy language) and code does the rest. Failure mode is bounded—a misclassification just sends someone to the wrong queue, which humans catch.

### 2. The tool loop with a hard cap

The classic agent. Give the model a set of tools, a system prompt describing when to use them, and a max iteration count. I cap at 8 iterations. Always 8. When I tried 15, two runs burned through $12 each spiraling on ambiguous tasks.

My setup for a "research and draft a technical summary" agent:

- Tools: `web_search`, `fetch_url`, `extract_quotes`, `write_section`
- Stop condition: `write_section` called with `final=true`
- Budget: 8 iterations, 40k token context ceiling
- Model: Sonnet-class for the loop, Haiku for the final polish pass

The polish pass matters. The Sonnet loop writes functional but ugly prose. A second cheap pass fixes tone without risking the tool logic.

### 3. The supervisor with specialists

For anything longer than ~10 steps, I split into a supervisor agent and 2-3 specialist agents. The supervisor holds the plan and delegates. Specialists have narrow tool sets and shorter context windows.

I built one for codebase migration: supervisor plans the migration order, a "analyzer" specialist reads files and reports dependencies, a "editor" specialist applies changes. Each specialist runs in its own context. The supervisor only sees summaries.

Cost: about $1.80 per migration of a 50-file module. Time: 12 minutes instead of my 4 hours. Quality: needed human review on roughly 1 in 6 edits—usually import path assumptions.

## What I got wrong the first three times

**Trusting the model to stop.** It won't, reliably. Always enforce a hard iteration cap and a token budget in code, not in the prompt. Prompts are suggestions; budgets are walls.

**Vague tool descriptions.** My first `search` tool said "search for information." The model used it to look up definitions of words in its own prompt. Rewriting to "search the internal knowledge base for customer documentation matching the query" fixed 80% of misuse. Tool descriptions are part of your spec—treat them like API docs.

**No observability.** I logged inputs and final outputs but not intermediate tool calls. Debugging a 7-step failure meant guessing. Now I log every tool call with inputs, outputs, and latency to a simple JSONL file. When something breaks, I replay the exact sequence.

**Skipping evals.** I ran agents manually on 5 examples and shipped. Bad idea. I now keep a folder of 30 test cases with expected tool sequences. Not exact output matching—just "did it call the right tools in a sane order." Catches regressions when I swap models.

## The honest limitation

Agents are bad at knowing what they don't know. A model will confidently call a tool with fabricated parameters rather than ask for clarification. In my customer triage agent, early versions invented customer IDs when the message was vague. The fix wasn't a better prompt—it was requiring a `clarify` tool that the model could only call when confidence was low, plus a human escalation path. Even then, about 3% of sessions need human takeover. I design workflows assuming that 3% exists rather than trying to eliminate it.

## My starter checklist

- One clear stop condition, enforced in code
- Tool descriptions written like API documentation
- Hard caps on iterations and tokens
- Logging of every tool call
- 30+ test cases before shipping
- A human escalation path that's easy to trigger
- A second cheap model pass for any user-facing output

If you build one thing this week, make it the router. It's the highest ROI, lowest risk agent pattern, and it'll teach you the mechanics without the debugging nightmares of full tool loops.
