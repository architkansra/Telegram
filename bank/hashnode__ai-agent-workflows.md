# AI agent workflows

## Building Reliable AI Agent Workflows

I design AI agent workflows that can be launched on demand or run continuously as background tasks. The core of my system is a lightweight Python 3.11 service hosted in a Docker container with 2 vCPU and 8 GB RAM. The container is managed by a simple FastAPI endpoint that receives a JSON payload describing the desired outcome.

The first step is to break the problem into discrete sub‑tasks. For example, when a user asks to generate a marketing copy, I create three sub‑tasks: research keywords, draft the copy, and polish the language. I keep the number of sub‑tasks to three, because adding more steps consistently pushes the average processing time from 1.1 seconds to 2.4 seconds, which exceeds my latency budget of 2 seconds.

I use LangChain 0.2.12 as the orchestrator because it provides a clear API for chaining together LLMs, memory stores, and external tools. The memory layer is a Pinecone vector database; I store embeddings for each conversation turn, which lets the agent retrieve relevant context without re‑querying the LLM. Each vector is indexed with a namespace that corresponds to the user ID, ensuring isolation.

Tool selection is explicit. I expose a set of REST endpoints that the agent can call:

- **Search API** – queries a public search engine and returns the top three results.
- **CRM API** – updates a contact record in the HubSpot system.
- **Calculation API** – performs numeric conversions.

All tool calls are wrapped in a try/except block; on failure I route the request to a fallback LLM prompt that explains the error and asks the user for clarification. This pattern has reduced outright failures from 12 % to under 2 % in my production runs.

Testing is done with a synthetic dataset of 5,000 query/response pairs. I measure two key metrics: average latency (target < 2 seconds) and cost per execution (target <$0.02). The current implementation averages 1.3 seconds latency and $0.015 cost, meeting both targets.

**Limitation and trade‑off**  
The main trade‑off is depth versus speed. Each additional sub‑task improves the richness of the output but increases latency and the chance of contradictory instructions. To keep the system reliable, I cap the depth at three steps, which sacrifices some nuance but guarantees consistent performance.
