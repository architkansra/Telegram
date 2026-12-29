# AI agent workflows

# Building AI Agent Workflows That Actually Run Unattended

The first time I deployed an AI agent to handle a repetitive task without my supervision, it spent forty minutes calling an external API in a loop because it misread a single error message. It cost me $14 in token usage and taught me that agent workflows are not about giving an LLM more freedom. They are about building tighter guardrails around that freedom.

I define an agent workflow as a structured loop where a language model plans an action, executes it through a tool, observes the result, and decides whether to continue or stop. Unlike a simple prompt chain, an agent workflow includes state, memory, and explicit tool boundaries. Here is the framework I use when I build them.

## 1. Define the goal and hard boundaries

Before I write any agent code, I write down exactly what success looks like and what the agent is forbidden from doing. I use a simple two-column format:

| Goal | Boundary |
|------|----------|
| Generate a monthly customer summary report | No write access to production databases |
| Draft support ticket responses | No sending emails without approval |
| Scrape competitor pricing pages | Maximum five requests per minute |

If I cannot state the boundary in one sentence, the scope is too broad. I narrow it until it is.

## 2. Build the tool inventory

I give the agent a small, typed toolset rather than open-ended access. Each tool has a name, a description, and a strict input schema. For a report-generation workflow, my tool inventory looks like this:

- `query_database(sql: str) -> list[dict]` — read-only SQL queries
- `format_table(data: list[dict], columns: list[str]) -> str` — markdown table rendering
- `write_file(path: str, content: str) -> bool` — writes to a local staging folder only
- `send_draft_email(to: str, subject: str, body: str) -> str` — creates a draft, does not send

I implement each tool in Python and wrap it with Pydantic models so invalid arguments raise errors before they reach the LLM.

## 3. Set up the observation loop

An agent needs to know whether its last action worked. I build a feedback step into every loop iteration:

1. The agent proposes a tool call.
2. The executor runs the tool and captures the raw output.
3. A separate validation function checks the output against expected types and error strings.
4. The result—success or failure—is appended to the agent's context as an observation message.

If validation fails three times in a row, the workflow halts and alerts me. I set a hard limit of five planning iterations per task to prevent infinite loops.

## 4. Add human checkpoints

I never let an agent perform irreversible actions autonomously. I insert checkpoints where the workflow pauses and waits for my approval. In practice, this means the agent writes output to a `pending/` folder and sends me a Slack message with a summary. I review the diff and move the file to `approved/` if it looks correct.

For lower-risk tasks, such as formatting internal data, I allow full automation. For anything touching customers or money, the human checkpoint is mandatory.

## 5. Log every trace

Debugging an agent is harder than debugging a script because the failure might be in the planning step, not the execution step. I log:

- The full prompt sent to the model at each step
- The model's raw response
- Which tool was selected and with what arguments
- The tool's return value
- The final decision to continue or stop

I store these logs in a structured JSON file with timestamps relative to the run start (e.g., `t+0s`, `t+12s`). When something breaks, I replay the trace to see exactly where
