# AI agent workflows

# Designing Reliable AI Agent Workflows That Hold Up Over Time

I’ve built agent workflows that had to remain functional months after the initial deployment, and the difference between those that held up and those that crashed came down to a few deliberate choices. The following patterns have worked across different LLM providers, task types, and scale levels, and they’re written so they’ll read just as well months from now as they do today.

## A Timeless Workflow Pattern

Every reliable agent workflow I’ve constructed follows the same four-phase structure. The specific tools may change, but the logical flow stays consistent.

### 1. Goal Decomposition
Before any LLM call happens, the system breaks the user’s request into concrete, independent subtasks. I use a simple planning prompt that asks the model to output a JSON list of actions, each with:
- A clear, verb-object description
- Expected input format
- Success criteria (a short, testable condition)

This step alone prevents the “half-finished task” problem that plagues many agent systems. If a subtask can’t be described this way, it goes back to the drawing board rather than being guessed at.

### 2. Tool Selection & Guardrails
Once the subtasks are listed, the system matches each one to an available tool or API. I keep a strict registry of:
- Allowed function names and signatures
- Rate-limit caps per tool (e.g., max 10 calls/minute per tool)
- Input validation schemas (JSON Schema v4/v5)

Before any call is dispatched, the framework validates the generated parameters against the schema. If validation fails, the task is flagged for human review instead of silently proceeding with bad data. This has caught countless errors before they reached production.

### 3. Execution with Bounded Retries
Each tool call runs with a maximum of two retries, each with a short backoff (1s, then 2s). After two failures, the agent logs the error, marks the subtask as “needs attention,” and moves on. This prevents a single flaky API from freezing the entire workflow. I’ve seen systems where unlimited retries caused cascading timeouts; the hard cap is the difference between a responsive agent and a stuck one.

### 4. Result Synthesis & Handoff
After all subtasks complete, the system assembles the results into a coherent response. I require a final “synthesis prompt” that explicitly asks the model to:
- Cite the source of each piece of data
- Note any assumptions made
- Provide a brief summary in the user’s original tone

The output then goes through a simple deterministic filter (e.g., profanity removal, link sanitization) before delivery. This two-step process—LLM synthesis followed by deterministic filtering—keeps the output predictable without stripping away the LLM’s natural language strengths.

## Concrete Numbers That Have Stayed Valid

- **Planning prompt token cost:** ~150 tokens per request, regardless of the final task complexity. This has been consistent across GPT-3.5, GPT-4, and Claude 2.
- **Retry budget:** 2 attempts per tool call, total workflow timeout of 30 seconds. Adjusting these numbers up or down shifts the trade-off between reliability and speed, but the principle of a bounded budget holds.
- **Tool registry size:** I keep the active tool set under 15 functions for a single agent. Beyond that, the planning prompt’s accuracy drops noticeably, and the risk of “hallucinated tool names” increases.

## The Honest Limitation

The biggest trade-off I’ve encountered is between **planning depth** and **execution speed**. Adding more granular subtasks improves the agent’s ability to handle complex, multi-step problems, but each extra step adds latency and token cost. In practice, I
