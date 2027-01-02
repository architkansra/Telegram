# AI agent workflows

## AI Agent Workflows

When I design an AI agent workflow, I treat it like a small assembly line. Each stage handles a discrete job, passes a compact result to the next stage, and keeps the whole process predictable and maintainable.

### 1. Define the task hierarchy  
I start by listing the concrete output I need – for example, “extract the headline and the first paragraph from a news article and summarize it in 50 words.”  
I then break the task into 3‑4 sub‑steps:  

1. **Prompt engineering** – craft a concise instruction for the language model.  
2. **Data retrieval** – fetch the raw article text.  
3. **Model inference** – run the prompt through the LLM.  
4. **Response formatting** – trim or reshape the output to meet the exact word count.

### 2. Choose the tooling stack  
- **Programming language:** Python 3.11 (stable, wide library support).  
- **Orchestration:** LangChain (v0.2.x) for chaining components and managing memory.  
- **LLM provider:** OpenAI GPT‑4 API (pay‑per‑token, reliable performance).  
- **Database for intermediate state:** PostgreSQL (stores retrieved text and intermediate prompts).  
- **Containerization:** Docker (ensures the same environment on any host).  
- **CI/CD:** GitHub Actions (runs unit tests on every push).

### 3. Implement each stage with concrete steps  

**Prompt engineering**  
I write a prompt template that looks like:  

```
You are a concise summarizer. Read the following article text and output a 50‑word summary that captures the main event, the key participants, and the outcome. Do not add commentary.
```

I keep the token count under 150 tokens to stay within the free tier and avoid unnecessary cost.

**Data retrieval**  
I use the `requests` library to call a news API (e.g., NewsAPI). The request returns JSON with a `content` field containing the article body. I store the raw text in a PostgreSQL table and note the article ID for traceability. Typical fetch time: 0.8 seconds.

**Model inference**  
I wrap the call in a LangChain `LLMChain`. The chain sends the prompt plus the retrieved text (up to 2000 tokens) and receives the model’s response. I limit each call to 2 seconds of wall‑clock time; if the response exceeds this, I abort and retry once.

**Response formatting**  
A simple Python function checks the word count. If the summary is over 55 words, I truncate; if under 45, I request a re‑run with a tighter instruction. This step uses the `textwrap` module and runs in <0.1 seconds.

### 4. Test and iterate  
I create a small test suite with `pytest`. Each test feeds a known article fixture, runs the full chain, and asserts that:  

- The summary length is between 45 and 55 words.  
- The output contains the expected entities (checked via simple string search).  
- No exception is raised.

Running the suite on my laptop takes about 3 minutes for a batch of 10 articles. I record the average cost per run: roughly $0.02 (150 tokens × $0.0002 per token).

### 5. Deploy and monitor  
I containerize the workflow with a `Dockerfile` that copies the source, installs dependencies, and sets the entrypoint to a Flask API. The API exposes a single endpoint `/summarize`
