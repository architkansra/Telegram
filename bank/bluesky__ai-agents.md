# AI agents

## AI Agents

I built my first autonomous agent in a weekend using Python and the OpenAI API. The system was designed to fetch product prices from an e‑commerce site, compare them, and return the best option to the user.

**Step 1 – Define the task**  
I wrote a concise goal statement: “Given a product name, return the lowest price among three major retailers.” This clear objective kept the agent focused and measurable.

**Step 2 – Choose the model**  
I selected the gpt‑4o model for its strong language understanding and moderate cost. The per‑token price was $0.0004, which allowed me to stay within a modest budget for testing.

**Step 3 – Set up the environment**  
I created a virtual environment with Python 3.11, installed the `openai` package version 1.26.0, and added `requests` for HTTP calls. I also installed `langchain` 0.1.2 to handle tool integration.

**Step 4 – Implement the agent**  
Using LangChain’s `Tool` class, I defined three functions:
- `search_price(name)` – sends a GET request to a public price‑comparison API and returns a JSON list.
- `parse_price(json_data)` – extracts the lowest price from the list.
- `report_result(name, lowest_price)` – formats a short sentence for the user.

I then instantiated a `SequentialChain` that called `search_price`, followed by `parse_price`, and finally `report_result`. The chain was wrapped with an `AgentExecutor` that allowed the LLM to decide when to invoke each tool.

**Step 5 – Test and iterate**  
I ran 20 sample queries, each with a different product name. The agent succeeded on 17 of them, giving a success rate of 85 %. Average latency was 480 ms, measured with a simple `time.perf_counter()` wrapper around the whole chain. I observed that the most frequent failure mode was a timeout when the external API responded slowly, so I added a retry logic with a maximum of two attempts.

**Step 6 – Deploy**  
The agent was containerized with Docker, exposing a single HTTP endpoint on port 5000. The container ran on a modest VM with 2 vCPU and 4 GB RAM, consuming about 150 MB of memory during idle periods.

**Limitation and trade‑off**  
The main trade‑off is the reliance on an external price‑comparison API. When the API’s rate limit is reached, the agent cannot complete the task, even though the internal LLM logic remains sound. To mitigate this, I introduced a fallback that returns a “price unavailable” message, but this reduces the overall usefulness for time‑critical queries.

**Key takeaways**  
- A well‑crafted goal statement dramatically improves reliability.  
- Using a framework like LangChain reduces boilerplate and makes tool switching easy.  
- Monitoring latency and adding retry mechanisms prevents silent failures.  
- Budget constraints dictate model selection; cheaper models may increase latency or lower accuracy.

I continue to refine the agent by adding more specialized tools, such as a currency converter and a stock ticker, while keeping the core architecture unchanged. This approach lets me expand functionality without sacrificing the stability that the original design provided.
