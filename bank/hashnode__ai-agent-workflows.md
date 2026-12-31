# AI agent workflows

# Building Efficient AI Agent Workflows

I’ve spent the last several years turning scattered experiments into repeatable, scalable AI agent pipelines. Below is a step‑by‑step guide that captures the concrete choices I make, the tools I rely on, and a candid look at what still needs tweaking.

---

## 1. Define the Agent’s Purpose

Before any code is written, ask:

| Question | Why it matters | Example |
|----------|----------------|---------|
| What problem does the agent solve? | Avoids “feature creep.” | A customer‑support chatbot that answers FAQ queries in 90 % of cases. |
| Who is the user? | Determines data privacy & UI. | Internal devs vs. external clients. |
| What success metrics will you track? | Gives you a way to iterate. | Average resolution time, user satisfaction score. |

Write a one‑page *Agent Charter* that answers these questions. Keep it in the same repo as the code so the charter evolves with the codebase.

---

## 2. Choose a Base Model & Prompt Template

| Component | Recommended Options | Why |
|-----------|---------------------|-----|
| Language Model | OpenAI GPT‑4o, Anthropic Claude‑3.5, or Llama‑3 70B (self‑hosted) | Balance of cost, latency, and capability. |
| Prompt Template | Structured JSON or “system‑assistant‑user” chain | Enables easy swapping of instructions. |
| Embedding Model | OpenAI text‑embedding‑3-large or Cohere Embedding v3 | Needed if you’ll do similarity search. |

**Concrete Prompt Skeleton**

```json
{
  "system": "You are an expert help desk assistant. Use concise, friendly language.",
  "user": "Query: {query}\nContext: {context}"
}
```

Fill `{query}` with the user’s question and `{context}` with the top‑3 retrieved documents. Store the template as a `.json` file and load it with `json.load()`.

---

## 3. Build a Retrieval Engine (Optional)

If the task requires grounding in documents:

1. **Indexing**  
   ```bash
   pinecone index create --name helpdesk-index --dimension 1536
   ```
   Use Pinecone, Weaviate, or a local FAISS index.

2. **Embedding**  
   ```python
   embeddings = embedder.encode(docs, batch_size=64)
   pinecone.upsert(vectors=embeddings)
   ```

3. **Querying**  
   ```python
   query_vec = embedder.encode([query])
   results = pinecone.query(query_vec, top_k=3)
   context = "\n\n".join([r.metadata["text"] for r in results.matches])
   ```

---

## 4. Orchestrate with a Workflow Engine

I prefer **Prefect** for its simplicity and rich scheduling:

```python
from prefect import Flow, task

@task
def fetch_context(query: str) -> str:
    # Pinecone lookup
    ...

@task
def generate_response(context: str, query: str) -> str:
    prompt = load_prompt_template()
    prompt["user"]["query"] = query
    prompt["user"]["context"] = context
    return llm.complete(prompt)

with Flow("Helpdesk Agent") as flow:
    user_query = "My password reset link is not working."
    ctx = fetch_context(user_query)
    answer = generate_response(ctx, user_query)

flow.run()
```

Run the flow on demand or schedule it:

```bash
prefect orion start
prefect deployment apply flow.yaml
prefect deployment schedule --interval 1h
```

---

## 5. Deploy as a Web Service

Wrap the Prefect flow in a FastAPI endpoint:

```python
from fastapi import FastAPI, HTTPException
from prefect import Flow, Task

app = FastAPI()

@app.post("/ask")
async def ask(query: str):
    try:
        result = flow.run(parameters={"user_query": query})
        return {"answer": result.result["answer"]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

Containerise with Docker:

```dockerfile
FROM python:3.11-slim
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Deploy to any cloud provider or a local Kubernetes cluster.

---

## 6. Monitor & Iterate

| Metric | Tool | Threshold |
|--------|------|-----------|
| Latency | Prometheus + Grafana | < 2 s |
| Cost per query | Cloud billing dashboards | <$0.02 |
| Accuracy | Manual review on 10 % random sample | > 90 % correct answers |

Set up alerts:

```yaml
groups:
  - name: latency
    rules:
      - alert: HighLatency
        expr: http_request_duration_seconds{job="helpdesk"} > 2
```

---

## 7. Honest Trade‑Off

**Limitation**: The current retrieval‑augmented pipeline can add 0.5 s of latency per query due to embedding and index lookup. If ultra‑low latency is mandatory, consider pre‑computing context or using a smaller embedding model, but you’ll pay a small price in answer quality.

---

## 8. Quick Checklist

- [ ] Agent Charter defined
- [ ] Prompt template stored in repo
- [ ] Retrieval engine set up (if needed)
- [ ] Workflow orchestrated with Prefect
- [ ] FastAPI endpoint containerised
- [ ] Monitoring dashboards and alerts in place
- [ ] Cost‑budgeting configured

Follow this flow, tweak the numbers to your environment, and you’ll have a robust AI agent that stays relevant for years. Happy building!
