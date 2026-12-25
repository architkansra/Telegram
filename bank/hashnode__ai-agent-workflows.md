# AI agent workflows

# How I Build AI Agent Workflows

I spent three weeks debugging an agent that kept calling the same API endpoint in a loop. It cost me a few hundred dollars in tokens and taught me that an agent is only as good as the guardrails around its decision loop. Since then, I have built several agent workflows for internal automation, and I use the same pattern every time.

An AI agent workflow is a loop where a model observes a state, chooses a tool, executes it, reads the result, and repeats until a goal is met. Unlike a standard prompt chain, which runs top to bottom, an agent workflow can branch, backtrack, or stop early based on what it finds.

Here is how I build them, step by step.

## Step 1: Separate deterministic logic from model decisions

Before I touch an LLM, I map out which parts of the process are fixed and which parts require judgment. Fixed steps—validating an email address, querying a database, writing a file—go into regular code. Judgment steps—deciding if a support ticket is urgent, summarizing a research result, choosing the next tool—go to the model.

If I skip this separation, the agent starts making up tools or calling them in the wrong order. I draw the flow on paper first: start state, decision points, tool calls, and end states.

## Step 2: Define a small, explicit tool set

I give each agent no more than five tools. Every tool has a strict JSON schema, a clear name, and a one-line description in the system prompt. More tools do not make an agent smarter; they make it more confused.

Example tool definitions I use:
- `search_knowledge_base(query: string)`: returns relevant documents
- `create_ticket(title: string, priority: string)`: logs an issue
- `send_email(to: string, body: string)`: sends a message
- `escalate_to_human(reason: string)`: hands off to a person

I keep descriptions under twenty words so the model does not waste tokens parsing them.

## Step 3: Write the planner prompt

The planner is a separate model call that reads the current state and outputs the next action. I use a low temperature, usually 0.1 or 0.2, so the output is predictable.

The prompt structure I follow:

1. Role and goal
2. Available tools with schemas
3. Current state and conversation history
4. Strict output format: either a tool call or a final answer
5. A hard rule: never repeat the same tool with the same arguments twice in a row

Here is a simplified version:

```
You are a workflow agent. Your goal is to resolve the user request using the tools below.
Tools:
- search_knowledge_base(query: string)
- create_ticket(title: string, priority: string)
- send_email(to: string, body: string)
- escalate_to_human(reason: string)

Rules:
- Output exactly one tool call or one final answer per turn.
- Do not call the same tool with identical arguments more than once.
- If you cannot make progress after three tool calls, escalate_to_human.

Current state: {state}
History: {history}

Next action:
```

## Step 4: Implement the execution loop with a hard stop

I run the planner in a while loop. Each iteration does three things: call the model, parse the tool call, execute the tool, and append the result to the state.

Critical settings I always set:
- Maximum iterations: 10. Without this, a confused agent can run forever.
- Tool timeout: 30 seconds. If a tool hangs, the whole workflow hangs.
- Retry limit: 2. If a tool fails twice, the agent must choose a different path or escalate.

Pseudocode I
