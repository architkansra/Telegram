# AI agent workflows

# Building AI Agent Workflows That Actually Work: A Practitioner’s Guide

When I first started building AI agents, I treated them like magic boxes. I’d dump a prompt into a function and hope for the best. It worked for simple tasks, but as soon as the workflow got complex—say, fetching data, analyzing it, and then formatting a report—the agents started hallucinating or missing steps.

The shift happened when I stopped thinking about "prompts" and started thinking about "workflows." An AI agent isn’t just a chatbot; it’s a sequence of deterministic steps guided by non-deterministic reasoning. If you want reliability, you need structure.

Here is how I design robust AI agent workflows today, using a stack that balances flexibility with control.

## 1. The Core Philosophy: Deterministic Control Flow

The biggest mistake beginners make is letting the LLM decide *what* to do next without constraints. In a production workflow, you want the code to decide the flow, and the LLM to decide the content.

I use a pattern called **ReAct** (Reasoning + Acting) combined with a strict state machine. The agent doesn’t just output text; it outputs actions.

**The Workflow Structure:**
1.  **Plan:** The agent breaks down the user’s request into sub-tasks.
2.  **Execute:** The agent performs one action (e.g., call a tool, query a database).
3.  **Observe:** The system captures the result of that action.
4.  **Reflect:** The agent decides if the goal is met or if another action is needed.

This loop continues until the task is complete or a maximum iteration limit is reached.

## 2. The Tech Stack I Use

I don’t overcomplicate this. You don’t need a massive enterprise platform. Here is my standard stack:

*   **Orchestration:** I use **LangGraph** (by LangChain) or simple Python state machines. LangGraph is powerful because it allows for cyclic graphs (loops), which are essential for agent reasoning.
*   **LLM Provider:** OpenAI’s GPT-4o or Anthropic’s Claude 3.5 Sonnet. I prefer Claude for longer context windows and lower latency in reasoning tasks.
*   **Tools:** Defined as Python functions with clear docstrings. The LLM needs to know exactly what inputs a tool accepts.
*   **Memory:** I use a simple vector store like **ChromaDB** for short-term memory and a relational database (PostgreSQL) for long-term state.

## 3. Step-by-Step: Building a Research Agent

Let’s build a concrete example: An agent that researches a topic, summarizes findings, and formats them into a Markdown report.

### Step 1: Define the Tools

Tools are the bridge between the AI and the real world. They must be robust.

```python
import requests
import json

def search_web(query: str):
    """Search the web for information. Returns a list of URLs and snippets."""
    # Using a simple API for demonstration
    response = requests.get(f"https://api.freeserp.ai/search?q={query}")
    return response.json()

def read_url(url: str):
    """Fetch the content of a specific URL."""
    response = requests.get(url)
    return response.text[:2000]  # Limit to first 2000 chars for speed
```

### Step 2: Define the Agent’s State

In LangGraph, you define the state explicitly. This is crucial for debugging.

```python
from langgraph.graph import StateGraph, END

class AgentState(TypedDict):
    query: str
    steps: list
    findings: list
    final_report: str
```

### Step 3: Build the Nodes

Each node is a function that processes the state and returns updated state.

**The Planner Node:**
```python
def plan_node(state):
    prompt = f"""
    You are a research assistant. Break down the following query into steps.
    Query: {state['query']}
    Return a list of steps.
    """
    response = llm.invoke(prompt)
    return {"steps": response.content.split("\n")}
```

**The Executor Node:**
```python
def execute_node(state):
    current_step = state['steps'][0]
    # Logic to determine which tool to call based on the step
    if "search" in current_step.lower():
        result = search_web(state['query'])
    elif "read" in current_step.lower():
        result = read_url(current_step)
    else:
        result = "Unknown step"
    
    return {"findings": [result], "steps": state['steps'][1:]}
```

### Step 4: The Loop Condition

The magic happens in the graph definition. You need a conditional edge that checks if there are more steps.

```python
def should_continue(state):
    if state['steps']:
        return "execute"
    return "summarize"

graph = StateGraph(AgentState)
graph.add_node("plan", plan_node)
graph.add_node("execute", execute_node)
graph.add_node("summarize", summarize_node)

graph.set_entry_point("plan")
graph.add_conditional_edges("execute", should_continue, {"execute": "execute", "summarize": "summarize"})
graph.add_edge("plan", "execute")
graph.add_edge("summarize", END)

app = graph.compile()
```

## 4. Handling Errors and Failures

AI agents are not perfect. They will fail. A robust workflow includes error handling.

*   **Retry Logic:** If a tool call fails (e.g., network error), retry up to 3 times.
*   **Fallback Tools:** If the primary search tool fails, fall back to a cached result or a simpler search.
*   **Human-in-the-Loop:** For high-stakes decisions, insert a `human_review` node where the agent pauses and waits for human approval before proceeding.

## 5. One Honest Limitation: Context Window Costs

The biggest trade-off in agent workflows is cost and latency. Every step in the loop sends a request to the LLM. If your workflow has 10 steps, you’re paying for 10 LLM calls.

To mitigate this:
1.  **Minimize Tool Calls:** Only call tools when necessary.
2.  **Use Smaller Models for Planning:** Use a cheaper, faster model (like GPT-4o-mini) for planning and routing, and only use the expensive model (GPT-4o or Claude 3.5) for complex reasoning.
3.  **Cache Results:** If the agent searches for "AI trends 2024" and then "AI trends 2025," cache the first result if the query is similar.

## 6. Testing Your Workflow

Don’t deploy to production without testing. I use **LangSmith** to trace every step of the agent’s execution. This allows me to see exactly where the agent went wrong.

*   **Unit Tests:** Test each tool independently.
*   **Integration Tests:** Test the full workflow with sample inputs.
*   **Edge Cases:** What happens if the LLM returns invalid JSON? What happens if the search returns no results?

## Conclusion

Building AI agent workflows is less about writing clever prompts and more about designing robust systems. By
