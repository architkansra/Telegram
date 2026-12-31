# AI agent workflows

# I Stopped Chaining Prompts and Started Building AI Agents: Here's the Workflow That Stuck

For a long time I treated LLMs like fancy autocomplete. I'd paste a task, get text back, paste the next task, get text back. It worked, but it was exhausting, and it fell apart the moment a task had more than two steps.

About a year ago I started building actual agent workflows — systems where the model plans, calls tools, observes results, and loops until the job is done. The difference in output quality was enormous, but so was the difference in ways things can go wrong. This is the workflow I've settled on after burning through a lot of tokens and a lot of patience.

## What an "Agent Workflow" Actually Means to Me

I want to be precise here, because the word "agent" gets slapped onto everything now.

An agent workflow, in my definition, has four properties:

1. **A goal stated in natural language**, not a fixed script.
2. **A set of tools** the model can call (search, file read, code execution, API calls).
3. **A loop** — plan, act, observe, replan — that runs until a stopping condition is met.
4. **State** that persists across steps, usually a conversation history plus a scratchpad.

If you don't have the loop and the tools, you have a prompt chain. Prompt chains are fine and often more reliable. But they're not agents.

## The Architecture I Use

I stopped building agents as one giant prompt. Instead I use a planner-executor-verifier split. Three distinct roles, each with its own system prompt and constraints.

### 1. Planner

The planner only decides what to do next. It never executes anything. Its output is structured JSON describing the next action: which tool, what arguments, and why.

```json
{
  "thought": "I need to check the current inventory before deciding reorder quantity.",
  "action": "get_inventory",
  "arguments": { "sku": "A1042" }
}
```

Key constraints I give the planner:
- It must not hallucinate tool outputs.
- It must state a thought before every action.
- It must choose "finish" when the goal is met, and include a final answer.

### 2. Executor

The executor takes the planner's JSON, runs the tool, and returns the raw result. That's it. No reasoning, no summarization. I keep the executor as dumb as possible because smart executors drift.

### 3. Verifier

After the planner says "finish," a separate model call checks the final answer against the original goal and the tool results. This is where I catch the most errors. The verifier asks three questions:

- Does the answer actually address the goal?
- Are all claims traceable to tool outputs?
- Is anything missing that the goal implied?

If the verifier fails, control goes back to the planner with the failure reason appended to state.

## State Management: The Part Nobody Talks About

The hardest part of agent workflows isn't the prompting. It's state. Here's what I keep in state, in this order:

1. **Original goal** — never modified.
2. **Tool definitions** — static, but versioned.
3. **Action history** — list of (thought, action, arguments, result) tuples.
4. **Scratchpad** — freeform notes the planner writes to itself.
5. **Constraints** — token budget, max steps, allowed tools.

I cap the action history at 20 entries and summarize older ones into a rolling summary. Without this, long runs blow past context limits and start forgetting early decisions.

## Tool Design Rules I Follow

Bad tools ruin good agents. These are the rules I've learned the hard way:

- **One tool, one job.** A `search_and_summarize` tool is worse than `search` followed by `summarize`. Let the planner compose.
- **Typed arguments with validation.** If a tool needs a date, accept ISO strings and reject everything else. The model will pass garbage; your tool must reject it.
- **Idempotent where possible.** If the planner retries an action, it shouldn't create duplicate records.
- **Short, structured returns.** Raw HTML or giant JSON blobs waste tokens and confuse the model. Return what matters.
- **Clear error messages.** "Error: 404" tells the model nothing. "No inventory record found for SKU A1042" lets it replan intelligently.

## Stopping Conditions

Agents that don't stop are expensive and dangerous. I use four stop signals, checked after every step:

1. Planner emits "finish."
2. Step count exceeds a hard cap (I usually set 15).
3. Token budget exceeded.
4. Same action repeated 3 times with identical arguments — a loop detector.

The loop detector alone has saved me from more runaway costs than anything else.

## Cost Reality

Let me be honest about numbers. A typical task that takes a human 10 minutes — say, researching a vendor and drafting a comparison — costs me roughly $0.08 to $0.25 in API calls depending on model choice and how many retries the verifier triggers. That sounds cheap, but multiply by 1000 runs and it's $80 to $250. I budget per-workflow, not per-task, and I set hard caps.

The verifier step adds about 20-30% to cost but catches roughly half of the errors I'd otherwise ship. Worth it every time.

## Where This Breaks Down

Here's my honest limitation: agents are bad at tasks where the right answer depends on taste or judgment that isn't expressible as a verifiable condition. "Write a compelling product description" is a prompt-chain job. "Check whether this product description matches our brand guidelines and flag violations" is an agent job. I tried making agents do the first one for months. They produced fluent, confident, subtly wrong copy. The verifier couldn't catch it because there was no objective standard to verify against.

Now I route creative and judgment-heavy tasks to single-shot prompts with human review, and reserve agents for tasks with checkable outcomes: data retrieval, classification, comparison, validation, file transformation.

## A Minimal Starting Point

If you've never built one, don't start with the three-role architecture. Start here:

1. Pick one task with a clear success condition.
2. Give the model one tool — usually a search or a file read.
3. Write a system prompt that says: think step by step, call the tool when needed, and when done say "FINAL ANSWER:" followed by the answer.
4. Parse the output in code: if it contains a tool call, execute and feed back; if it contains "FINAL ANSWER:", stop.

That's a working agent in about 50 lines of Python. Run it on 20 test cases before you add a second tool. You'll learn more from those 20 runs than from any architecture diagram.

## Final Thought

The biggest shift for me wasn't technical. It was accepting that the model is a collaborator that needs structure, not an oracle that needs better prompts. Once I stopped expecting it to be right the first time and started building systems that check and retry, the reliability went from
