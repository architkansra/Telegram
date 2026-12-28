# AI agent workflows

# How I Build AI Agent Workflows That Run Without Babysitting

I started using AI agents to automate a research digest. The first version crashed halfway through every run. The second version cost more than the writer I was trying to replace. After a few broken executions, I settled on a pattern that works.

Here is the framework I use, with the exact pieces I plug in and the one trade-off I accept.

## What I mean by an agent workflow

An agent workflow is not a single prompt. It is a loop where a model decides the next step, calls a tool, reads the result, and decides again until the goal is met or a limit is hit.

I separate the system into four layers:

1. **Orchestrator** — the model that plans and routes.
2. **Workers** — smaller prompts that do one job each, such as search, summarize, or format.
3. **Memory** — a place to store context so the agent does not forget what it already did.
4. **Guardrails** — hard limits on steps, cost, and time so a run cannot spiral.

## My four-step build process

### Step 1: Define the goal and the stop condition

Before I write any code, I write down the exact output and the exact moment the agent should stop.

Bad goal: "Research this topic."
Good goal: "Find three recent sources on the topic, summarize each in under 100 words, and output a markdown table with title, URL, and one-sentence takeaway. Stop after five search attempts or after three successful summaries."

I also set a maximum number of loop iterations. I usually cap it at ten. Without this, an agent can keep refining forever and burn through tokens.

### Step 2: Pick the tools

I use a small, repeatable stack:

- **Orchestration:** LangChain or CrewAI, depending on whether I need fine-grained control (LangChain) or a faster role-based setup (CrewAI).
- **Search:** Serper or Tavily for web results.
- **Memory:** Supabase or a simple JSON file for short-term context.
- **Runner:** A Python script executed by a cron job or a lightweight serverless function.

I keep the stack boring. The more moving parts, the more places for an agent to get stuck.

### Step 3: Build the plan-act-observe loop

Every agent I build follows the same loop:

1. **Plan:** The orchestrator reads the goal and memory, then picks the next worker.
2. **Act:** The worker runs a tool, such as a search API or a summarization prompt.
3. **Observe:** The result goes back into memory.
4. **Decide:** The orchestrator checks if the goal is met. If not, it returns to step 1.

Here is a simplified version of the loop I write:

```python
max_steps = 10
step = 0
memory = []

while step < max_steps:
    next_action = orchestrator.decide(goal, memory)
    
    if next_action == "FINISH":
        break
    
    result = worker.execute(next_action)
    memory.append(result)
    step += 1

return format_output(memory)
```

I add a try/except block around every tool call. If a search API fails, the agent logs the error and tries a different worker instead of hanging.

### Step 4: Add guardrails before you deploy

I never let an agent run unattended without three limits:

- **Step cap:** Ten iterations maximum.
- **Cost cap:** I track token usage per run and kill the job if it passes a dollar threshold I set in advance.
- **Human gate:** For anything that sends email, writes to a database, or publishes content, I require an approval step. The agent drafts
