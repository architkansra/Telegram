# AI agent workflows

# How I Build AI Agent Workflows That Don't Break in Production

I spent six months watching AI agents fail in ways that looked magical in demos and embarrassing in production. The demos always showed a clean loop: read input, call a tool, return answer. The production version showed a loop that called the wrong tool, retried forever, burned through a token budget, and silently returned garbage. This is the playbook I now use to keep agents boring, observable, and cheap.

## What I Mean by "Agent Workflow"

An agent workflow is a program where a language model decides what to do next rather than me hardcoding the sequence. Concretely: an LLM receives a task, picks a tool from a defined set, observes the result, and either calls another tool or produces a final answer. The model is the router. Everything else is plumbing.

That router behavior is the entire problem. Models are good at choosing tools when the toolset is small and the descriptions are precise. They become unreliable when I hand them fifteen tools with overlapping descriptions and hope for the best. Most of my work is shrinking that decision space.

## The Architecture I Actually Use

I build every agent on the same four pieces:

1. **A state object** that holds the task, the tool results so far, and a running budget.
2. **A tool registry** with three to seven tools maximum. Each tool has a name, a one-sentence description, a JSON schema for inputs, and a hard timeout.
3. **A router step** that takes the state, builds the prompt, calls the model, and parses the response into either a tool call or a final answer.
4. **A controller loop** with a step cap, a cost cap, and a circuit breaker.

That is it. No frameworks for the first version. I have used LangGraph, CrewAI, and AutoGen on real projects, and they are useful once the shape of the problem is known. Starting with one means debugging someone else's abstraction while I am still learning my own problem.

## Step One: Write the Tool Descriptions Like API Docs

The model picks tools by reading descriptions. I treat each description as a contract:

```
"search_knowledge_base": "Search internal docs by keyword. Use only when the answer is not already in the provided context. Returns up to 5 snippets."
```

Two things matter here. First, the description says when *not* to use the tool, not just when to use it. Second, the input schema is strict. I use enums where possible and required fields everywhere. A loose schema produces hallucinated arguments, and hallucinated arguments produce failed tool calls, and failed tool calls produce retries, and retries produce cost.

I also keep the return payloads small. My rule is under 1500 tokens per tool result. Anything larger gets summarized by a separate cheap model call before it re-enters the context. This single habit cut my average per-run cost by roughly 60%.

## Step Two: Cap Everything

I set three limits on every run:

- **Step cap at 8.** If the agent has not finished in 8 tool calls, it stops and returns a partial answer with a note. Eight is generous for 90% of real tasks. The cap exists to catch infinite loops, which are the most expensive failure mode.
- **Token budget at 40,000 tokens per run.** Tracked cumulatively. When exceeded, the run aborts and logs the state.
- **Tool timeout at 10 seconds.** Each tool call gets its own timeout. A hanging HTTP request to an external API should not stall the whole workflow.

These numbers are not universal. I tuned them by running 200 real tasks through the agent and watching the distribution. Most finished in 3 steps and 6,000 tokens. The caps sit well above the median and catch the long tail.

## Step Three: Make the Loop Observable

Every run writes a trace. Not logs in the sense of print statements. A structured trace with one record per step: timestamp, tool chosen, arguments, result size in tokens, model latency, cumulative cost. I store these in a simple table.

This is the thing I wish I had done from day one. Before traces, debugging meant re-running the agent and hoping to reproduce. After traces, I can open any run and see exactly where it went wrong. About 70% of my fixes come from reading traces rather than changing prompts. The prompt is rarely the problem. The tool description or the return payload usually is.

I also add a `reason` field to the router output. The model must state in one sentence why it chose the tool. This costs a few tokens and catches a lot of bad routing. When the reason is wrong, the prompt is wrong. When the reason is right but the tool fails, the tool is wrong. It separates two different bugs that otherwise look identical.

## Step Four: Handle Failure Deliberately

Agents fail in predictable ways, and I handle each one explicitly:

- **Unknown tool name.** The router returns a name not in the registry. I feed back an error message listing valid tools and retry once. On second failure, the run stops.
- **Invalid arguments.** Schema validation fails. I feed the validation error back and retry once.
- **Tool execution error.** The tool itself throws. I feed back the error and let the agent decide whether to retry, use a different tool, or give up. I do not auto-retry tool execution blindly. Blind retries on a failing external API just delay the inevitable and burn tokens.
- **Max steps reached.** Return partial answer with an explicit "incomplete" flag. Downstream code handles this differently from a clean success.

The key principle: feed errors back to the model as observations, not as crashes. The model is usually capable of recovering if it knows what went wrong. What it cannot recover from is silence.

## Step Five: Evaluate on Real Tasks, Not Synthetic Ones

I keep a set of 50 real tasks that have come through the system. Each has a known good answer or a set of acceptable answers. I run the agent against this set after every meaningful change to prompts, tools, or model version. The evaluation takes about four minutes and costs under two dollars.

The metric I watch is not accuracy alone. I watch the step distribution. If a change makes the agent use 5 steps instead of 3 on average, that is a regression even if accuracy went up, because it means higher cost and more latency. I want accuracy flat or up and steps flat or down. Both directions matter.

## The Honest Trade-off

Here is the limitation I have
