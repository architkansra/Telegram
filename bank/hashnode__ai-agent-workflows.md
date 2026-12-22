# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent three months building an agent that turned out to be a glorified if-statement chain. It looked impressive in demos and fell apart the moment a user gave it a task that didn't match my happy path. This is what I learned rebuilding it properly.

## What an AI Agent Workflow Actually Is

An agent workflow is a sequence of steps where an LLM decides what to do next, executes a tool, observes the result, and loops until the task is complete. The key word is *decides*. If every step is predetermined, you have a script, not an agent. The LLM is the router, and your tools are the nodes it routes through.

The simplest useful pattern I've found is the ReAct loop: Reason, Act, Observe. The model thinks out loud about what it needs, calls a tool, reads the output, and decides whether to continue or respond. Everything more sophisticated is a variation of this.

## The Four Components I Actually Use

**1. A planner with a constrained output format.** I don't let the model ramble. I force it to emit JSON with three fields: `thought`, `action`, and `action_input`. If it doesn't match the schema, I retry with the error appended to the prompt. This eliminates roughly 80% of parse failures.

**2. A tool registry.** Each tool has a name, a description, and a JSON schema for its inputs. I keep descriptions under 40 tokens. Long descriptions confuse the model about *when* to use the tool versus just answering directly. I learned this the hard way after an agent kept calling a database lookup tool for questions it could have answered from its own context.

**3. A state object.** A simple dictionary that persists across turns: `{"task": ..., "steps_taken": [], "current_output": ..., "errors": []}`. The model sees a serialized version of this on every turn. When state gets long, I summarize the oldest entries rather than truncating — truncation loses information the model may need.

**4. A hard stop condition.** Maximum 12 steps per task. If the agent hasn't finished by step 12, I return a partial result with a clear "incomplete" flag. Without this, I had an agent once loop 47 times calling the same search tool with slightly varied queries, burning through my API budget in 20 minutes.

## The Architecture That Worked

Here's the pattern I settled on after several iterations:

```
User input → Planner → [Tool call → Observer → Planner]* → Final answer
```

The planner is a single LLM call. It receives the user task, the tool schemas, and the current state. It outputs either a tool call or a final answer. The observer is just a function that runs the tool and formats the output. No LLM in the observer — that was my first mistake. I had tried to add a "reflection" LLM between every tool call and it added latency and cost with zero accuracy improvement on my benchmarks.

I use a single model for the planner. I tested routing easy steps to a smaller model and hard steps to a larger one, but the classification step itself was unreliable — it misclassified about 15% of the time, sending complex reasoning to the cheap model. Not worth it.

## Tool Design Lessons

Tools should be atomic and idempotent. "Search the web" is too broad. "Search documentation for X using keyword Y" with a specific endpoint is better. I have one tool that failed in production because it combined "fetch data" and "format data" — when formatting failed, the fetch had already mutated state and I couldn't retry cleanly.

Return structured data from tools, not prose. If your tool returns "The user has 3 orders, the most recent is #4521 placed on Tuesday," the model has to parse that sentence. Return `{"order_count": 3, "latest_order_id": 4521}` and the model uses it directly. This single change reduced my error rate by about 30%.

## The Honest Limitation

Here's the trade-off nobody talks about: **agent workflows are terrible at tasks that require consistent judgment across many steps.** My agent can reliably research a topic and compile a summary in 4-6 steps. But ask it to review 50 customer support tickets and categorize each one according to a 12-category taxonomy, and accuracy drops to around 60% by ticket 30 because context gets polluted with earlier categorizations. The model starts anchoring on its own previous labels.

For high-volume repetitive classification, I now use a simple batch LLM call with a fixed prompt per item, no agent loop. It's less elegant but 94% accurate versus 60%. The agent architecture earns its keep on open-ended, multi-step tasks where the path isn't known in advance — research, debugging, multi-tool orchestration. For anything with a predictable structure, skip the agent.

## My Current Setup

- **Model:** GPT-4o for planning, with temperature 0.1. I tried 0.0 but it occasionally produced malformed JSON; 0.1 added enough variation to fix that without hurting determinism.
- **Orchestration:** LangGraph. I evaluated CrewAI and AutoGen but LangGraph's explicit state machine gave me the debugging visibility I needed. When an agent fails, I need to see exactly which step produced which output.
- **Observability:** Every tool call, planner output, and state transition gets logged to a JSON file. I review failures weekly. About 60% of failures are tool description issues, 30% are state management bugs, and 10% are genuinely hard reasoning failures.
- **Cost:** Average task costs $0.04-$0.12 depending on tool calls. The hard stop at 12 steps is as much a budget control as a correctness one.

## Getting Started

If you're building your first agent, start with two tools and a 5-step limit. Don't add memory, don't add multi-agent coordination, don't add reflection loops. Get the ReAct loop working reliably on a single well-defined task. Once you can trace a failure to a specific step in under two minutes, you're ready to add complexity.

The hardest part isn't the LLM calls. It's writing tool descriptions precise enough that the model uses them correctly the first time. I spend more time iterating on descriptions than on any other part of the system.
