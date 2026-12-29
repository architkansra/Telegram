# AI agent workflows

# Building Deterministic AI Agent Workflows That Actually Run

I used to chain prompts together and hope the model stayed on track. It didn’t. The output drifted, the agent called the wrong tool, and the whole thing collapsed the moment I changed one sentence in the system prompt. What fixed it was treating the AI not as a chatbot, but as one node in a directed graph.

An agent workflow is a sequence of steps where large language models decide which tools to call, when to stop, and whether to retry. Instead of one long prompt, you split the job into specialized agents, give each one a narrow responsibility, and route data between them with explicit conditions.

Here is how I build them, the tools I use, and where they break down.

## The architecture I use

I run three core agents in a loop:

1. **Planner** – Reads the goal and writes a short task list. Temperature set to 0.2 so it stays literal.
2. **Worker** – Executes one task at a time using tools (web search, database query, calculator, email sender). Temperature 0.4.
3. **Verifier** – Checks the worker’s output against a rubric. Returns a pass/fail score and a reason. Temperature 0.1.

If the verifier scores the output below 8 out of 10, the workflow routes back to the worker with the verifier’s notes. If it passes, the planner marks the task complete and moves to the next one. After three failed retries on a single task, the workflow pauses and flags a human.

I use LangGraph for the state machine, OpenAI’s API for the models, and Pinecone for long-term memory when the agent needs to recall facts from previous runs. For orchestrating triggers and webhooks, I connect the graph to n8n.

## Step-by-step build

### Step 1: Define the state schema
Before writing any agent logic, I define what gets passed between nodes. My state object always includes:

- `goal`: the original objective
- `tasks`: an array of pending tasks
- `current_task`: the task being worked on
- `task_results`: completed outputs
- `retry_count`: integer per task
- `human_approval_needed`: boolean

Without a strict schema, agents start inventing their own data structures and the graph breaks.

### Step 2: Build the planner node
The planner receives the goal and returns a JSON array of tasks. I constrain it with a function-calling schema so it cannot return free text. Example output:

```json
{
  "tasks": [
    {"id": 1, "description": "Find pricing for competitor X", "tool": "web_search"},
    {"id": 2, "description": "Save pricing to spreadsheet", "tool": "sheets_append"},
    {"id": 3, "description": "Draft summary email", "tool": "email_send"}
  ]
}
```

### Step 3: Build tool-using worker nodes
Each worker is a narrow function. I do not give one agent access to every tool. The search agent only gets a search tool. The spreadsheet agent only gets write access to one sheet. This limits the blast radius if the model hallucinates a parameter.

I wrap every tool call in a try/except block with a 30-second timeout. If the tool fails, the worker returns a structured error message to the state, not a crash.

### Step 4: Add a verifier node with a rubric
The verifier does not just say “looks good.” It checks specific criteria. For a research task, my rubric is:

- Source cited with URL
- Claim matches source text
- No unsupported superlatives

The verifier returns `score: number` and `feedback: string`. If `score
