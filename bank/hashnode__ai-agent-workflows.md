# AI agent workflows

# Building AI Agent Workflows That Actually Work: A Practical Guide

Most people think AI agents are magic boxes that just "do things." They aren’t. They are deterministic pipelines of logic, data fetching, and state management. If you treat an agent like a black box, it will hallucinate. If you treat it like a workflow engine, it will deliver results.

I’ve spent the last year building custom agent workflows for client operations, and the biggest mistake I see is over-engineering the intelligence and under-engineering the structure. Here is how I build them, the tools I use, and where things usually break.

## The Core Philosophy: Chain of Thought, Not Chain of Guessing

An agent workflow is essentially a directed graph. You have inputs, processing nodes, decision gates, and outputs. The key is to break down a complex task into small, verifiable steps.

Instead of asking an LLM to "Write a marketing strategy," I break it down:
1.  **Input Extraction:** Parse the raw data (URL, keywords, competitors).
2.  **Research Node:** Fetch current data via API or web search.
3.  **Analysis Node:** Compare data against specific criteria.
4.  **Drafting Node:** Generate content based on the analysis.
5.  **Review Node:** Check against constraints (tone, length, keywords).

This structure ensures that if step 3 fails, you don’t have to re-run the entire process. You just re-run the analysis.

## The Tooling Stack

I don’t use a single monolithic framework. I prefer a modular approach. Here is my standard stack:

*   **Orchestration:** **LangGraph** or **Microsoft AutoGen**. I lean toward LangGraph for its explicit state management. It allows me to define cycles and conditional edges, which is crucial for agents that need to loop until a condition is met (e.g., "keep searching until you find 5 relevant sources").
*   **LLM Backend:** **OpenAI GPT-4o** for complex reasoning, **Claude 3.5 Sonnet** for long-context document analysis. I switch based on the task. GPT-4o is faster for code generation; Claude handles large PDFs better.
*   **Memory:** **PostgreSQL** with **pgvector** for semantic search. I store conversation history and retrieved documents in a vector database. This allows the agent to recall past interactions without flooding the context window.
*   **Action Execution:** **LangChain Tools** or custom Python functions. Agents need to *do* things, not just talk. I wrap API calls (Slack, Gmail, Jira) as tools the agent can call.

## A Concrete Example: The "Research-to-Report" Agent

Let’s build a simple workflow: An agent that takes a topic, researches it, and writes a structured report.

### Step 1: Define the State

In LangGraph, I define a state schema. This is critical. The state must include:
*   `topic`: string
*   `search_queries`: list of strings
*   `raw_data`: list of strings
*   `outline`: string
*   `draft`: string
*   `is_complete`: boolean

### Step 2: Build the Nodes

I create separate functions for each step.

```python
def research_node(state):
    # Use a search tool to find 5 sources
    queries = generate_queries(state['topic'])
    results = []
    for q in queries:
        results.append(search_tool(q))
    return {"raw_data": results, "search_queries": queries}

def outline_node(state):
    # Use LLM to create an outline from raw data
    prompt = f"Create an outline for a report on {state['topic']} using this data: {state['raw_data']}"
    outline = llm_call(prompt)
    return {"outline": outline}

def draft_node(state):
    # Write the report based on the outline and data
    prompt = f"Write the report using this outline: {state['outline']} and data: {state['raw_data']}"
    draft = llm_call(prompt)
    return {"draft": draft, "is_complete": True}
```

### Step 3: Define the Edges

I connect these nodes. But here’s the trick: I add a **conditional edge** after the draft node.

*   If `is_complete` is false, loop back to the `research_node` with new queries.
*   If `is_complete` is true, move to the `output_node`.

This loop ensures the agent doesn’t stop until it has enough data. Without this, you get shallow reports.

## The Honest Limitation: Latency and Cost

The biggest trade-off with this approach is **latency**. Each node in the graph is a separate API call. If you have 5 nodes, you’re making 5 calls. Even if each takes 2 seconds, you’re looking at 10+ seconds of wait time for the user.

To mitigate this, I use **parallel execution** where possible. For example, I can run multiple research queries in parallel. But you can’t parallelize everything. The `outline_node` depends on `research_node`, so it must wait.

Also, **cost** adds up. Each call to GPT-4o costs money. If your agent loops 10 times, you’re paying for 10 iterations. I monitor token usage closely and set hard limits on the number of loops. If an agent exceeds 5 loops, I flag it for human review.

## Best Practices I Follow

1.  **Keep Prompts Simple:** Don’t put 500 words of instructions in one prompt. Break them down. Each node should have a clear, single objective.
2.  **Validate Inputs:** Before passing data to the next node, check its format. If `raw_data` is empty, don’t proceed to `outline_node`. Fail fast.
3.  **Use Structured Output:** Force the LLM to return JSON. This makes it easier to parse and pass to the next node. Use tools like `Pydantic` to enforce schema.
4.  **Log Everything:** Every state change should be logged. If an agent fails, you need to know exactly which node failed and what the input was.

## Conclusion

AI agent workflows are not about replacing humans; they are about augmenting human decision-making with automated, repeatable processes. By breaking down complex tasks into small, verifiable steps, you create systems that are transparent, debuggable, and reliable.

Start small. Build one node. Test it. Then add another. Don’t try to build a super-agent on day one. The complexity will kill you. Build a simple, reliable pipeline, and then expand from there.
