# AI agent workflows

# Building AI Agent Workflows That Actually Finish

I built my first autonomous agent to compile competitor research. It ran for six hours, burned through $40 in API calls, and never sent a report. The problem wasn't the language model. It was the workflow.

An AI agent workflow is not just a chatbot with extra steps. It is a loop where a model decides which tool to call, interprets the result, and decides what to do next—repeating until a condition is met. Without strict boundaries, that loop can run forever.

Here is the setup I use now, with the exact tools, numbers, and trade-offs I have learned the hard way.

## The stack I rely on

I keep the stack small so I can debug it at 2 a.m. without guessing which layer failed.

- **Orchestration:** LangGraph or CrewAI. I prefer LangGraph when I need explicit state machines; CrewAI when I want role-based agents out of the box.
- **LLM provider:** OpenAI GPT-4 or Anthropic Claude, accessed through their APIs. I never hard-code keys; they live in environment variables.
- **Vector memory:** Pinecone or Weaviate, for storing document chunks the agent can retrieve mid-task.
- **Trigger layer:** n8n or Make. A webhook starts the run when a form is submitted, or a cron schedule fires it weekly.
- **Glue code:** Python scripts that handle retries, timeouts, and output formatting.

## A concrete workflow: research-to-report

This is the exact flow I use for a weekly market briefing. It runs without human intervention once deployed.

### Step 1: Trigger and input validation
An n8n webhook receives a JSON payload with a topic and a date range. A Python step validates that both fields exist. If either is missing, the run stops and logs an error. I do not let the agent guess missing inputs.

### Step 2: Planner agent
A planner LLM receives the topic and breaks it into exactly three subtasks:
1. Find recent company announcements.
2. Extract pricing pages from three competitor sites.
3. Summarize customer sentiment from public reviews.

The planner output is a JSON array. I set temperature to `0.1` here because I want deterministic planning, not creativity.

### Step 3: Worker agents with tool access
Each subtask goes to a worker agent with access to a specific tool set:
- Web search tool (Serper or Tavily)
- Web scraper (Playwright or Scrapy)
- Calculator tool for margin math

I limit each worker to **five tool calls maximum** per subtask. If the answer is not found after five calls, the worker returns "insufficient data" rather than spinning.

### Step 4: Critic agent
A separate LLM reviews the combined output against a rubric:
- Are all three competitors covered?
- Are prices listed as numbers, not ranges?
- Is there a one-sentence summary per competitor?

The critic scores the draft from 1 to 10. I use temperature `0.2` here.

### Step 5: Revision loop
If the score is below `8`, the draft goes back to the writer agent with the critic's comments. The writer can revise up to **three times**. On the fourth failure, the run flags the output for manual review and stops.

### Step 6: Delivery
The final report is formatted as Markdown and posted to a Slack channel and a Notion database. The whole run takes between **90 seconds and four minutes**, depending on how many web pages need scraping.

## Specific numbers I have standardized

- **LLM timeout:** 30 seconds per call. Anything longer usually means a hung request.
- **Retry limit:** 3 retries with exponential backoff
