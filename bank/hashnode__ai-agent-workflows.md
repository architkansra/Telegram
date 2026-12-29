# AI agent workflows

# AI Agent Workflows

I design AI agent workflows for my online‑earning platform, where each step is built to be repeatable and independent of any calendar marker.

**Tool stack**  
- Python 3.11 with the `requests` library for HTTP calls  
- LangChain for chaining components  
- OpenAI GPT‑4 via the official API (temperature 0.2, max tokens 1500)  
- Pinecone vector store for semantic retrieval (dimension 768)  
- PostgreSQL for persistent results (10 GB dataset)  
- Docker containers (2 CPU cores, 3 GB RAM) orchestrated by Docker‑Compose  

**Workflow outline**  

1. **Trigger definition** – A webhook from the CMS posts a JSON payload containing the article URL and a unique task ID. I store the task ID in a Redis queue for guaranteed delivery.  

2. **Content fetch** – A Python script reads the URL, applies a timeout of 8 seconds, and downloads the HTML. I strip boilerplate using `readability‑lxml`, leaving 1200 tokens of clean text on average.  

3. **Vector retrieval** – The cleaned text is split into 300‑token chunks. Each chunk is embedded with the `text‑embedding‑ada‑002` model and stored in Pinecone. When a new article arrives, I query the index for the top‑3 most similar chunks, returning IDs that map back to the original text.  

4. **LLM call** – Using LangChain’s `ChatOpenAI` wrapper, I compose a prompt that includes the retrieved context (up to 1000 tokens) and asks the model to produce a concise summary plus three actionable points. The request is limited to 1500 tokens total, keeping inference time under 1.2 seconds on my Docker container.  

5. **Parsing and storage** – The response is parsed with a regex that extracts the summary (≈120 tokens) and the three bullet points (≈30 tokens each). I then insert the parsed data into PostgreSQL, linking it to the task ID and the original article URL.  

6. **Notification** – A Slack webhook posts a formatted message containing the summary and a link to the full article. The message includes the task ID for traceability.  

**Performance metrics**  
- Average throughput: 500 tasks per hour (≈8 tasks per minute)  
- Median latency per task: 1.2 seconds (LLM call) + 0.4 seconds (network)  
- Cost per 1 000 tokens: $0.02 (GPT‑4)  

**Limitation / trade‑off**  
I prioritize quality over raw speed by using the 13B GPT‑4 model instead of the 7B variant. This adds roughly 300 ms to each inference and raises the per‑task cost by about 20 %. If I switch to the smaller model, latency drops but the summaries become less precise, especially for nuanced technical articles. The trade‑off is a clear choice between higher accuracy and lower expense.  

By keeping each component modular and stateless, the workflow remains resilient: if the LLM endpoint experiences a temporary outage, the queue holds the tasks until the service recovers, and the same code path processes them without modification. This design lets the system operate continuously, regardless of when the backup article is finally published.
