# AI agent workflows

# How I Build AI Agent Workflows That Run Without Babysitting

The first agent workflow I deployed cost me $87 in a single night because a research loop never hit its stop condition. It kept spawning sub-queries, each one pulling more pages, and none of the steps had a hard ceiling. I woke up to a dashboard full of completed tasks and an API bill that made me rethink everything.

Since then, I have built and maintained several agent workflows that run unattended. Here is the practical structure I use, the tools I rely on, and the one trade-off I accept every time.

## What I mean by an agent workflow

To me, an agent workflow is not a single prompt with a long instruction block. It is a directed graph where language models call tools, inspect the results, and decide what happens next. A chain is linear: input goes in, output comes out. An agent branches. It can loop back, skip steps, or halt based on what it observes.

I separate orchestration from execution. The orchestrator manages state, retries, and timeouts. The agents do the actual reasoning and tool use.

## My stack

I work primarily in Python. My current stack looks like this:

- **LangGraph** for orchestration and state management
- **OpenAI GPT-4o** and **Anthropic Claude 3 Sonnet** as the reasoning models
- **Redis** for checkpoints so a workflow can resume after an interruption
- **PostgreSQL** for logging every tool call, token count, and decision
- **Pydantic** for strict input and output schemas between agents

I avoid giving agents open-ended tool access. Every tool is wrapped with a schema that defines exactly what arguments it accepts and what it returns. If an agent tries to pass a malformed argument, the orchestrator catches it before the tool executes.

## A concrete workflow example

One workflow I run regularly handles research and drafting for technical articles. It has five nodes:

1. **Planner** – receives a topic and outputs five sub-queries as a JSON list.
2. **Searcher** – runs a web search tool for each sub-query, capped at three results per query.
3. **Verifier** – reads the search results and assigns a confidence score from 0.0 to 1.0 for each factual claim.
4. **Writer** – drafts the article only if every claim scores above 0.8.
5. **Publisher** – pushes the final draft to a CMS through an API.

Hard limits I enforce:

- Maximum 10 tool calls per full run
- 300-second timeout per agent step
- Maximum 2 retries per failed step
- Cost target under $0.50 per complete run

If the verifier flags a claim below 0.8 confidence, the workflow routes back to the searcher with a refined query. If it fails twice, the workflow pauses and sends me a Slack message instead of publishing incorrect information.

## Step-by-step implementation

Here is how I put one of these together from scratch.

**Step 1: Define the state schema.**  
I create a TypedDict or Pydantic model that travels between nodes. For the research workflow, the state includes `topic`, `sub_queries`, `search_results`, `claims`, `confidence_scores`, `draft`, and `errors`. Every agent reads from and writes to this shared object.

**Step 2: Build the tools first.**  
Before I write any agent logic, I build and test the tools in isolation. My search tool, for example, accepts a query string and returns a list of dictionaries with `title`, `url`, and `snippet`. I test it with ten different queries to make sure it never returns raw HTML or breaks on special characters.

**
