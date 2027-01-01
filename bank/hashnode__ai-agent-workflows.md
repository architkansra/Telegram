# AI agent workflows

# Building AI Agent Workbreaks That Actually Finish

The first agent workflow I deployed cost $47 in API fees over a single weekend because I forgot to add a step limit. The agent kept researching the same company, rewriting the same email, and calling the same search tool until I manually killed the process. That incident taught me that an AI agent is not a magic black box. It is a state machine with probabilistic nodes, and if you do not constrain it, it will burn budget and time.

Here is how I build agent workflows now, the tools I use, and the one trade-off I accept every time.

## What I mean by an agent workflow

To me, an agent workflow is a directed graph where each node is either an LLM call or a deterministic tool, and edges are conditions that decide what happens next. It is not just a chatbot with memory. It is a program that can reason, act, observe the result, and decide whether to repeat or stop.

I typically cap my workflows at three agents. More than that, and debugging becomes a forensic exercise. Each agent has one job:

1. **Planner** – Breaks the goal into subtasks.
2. **Worker** – Executes tools (search, database query, email draft).
3. **Reviewer** – Checks output against a rubric before the workflow ends.

## My current stack

- **Orchestration:** LangGraph or CrewAI, depending on whether I need fine-grained state control (LangGraph) or faster role-based setup (CrewAI).
- **LLM:** GPT-4o for reasoning, Claude 3 Sonnet for long-context document review.
- **Vector memory:** Pinecone, with a namespace per workflow run so agents do not bleed context between unrelated jobs.
- **Trigger and glue:** n8n for webhooks and cron schedules; custom Python scripts for heavy lifting.
- **Logging:** LangSmith or Arize Phoenix to trace every tool call and token.

I set temperature to 0.2 for worker agents and 0.7 for planner agents. I limit each run to ten steps maximum and three retries per tool failure.

## Step-by-step: how I build one

**Step 1: Define the goal in one sentence.**  
Example: "When a new lead submits our contact form, research their company, score fit from 1 to 10, and draft a personalized outreach email."

**Step 2: Draw the graph on paper before coding.**  
I map nodes as boxes and edges as arrows. I mark every place where the workflow can loop back, and I draw a hard "stop" node after the final review.

**Step 3: Assign tools to specific agents only.**  
The planner does not get a database write tool. The worker does not get a model-selection tool. Limiting tool access prevents the agent from inventing side effects I did not authorize.

**Step 4: Add a human-in-the-middle gate.**  
For anything that sends an email, writes to production, or spends money, I insert an approval node. The workflow pauses, sends me a Slack message with the proposed action, and waits for a yes/no response.

**Step 5: Log token usage per node.**  
I wrap every LLM call in a callback that records input tokens, output tokens, and cost. If one node starts consuming 80 percent of the budget, I know exactly where to optimize.

**Step 6: Test with adversarial inputs.**  
I feed the workflow blank form submissions, fake company names, and URLs that return 404. If the agent hallucinates a fix instead of stopping, I add a validation node before the failure reaches production.

## A concrete example: lead research workflow

I run this workflow on a schedule every morning.

1. **Trigger:** n8
