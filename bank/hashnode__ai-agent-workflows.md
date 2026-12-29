# AI agent workflows

# Building Reliable AI Agent Workflows

I used to write one long prompt and hope the model followed instructions. It didn't. The first time I gave an LLM access to a search tool and a CRM, it looped for twelve minutes and charged me $38 before I killed the process. That taught me the difference between an LLM call and an agent workflow: a workflow is not a smarter prompt. It is a controlled loop with guardrails, state, and defined exit conditions.

Here is the pattern I use, the tools I run, and the numbers I track.

## What an agent workflow means to me

A single LLM call is stateless. You send text, you get text. An agent workflow wraps that call in a loop where the model can decide which tool to use, observe the result, and decide again. I treat it like a junior analyst with read-only access to a few APIs and a strict time limit.

My standard stack looks like this:

- **Orchestration:** LangGraph (Python)
- **Models:** Claude 3 Haiku for routing, Claude 3 Sonnet for complex reasoning
- **State store:** Redis, with a 24-hour TTL per session
- **Triggers and glue:** n8n for webhooks and cron jobs
- **Tools:** Company website scraper, LinkedIn profile fetcher, internal CRM lookup, email sender

I cap every agent run at four tool-calling steps and a 45-second wall-clock timeout. If it does not finish, it hands off to a human queue.

## A concrete example: qualifying inbound leads

I run this workflow whenever a new contact form submission hits our website. The goal is to turn a name and email into a qualified lead record without manual research.

**Step 1: Trigger.**  
n8n receives the webhook payload and pushes a job into Redis with a unique session ID.

**Step 2: Planner.**  
The routing model reads the lead's email domain and company name. It decides which tools to call in what order. Usually it picks:
1. Website scraper for the company domain
2. LinkedIn lookup for the lead's name
3. CRM check to see if the domain already exists

**Step 3: Executor.**  
The agent calls tools one at a time. After each result, it writes the output back to Redis under the session key. If a tool returns an error, it retries once with a modified query. If it fails twice, it stops and marks the record for manual review.

**Step 4: Evaluator.**  
A second model pass checks whether the collected data meets our qualification threshold (company size, industry, role seniority). If data is missing and steps remain, it loops back to the executor. If not, it writes a summary JSON to the CRM and sends a Slack notification.

**Step 5: Exit.**  
The session key expires in Redis after 24 hours. The workflow never runs indefinitely.

## What the code actually looks like

I keep the graph definition small. Here is a simplified version of the loop I use:

```python
from langgraph.graph import StateGraph, END
from typing import TypedDict, List

class AgentState(TypedDict):
    lead_email: str
    company_domain: str
    collected_data: dict
    step_count: int
    next_tool: str
    finished: bool

def planner(state: AgentState) -> AgentState:
    # LLM decides which tool to call next based on collected_data
    state["step_count"] += 1
    state["next_tool"] = "website_scraper"  # example output from model
    return state

def executor(state: AgentState) -> AgentState:
    # Call the tool, write result to state["
