# AI agent workflows

# Designing AI Agent Workflows That Execute Unattended

I built my first autonomous agent to scrape and summarize competitor pricing pages. It ran for six hours, hit a CAPTCHA, and burned through $40 in API tokens before I woke up. That experience taught me the difference between a chatbot that answers questions and an agent workflow that executes tasks without constant supervision.

An agent workflow is a loop: the system perceives a goal, plans a sequence of steps, acts on those steps using tools, observes the result, and repeats until the goal is met or a stop condition triggers. The difference between a demo and something you can leave running overnight is how you handle failure, cost, and boundaries.

## The workflow skeleton I use

Every agent I deploy follows the same four-part structure.

**1. Goal definition with hard constraints**
I write the goal as a single sentence, then add constraints in plain language. Example: "Research three cloud providers, compare their object-storage pricing, and save a Markdown report to `/reports/`. Do not make purchases. Do not execute shell commands. Stop after eight tool calls."

**2. Tool inventory**
I give the agent a small, explicit toolset rather than a kitchen sink. For a research agent, that might be:
- Web search (returns snippets and URLs)
- Fetch page (returns extracted text, max 4,000 characters per page)
- Write file (appends to a local Markdown file)
- Read file (checks existing output)

Each tool has a timeout. I set web search to 15 seconds and page fetch to 20 seconds. If a tool hangs, the agent moves to error handling instead of blocking forever.

**3. The execution loop**
The loop looks like this in pseudocode:

```
while not goal_met and step_count < max_steps:
    plan = llm.plan(goal, memory, available_tools)
    result = execute(plan.tool, plan.arguments)
    memory.append(observation(result))
    step_count += 1
```

I cap `max_steps` at 10 for most tasks. If the agent hasn't finished by then, it hands off to a human or writes a partial report.

**4. Error handling and escalation**
Failed steps get two automatic retries with exponential backoff. On the third failure, the agent logs the error, appends "BLOCKED: <reason>" to the output file, and stops. For any action that writes data or sends a message, I require a human-in-the-loop approval step. The agent proposes; a person confirms.

## A concrete example

I recently set up a workflow to monitor documentation changes for a library we use. The agent runs on a schedule and does the following:

1. Fetch the changelog page (tool: fetch page).
2. Extract version numbers and dates (tool: regex parser).
3. Compare against the last known version stored in a SQLite table.
4. If a new version exists, draft a summary and post it to a Slack channel (tool: Slack API, requires approval).
5. Update the SQLite table with the new version.

The whole thing is written in Python. I use LangChain for the agent orchestration layer, Anthropic's Claude for planning, and PostgreSQL for persistent memory. The agent runs inside a Docker container with a 256 MB memory limit. If it exceeds that, the container restarts and the next run picks up from the database.

## Cost controls I actually enforce

Unattended agents can spend money while you sleep. I enforce three limits:

- **Token budget per run:** I estimate the average cost of a completed run and set a hard stop at 3x that amount. If the LLM context window balloons because the agent keeps re-reading long pages, the run aborts.
- **Tool call
