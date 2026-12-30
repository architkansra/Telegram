# AI agent workflows

# AI Agent Workflows

I design AI agent workflows that automate repetitive tasks across multiple services. The process begins with a single‑sentence objective, such as “summarize client emails and extract action items.” I then select a language model endpoint; I use the OpenAI GPT‑3.5‑turbo API, which costs $0.002 per 1,000 tokens and returns responses in under 1 second for typical prompts.

Next, I build a prompt template that includes placeholders for context variables. For the email‑summarization task, the template looks like:

```
You are an assistant. Read the following email body: {email_body}.
Identify the main topic, list up to three action items, and output a JSON object with keys "summary", "actions", and "confidence".
```

I store the template in a JSON file and load it at runtime. To connect the model with external tools, I use LangChain in Python. The agent chain consists of three components:

1. **LLM** – the GPT‑3.5‑turbo call wrapped by a `ChatOpenAI` wrapper.
2. **Tool** – a custom function `search_knowledge_base(query)` that queries a vector store hosted on Pinecone; it returns the top two relevant passages.
3. **Memory** – a `ConversationBufferMemory` that keeps the last three exchanges to preserve context.

My typical workflow runs on a machine with 128 GB RAM, a 4‑core Intel Xeon CPU, and Docker containers for isolation. I allocate 2 GB of RAM per container and set the Docker restart policy to “always.” After writing the code, I run a test suite that feeds 500 synthetic email bodies and verifies that the JSON output matches the expected schema in 98 % of cases.

Deployment is straightforward: I push the Docker image to a private registry, then launch the container on a cloud VM with 8 vCPU and 32 GB RAM. The service listens on port 8080, and I expose a REST endpoint that accepts a POST request with the email body in the payload. Response latency averages 1.3 seconds, and monthly usage stays below 10 million tokens, keeping costs under $20.

A concrete step I follow for monitoring is to pipe logs to Elasticsearch and set up a Kibana dashboard that alerts me when the error rate exceeds 2 % or when average latency surpasses 2 seconds. I also run a daily cron job that checks the token balance and automatically tops up the API key if needed.

**Limitation and trade‑off**  
The main trade‑off is between response quality and operational cost. When I increase the temperature to 0.8 and request more detailed reasoning, the confidence scores improve, but token consumption rises by roughly 30 %, pushing monthly expenses toward the $30 threshold. Conversely, lowering the temperature to 0.2 reduces cost but sometimes yields overly concise summaries that miss nuanced action items. I accept this compromise because the workflow’s primary goal — reliable extraction of actionable items — remains met within the budget constraints.
