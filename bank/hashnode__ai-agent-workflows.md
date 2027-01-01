# AI agent workflows

# Building Reliable AI Agent Workflows Without Over-Engineering

I spent three months automating a competitor-research task with an AI agent before I realized the workflow was failing because of one missing step: a hard stop condition. The agent would keep searching, summarizing, and searching again until it hit the token limit, producing a decent report but costing four times what I budgeted.

That taught me the difference between an LLM call and an agent workflow. A single prompt is stateless. A workflow is a loop with memory, tools, and decision points. Here is how I build them now.

## What I mean by an AI agent workflow

An AI agent workflow is a sequence where an LLM decides which tool to call, executes that tool, observes the result, and decides whether to continue or finish. I separate the logic into four parts:

1. **Trigger** – an event that starts the run (a webhook, a scheduled cron, or a new row in a database).
2. **Planner** – the LLM that reads the goal and picks the next tool.
3. **Executor** – the code that runs the tool and returns raw output.
4. **Router** – logic that checks the output and either loops back to the planner or ends the workflow.

Without a router, you have a chatbot. With one, you have a workflow.

## A concrete workflow I run

I use this setup to monitor competitor pricing pages and send a summary to Slack.

**Tools and stack**
- **Orchestration:** LangGraph (Python)
- **LLM:** GPT-4o via the OpenAI API
- **Search:** Serper.dev API
- **Scraping:** Playwright headless browser
- **Memory:** Postgres with pgvector for storing past snapshots
- **Notifications:** Slack incoming webhook
- **Scheduling:** n8n cron trigger

**The flow**
1. n8n fires every Monday at 09:00 UTC with a list of five competitor URLs.
2. LangGraph receives the list and initializes a state object with `urls`, `findings`, and `iteration_count`.
3. The planner LLM picks the first URL and chooses a tool: `scrape_page` or `search_pricing`.
4. Playwright scrapes the page. The LLM extracts pricing tiers and stores them in Postgres.
5. The router compares the new price to the stored snapshot. If it changed, the planner drafts a Slack message. If not, it moves to the next URL.
6. After all URLs are processed, the workflow sends one Slack message and sets `iteration_count` to zero.

**Numbers I track**
- Average runtime: 45 seconds per full run
- Tool calls per run: 12
- Average cost: $0.18 per run
- First-pass success rate: 80% (the rest need one retry)
- Max retries before human alert: 3

## How I implement it step by step

**Step 1: Define the state schema**
I use a TypedDict in Python that holds everything the workflow needs between steps.

```python
class AgentState(TypedDict):
    urls: list[str]
    current_index: int
    findings: list[dict]
    iteration_count: int
    error: str | None
```

**Step 2: Build the planner node**
The planner receives the state and returns the next tool name and arguments. I constrain it with a JSON schema so it cannot invent tools.

```python
def planner(state: AgentState) -> dict:
    prompt = f"""
    Goal: Extract pricing from {state['urls'][state['current_index']]}
    Available tools: scrape_page, search_pricing, send_slack
    Current iteration: {state['iteration_count
