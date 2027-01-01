# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Framework

I debugged an AI agent that kept inventing API endpoints. The fix was not a larger model or a better prompt. It was a rigid workflow with hard boundaries between thinking and acting.

Most people treat agents like chatbots: they feed a goal into a model and hope it figures out the rest. I treat them like assembly lines. Each step has one job, one input, and one output.

## What an Agent Workflow Actually Is

An agent workflow is a loop that moves data through four stations:

1. **Trigger** — an event starts the process (a form submission, a webhook, a scheduled job).
2. **Reasoning** — an LLM decides the next action based on context.
3. **Action** — the agent calls a tool, queries a database, or sends an email.
4. **Observation** — the result feeds back into the reasoning station, and the loop repeats or stops.

Without this loop, you just have a fancy autocomplete. With it, you have a system that can multi-step without human hand-holding.

## A Workflow I Run Weekly

I use a three-agent crew to monitor competitor pricing pages and summarize changes.

- **Agent A (Scraper):** Reads a list of URLs, extracts pricing tables, saves them to a Supabase table.
- **Agent B (Comparator):** Compares the new table against the previous snapshot, flags deltas above 5 percent.
- **Agent B (Comparator):** Compares the new table against the previous snapshot, flags deltas above 5 percent.
- **Agent C (Reporter):** Drafts a 200-word summary and posts it to a Slack channel.

Tools in the stack: LangChain for orchestration, Playwright for scraping, Supabase for state, OpenAI GPT-4 for reasoning, Slack API for delivery.

The whole run takes under 90 seconds. I set a max of five tool calls per agent to prevent runaway loops.

## Step-by-Step Setup

### Step 1: Define the schema
Before writing agent logic, define what passes between stations. I use a JSON object with four keys: `goal`, `context`, `action`, and `result`. If a station returns anything outside that schema, the workflow halts.

### Step 2: Pick one tool per agent
Do not give an agent ten tools. Give it one. The scraper agent only scrapes. The comparator agent only diffs. The reporter agent only writes. This cuts hallucinations because the model cannot confuse tool selection with task execution.

### Step 3: Add a circuit breaker
Set a hard limit on loop iterations. My default is five. If the agent has not produced a final answer after five reasoning-action cycles, it returns a timeout error instead of spinning forever.

### Step 4: Persist state
Store every step’s input and output in a database table. When an agent fails, you can replay the exact payload that caused the failure instead of guessing what happened.

### Step 5: Test with static inputs
Run the workflow against a saved HTML snapshot before pointing it at live URLs. This isolates prompt bugs from network flakiness.

## The Honest Limitation

Agents are non-deterministic. The same input can produce a different action path on a second run. That makes them unsuitable for tasks where exact repeatability matters, such as moving money or deploying infrastructure. I only use agent workflows for summarization, research, and drafting—never for irreversible actions without a human approval gate.

If you need deterministic behavior, use a standard script. If you need adaptive, multi-step reasoning, build the workflow, set the limits, and watch the circuit breaker.
