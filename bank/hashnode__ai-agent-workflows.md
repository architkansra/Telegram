# AI agent workflows

# AI Agent Workflows: A Loop I Trust

The first agent I built looped forever because I forgot to add a stop condition. It kept searching the web, summarizing results, and searching again until I killed the process. That taught me the core rule: an agent workflow is not a chatbot with extra steps. It is a deterministic harness around a non-deterministic model.

Here is how I build them, the stack I use, and where they break.

## The loop I run

Every agent I deploy follows the same four-node cycle:

1. **Plan** — The model outputs structured JSON describing the next action and its arguments.
2. **Act** — A separate executor runs that action: an API call, a database query, or a shell command.
3. **Observe** — The raw result is appended to the conversation history.
4. **Reflect** — The model reads the result and decides whether the task is complete or requires another cycle.

I enforce a hard cap of six iterations. If the agent has not finished by then, it returns whatever partial result it has and flags the task for human review. Without that cap, a single misjudgment can burn through dollars of API tokens in minutes.

## The stack

I keep the stack small so I can debug it at 2 a.m.

- **Python** for orchestration
- **LangGraph** for state management and conditional edges between nodes
- **OpenAI or Anthropic API** for the model layer
- **Tavily or Serper** for web search actions
- **SQLite** for short-term memory and run history
- **Docker** to isolate the executor so a bad shell command cannot touch my host machine

I do not give the agent direct database write access. It can propose a write, but a separate service executes it after schema validation. That one boundary has prevented more incidents than any prompt engineering trick.

## A concrete example

I built a research assistant that answers questions about private documentation. The workflow looks like this:

- **Input:** User question
- **Plan:** Search internal docs, search public web, or answer directly
- **Act:** Run the selected search tool
- **Observe:** Return top three snippets with URLs
- **Reflect:** Are the snippets sufficient? If yes, draft the answer. If no, run one more targeted search.

A typical run costs about $0.08 to $0.15 in tokens and completes in under 20 seconds. For complex questions requiring four or five tool calls, the cost can reach $0.40. I track every run in SQLite so I can replay failed traces later.

## Error handling

Models hallucinate tool arguments. They pass strings where integers are expected, or they invent API endpoints that do not exist. I wrap every action in a try/except block and feed the error message back into the observe step. The agent gets one chance to self-correct. If it fails twice on the same action, the workflow aborts and returns a structured error payload instead of guessing again.

I also added a human-in-the-loop gate for any action that sends data outside my network. The agent proposes the request; I approve or reject it before execution. That gate slows things down by roughly 30 seconds per protected action, but it is the reason I can sleep while the agent runs overnight.

## The honest limitation

Agent workflows are non-deterministic by design. Give the same input twice and you may get two different traces, different tool orders, and different final answers. That makes them unsuitable for tasks where exact reproducibility matters, such as financial calculations or legal compliance checks. I use agents for exploration, synthesis, and drafting. I use deterministic code for anything that must produce identical output every time.

## What I would do differently next time

If I were starting over, I would spend more time
