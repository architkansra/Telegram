# AI agent workflows

# How I Structure AI Agent Workflows for Unattended Execution

The first agent I built sent the same follow-up email to a client three times in one hour. It had access to my inbox, a calendar tool, and one instruction: chase unanswered quotes. It looped because I never told it to mark a message as processed. That mistake taught me the difference between an LLM chain and an agent workflow.

A chain runs in a straight line. An agent workflow runs in a loop: think, act, observe, repeat. The loop is what makes it useful, and also what makes it dangerous if you are not watching.

Here is how I build agent workflows that I trust to run without me in the room.

## 1. Start with a narrow, verifiable goal

I never start with “build an agent that handles customer support.” I start with “build an agent that reads an invoice PDF, extracts the vendor name and total amount, and flags anything over $500 for human review.”

Narrow goals let me measure success. If I cannot define what “done” looks like in a spreadsheet or a database row, the agent will wander.

## 2. Pick tools that expose state

I use Python with LangGraph for orchestration and LiteLLM to switch between models without rewriting prompts. The critical piece is not the framework; it is state.

Every agent workflow I write keeps a shared state object that looks roughly like this:

```python
state = {
    "task_id": "inv-1024",
    "attempts": 0,
    "max_attempts": 3,
    "extracted_data": {},
    "requires_approval": False,
    "errors": [],
    "status": "pending"
}
```

If the agent crashes, the state tells me exactly where it stopped and why. Without that, debugging an unattended agent is guesswork.

## 3. Build the loop in four steps

I separate every workflow into four roles, even if one LLM plays all of them.

**Planner.** Reads the goal and the current state, then decides the next single action. It outputs a tool name and arguments, not a final answer.

**Executor.** Runs the tool. This might be a web scraper, a database query, an email sender, or a PDF parser. I wrap every executor in a timeout—usually 30 seconds—and a retry cap of three.

**Observer.** Checks the result. Did the tool return data? Did it throw an exception? Did the email bounce? The observer updates the state and decides whether the loop continues.

**Critic.** Before the loop restarts, a second model call reviews the proposed next action against safety rules. If the action involves sending money or deleting data, the critic blocks it and flags the task for me.

This separation stops the agent from rationalizing its own mistakes.

## 4. Add guardrails that work without supervision

I treat every agent as if it will eventually misbehave. The guardrails I always include:

- **Idempotency keys.** Every action gets a unique key. If the agent retries, the key prevents duplicate sends or writes.
- **Dollar limits.** If an agent can call an API that costs money, I cap the daily spend at $2 and hard-stop at $10.
- **Human-in-the-loop checkpoints.** Any action that writes to production, sends external email, or spends money pauses for approval unless I have explicitly pre-approved that tool for that task.
- **Structured logging.** I log every LLM prompt, every tool call, and every state change to a file I can search later. Plain-text console logs are not enough.

## 5. A concrete example: expense intake

I run a workflow that processes expense receipts. Here is the actual sequence:

1. Drop a PDF into a
