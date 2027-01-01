# AI agent workflows

# Building Reliable AI Agent Workflows: A Practitioner’s Guide to Orchestration

When I first started experimenting with AI agents, I treated them like magic boxes. I’d throw a prompt in, and hope for a coherent output. It worked for simple chatbots, but it fell apart the moment I tried to build something that actually *did* work—like an agent that could read an email, extract the intent, query a database, and draft a response. The problem wasn’t the model; it was the lack of structure.

An AI agent workflow isn’t just a prompt. It’s a deterministic sequence of steps where the AI acts as the brain, but the code acts as the nervous system. If you want your agents to be reliable enough for production, you need to stop thinking in terms of "conversations" and start thinking in terms of "pipelines."

Here is how I structure agent workflows to ensure they don’t hallucinate their way into failure, along with the specific tools I use and the one trade-off you have to accept.

## 1. The Core Philosophy: Separation of Concerns

The biggest mistake beginners make is letting the LLM do everything. You shouldn’t ask an LLM to parse JSON, make an HTTP request, and format the final answer all in one go. It’s inefficient and error-prone.

Instead, I break workflows into three distinct layers:

1.  **The Orchestrator (Code):** This is your Python or Node.js script. It manages state, handles errors, and decides *which* tool to call next. It doesn’t generate the creative content; it directs the flow.
2.  **The Reasoning Engine (LLM):** This is the model (like GPT-4o or Claude 3.5 Sonnet). It interprets natural language, extracts entities, and makes decisions based on context.
3.  **The Tools (APIs):** These are specific functions the agent can call, such as `search_web`, `query_database`, or `send_email`.

By separating these, you can swap out the LLM without rewriting your entire application logic, and you can debug the code independently of the model’s output.

## 2. Choosing Your Framework

You don’t need to build everything from scratch. Over the past year, I’ve tested several frameworks, and two stand out for different use cases.

### Option A: LangGraph for Complex State Management
If your agent needs to remember context over a long conversation or has a complex decision tree (e.g., "If the user is angry, escalate to human; otherwise, try solution A, then B"), LangGraph is the best choice.

*   **Why I use it:** It treats the workflow as a graph. Nodes are the LLM calls or tool executions, and edges are the conditions for moving between them.
*   **Concrete Detail:** I use `langgraph` with `langchain`. The key feature is `checkpointing`. If the agent crashes mid-execution, you can resume from the exact last step without losing state. This is crucial for long-running tasks.
*   **Tooling:** I pair it with `langsmith` for tracing. You can see exactly which token was generated and which tool was called at each step.

### Option B: LlamaIndex for Data-Centric Agents
If your agent’s primary job is to retrieve information from your own documents (RAG), LlamaIndex is often more intuitive than LangChain.

*   **Why I use it:** It has superior indexing capabilities for unstructured data. I use its `QueryEngine` interface to wrap my custom retrieval logic.
*   **Concrete Detail:** I index PDFs and Markdown files using `LlamaParse` (which handles complex layouts better than standard OCR). Then, I use a `RouterQueryEngine` to decide whether to use semantic search or keyword search based on the query type.

## 3. Building the Workflow: A Step-by-Step Example

Let’s build a simple "Customer Support Triage" agent. The goal: read an incoming email, classify the urgency, and draft a response.

### Step 1: Define the Tools
First, define the functions the agent can call. In LangChain, this looks like:

```python
from langchain_core.tools import tool

@tool
def check_ticket_status(ticket_id: str) -> str:
    """Check the status of a support ticket."""
    # Connect to your CRM API here
    return f"Ticket {ticket_id} is currently in 'Pending' status."

@tool
def draft_response(customer_name: str, issue: str, tone: str) -> str:
    """Draft a response email."""
    # This could call an LLM or just format a template
    return f"Hi {customer_name}, we are looking into {issue}. Best, Support."
```

### Step 2: Create the Graph
In LangGraph, you define nodes for each step:

1.  **Input Node:** Receive the email text.
2.  **Classifier Node:** Use an LLM to extract `ticket_id`, `customer_name`, and `urgency`.
3.  **Decision Node:** If `urgency` is "high," route to `escalate`. Otherwise, route to `draft`.
4.  **Tool Node:** Call `check_ticket_status` or `draft_response`.
5.  **Output Node:** Return the final response.

### Step 3: Add Human-in-the-Loop (Optional but Recommended)
For critical actions, I always add a human approval step. In LangGraph, this is done using `interrupt_before=["draft_response"]`. The agent pauses, waits for a human to approve the draft, and then resumes. This prevents the agent from sending a weird email to a VIP client.

## 4. Concrete Numbers and Costs

Let’s talk about the real cost of running these workflows.

*   **Latency:** A simple RAG query takes about 2–3 seconds. A complex multi-step agent with 5 tool calls can take 10–15 seconds. If you need sub-second responses, you must cache tool outputs. I use `Redis` to cache tool results for 5 minutes. If the same tool is called again within that window, the agent skips the LLM call and uses the cached result, cutting latency by 80%.
*   **Cost:** Using GPT-4o for every step is expensive. I’ve found that using a smaller model like `Mistral 7B` for classification tasks reduces cost by 90% with negligible accuracy loss. I reserve GPT-4o only for the final response generation.
*   **Token Usage:** A typical triage workflow uses about 2,000–3,000 tokens per request. At current pricing, that’s roughly $0.01–$0.02 per interaction. If you have 10,000 interactions a day, that’s $100–$200 daily. Not trivial.

## 5. The Honest Limitation: Non-Determinism

Here’s the trade-off you must accept: **AI agents are non-deterministic.**

Even with the same prompt and inputs, the LLM might choose a slightly different tool or format the output differently. This means your workflow must be idempotent. If the agent calls `create_order` twice, your backend must handle that gracefully.

I solve this by:
1.  **Using unique IDs:** Every tool call includes a unique request ID.
2.  **Validating
