# AI agent workflows

# Building Reliable AI Agent Workflows: A Practitioner's Playbook

I spent three weeks debugging why my research agent kept calling the same search tool five times in a row before giving up. The logs showed a clean loop: search, read result, search again with almost the same query. It wasn't a prompt problem. It was a workflow problem.

Most people think of an AI agent as a chatbot with tool access. In practice, an agent workflow is a state machine where a model decides which function to call next, reads the output, updates memory, and decides again—until a completion condition is met. The intelligence is in the loop, not the model.

## The pattern I use

Every agent workflow I build follows four stages:

1. **Trigger**: An event starts the run. In my setup, that is usually an n8n webhook receiving a Slack message or a form submission.
2. **Router**: The LLM receives the input plus available tool descriptions and picks one action.
3. **Execution**: The tool runs, returns structured data, and the result gets written to a shared state store.
4. **Evaluator**: A second LLM call (or a hard rule) checks if the goal is complete. If not, control returns to the router.

I cap the loop at five tool calls per run. Beyond that, the agent usually enters a reasoning loop and burns tokens without progress.

## My current stack

- **Orchestration**: LangGraph. It gives me explicit control over graph nodes and edges, which matters when an agent needs to branch based on tool output.
- **Reasoning model**: OpenAI GPT-4o for the router and evaluator. I keep temperature at 0.2 so tool selection stays deterministic.
- **Vector memory**: Pinecone. The agent stores retrieved facts here so later steps can reference earlier findings without re-reading the same documents.
- **Tool hosting**: FastAPI endpoints wrapped as OpenAI-compatible function schemas.
- **Triggering and notifications**: n8n for the entry webhook and Slack webhooks for final delivery.

## A concrete example: support ticket triage

Here is a workflow I run for categorizing incoming support tickets:

1. The router receives the ticket text and chooses between `search_knowledge_base`, `check_user_account`, or `escalate_to_human`.
2. If it picks `search_knowledge_base`, the tool queries Pinecone and returns the top three matches with similarity scores.
3. The evaluator checks whether any match exceeds a 0.82 confidence threshold. If yes, the workflow drafts a reply and ends. If no, the router tries `check_user_account`.
4. `check_user_account` pulls the user's plan tier and open ticket count from a PostgreSQL database.
5. Based on tier and history, the router either suggests a workaround or triggers `escalate_to_human`, which posts to a dedicated Slack channel and closes the agent run.

On simple queries, this resolves about 90 percent of tickets without human intervention. On multi-hop issues—say, a billing dispute that requires checking both an invoice and a subscription plan—success drops to roughly 60 percent because the agent sometimes confuses which tool to call first.

## One honest limitation

The biggest trade-off is non-determinism. Give the same ticket to the same agent twice, and it may choose a different tool order each time. That makes debugging painful: you cannot reproduce a failure by replaying the input alone. You need full trace logging of every model call, tool input, and state transition, or you will spend hours chasing ghosts that only appear under specific race conditions.

## Ship checklist before you enable an agent

- [ ] Hard stop on maximum tool calls (I use five).
- [ ] Schema validation on every tool input and output.
- [ ] A human
