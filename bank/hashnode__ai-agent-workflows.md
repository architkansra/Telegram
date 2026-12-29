# AI agent workflows

# Building AI‑Agent Workflows That Keep Your Projects Moving

When I first started playing with autonomous agents, I was fascinated by the idea that a little bit of code could orchestrate a whole chain of actions. After a few experiments, I realized that the real power comes from *designing the workflow*—the sequence, conditions, and feedback loops that let an agent act intelligently over time. Below is a recipe that I use in almost every project, from data pipelines to content generation. It’s written with no reference to any particular date or trend, so it should read fresh next time you need it.

---

## 1. Understand the Problem Domain

**Concrete Goal:**  
Start by turning the business objective into a *simple functional specification*. For instance, if you want an agent to generate weekly product summaries, write:  
```
Input: Latest product sales CSV (≈ 200 rows)  
Output: 300‑word summary + 3 key metrics  
```
This clarity will guide every design decision.

---

## 2. Pick Your Core Tools

| Component | Typical Library / Service | Why It Works |
|-----------|--------------------------|--------------|
| LangChain / LlamaIndex | Retrieval‑augmented generation | Handles context windows < 8 K tokens |
| OpenAI GPT‑4o or Anthropic Claude 3 | Text generation | Stable inference, fine‑tuned safety |
| Pinecone / Weaviate | Embedding index | Fast semantic search |
| Pandas / Polars | Data manipulation | Robust CSV/JSON handling |
| FastAPI + Docker | API & container | Easy deployment, isolated env |
| Airflow / Prefect | Workflow orchestration | Handles scheduling, retries |

I usually bundle these into a single Docker image so that the agent can run anywhere.

---

## 3. Create the “Agent” Skeleton

```python
class SalesSummaryAgent:
    def __init__(self, llm, index, df_loader):
        self.llm = llm
        self.index = index
        self.df_loader = df_loader

    def run(self, csv_path: str) -> str:
        # 1️⃣ Load data
        df = self.df_loader(csv_path)
        # 2️⃣ Build prompt
        summary_prompt = self._build_prompt(df)
        # 3️⃣ Run LLM
        return self.llm.generate(summary_prompt)

    def _build_prompt(self, df):
        # Summarise key metrics first
        metrics = df.describe().round(2).to_dict()
        # Pull relevant text from the index
        context = self.index.search(df.head(5).to_json(), k=3)
        return f"""
        Here are the latest sales figures: {metrics}
        Context: {context}
        Write a concise 300‑word summary and highlight three key take‑aways.
        """
```

Things to note:

- **Separation of concerns**: data loading, prompt construction, and LLM call are distinct.
- **Re‑usability**: the same `SalesSummaryAgent` can be reused across pipelines.

---

## 4. Define the Workflow

Using Prefect (you could use Airflow or Dagster—just the same pattern):

```python
from prefect import task, Flow

@task
def load_csv(path: str):
    return pd.read_csv(path)

@task
def index_data(df):
    embeddings = embedder.embed(df['description'].tolist())
    pinecone.index('sales-index').upsert(
        ids=list(df.index), vectors=embeddings
    )

@task
def generate_summary(csv_path: str):
    agent = SalesSummaryAgent(llm, pinecone, load_csv)
    return agent.run(csv_path)

with Flow("weekly-sales-summary") as flow:
    csv = "data/latest_sales.csv"
    # Step 1: Index
    index_data(load_csv(csv))
    # Step 2: Generate
    summary = generate_summary(csv)

flow.run()
```

**Key elements:**

1. **Parallelism** – the indexing step can happen once per batch; the agent step is the downstream task.
2. **Retry logic** – Prefect’s default retry strategy is 3 attempts with exponential back‑off, which is sufficient for transient network hiccups.
3. **Logging** – Each task logs its output size (`df.shape`) and elapsed time; useful when debugging.

---

## 5. Fine‑Tune the Prompt

I found that adding a *few‑shot example* drastically improves consistency:

```text
Example 1:
Input: 2023‑04‑01 sales data
Output: 250‑word summary, key metrics: ...
```

Place the example at the top of the prompt and replace the placeholders with the actual data. Keep the prompt length under 1 k tokens to stay within the model’s context window.

---

## 6. Test and Iterate

- **Unit tests**: mock the LLM to return deterministic results and assert that the output format matches expectations.
- **Integration tests**: run the full flow on a sample CSV and check that the summary string is ≤ 350 words.
- **Performance benchmarks**: measure the time from CSV ingestion to final text; aim for under 30 s for a typical 200‑row file.

---

## 7. Deploy and Monitor

1. **Container**: Build a Docker image with `docker build -t sales-agent .`
2. **Scheduler**: Use cron or Prefect Cloud to trigger the flow every Monday morning.
3. **Observability**: Set up a simple Prometheus exporter that reports:
   - `agent_run_duration_seconds`
   - `llm_api_latency_seconds`
   - `index_query_latency_seconds`

If any metric spikes, an alert can run a quick diagnostics script that checks the embedding index health.

---

## Honest Trade‑Off

> While the architecture above scales nicely for small‑to‐medium datasets, it **does not handle real‑time streaming**. If your use case requires ingesting each row as it arrives and updating the summary on the fly, you’ll need a different pattern (e.g., a stream‑processing engine like Kafka + Faust). In that scenario, the latency of the LLM call becomes a bottleneck that can’t be hidden behind batch indexing.  

---

## Wrap‑Up

By keeping the design modular—data loading, indexing, prompt building, and LLM inference—you can swap components without breaking the whole system. The pattern works for any AI‑agent task that needs to process structured data and output human‑readable text. Build it once, test it thoroughly, and you’ll have a robust workflow that keeps your projects moving forward without needing constant attention.
