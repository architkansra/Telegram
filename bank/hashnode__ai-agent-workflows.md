# AI agent workflows

# Building Reliable AI Agent Workflows: A Hands‑On Guide

I’ve spent countless hours stitching together autonomous agents that can plan, execute, and adapt without human nudges. The process feels a lot like setting up a small factory: raw inputs arrive, machines (the agents) transform them, and the output is either shipped downstream or fed back for re‑processing. Below is the exact workflow I use, the tools that keep everything humming, and the one hard truth you’ll have to accept when you scale.

---

## 1. Define the Problem in Concrete Terms  

Before any code touches an LLM, I write a **Problem Specification Sheet** (PSS). It is a single‑page markdown file that contains:

| Field | Example |
|-------|---------|
| **Goal** | Summarize a 50‑page research PDF and extract actionable recommendations. |
| **Input format** | PDF, plain‑text, or URL. |
| **Output format** | JSON with `summary`, `key_points`, and `action_items`. |
| **Success metric** | > 85 % overlap with a human‑written reference (BLEU‑like score). |
| **Constraints** | Max 2 seconds per API call, total cost < $0.02 per document. |

Having a PSS forces me to think about **what** the agent must achieve, not **how** it will achieve it. The downstream steps all reference this sheet.

---

## 2. Choose the Core Engine  

I usually pick one of two models:

| Model | Token limit | Cost per 1 k tokens* | Typical latency |
|-------|-------------|----------------------|-----------------|
| **gpt‑4‑turbo** | 128 k | $0.03 | ~800 ms |
| **claude‑3‑opus** | 200 k | $0.04 | ~650 ms |

\*Prices are illustrative; actual rates vary per provider.  
I favor the model with the **higher token window** when the task needs to keep large context (e.g., summarizing long documents). If cost is the primary driver, I drop to a cheaper model and compensate with smarter chunking (see Section 4).

---

## 3. Scaffold the Agent with a Framework  

I build the skeleton using **LangChain** because it gives me:

1. **Prompt templates** that can be rendered on‑the‑fly.
2. **Memory abstractions** (`ConversationBufferMemory`, `ConversationSummaryMemory`).
3. **Tool integration** (`tool_use` pattern, HTTP request wrappers).

```python
from langchain import LLMChain, PromptTemplate
from langchain.memory import ConversationSummaryMemory
from langchain.llms import OpenAI

# Prompt template that enforces JSON output
prompt = PromptTemplate(
    input_variables=["document"],
    template="""
You are a concise analyst. Read the following text and output a JSON object with:
- "summary": a 3‑sentence overview,
- "key_points": a list of up to 5 bullet points,
- "action_items": a list of concrete next steps.

Return ONLY valid JSON. Do not add explanations.

Text:
{document}
"""
)

chain = LLMChain(
    llm=OpenAI(model="gpt-4-turbo"),
    prompt=prompt,
    memory=ConversationSummaryMemory(llm=OpenAI(model="gpt-4-turbo"))
)
```

The **memory** layer ensures the agent can recall prior interactions across multiple calls—essential when a task is split into chunks.

---

## 4. Chunk, Process, and Re‑assemble  

Long inputs exceed the model’s token window. My approach is deterministic:

| Step | Action | Tool |
|------|--------|------|
| **Chunking** | Split PDF into 4 k‑token slices using `pypdf2` and `tiktoken`. | `pdfminer.six`, `tiktoken` |
| **Parallel processing** | Fire off a separate LLM request per slice (max 5 concurrent workers). | `concurrent.futures.ThreadPoolExecutor` |
| **Merge** | Feed each slice’s JSON into a second‑stage “synthesizer” chain that deduplicates and orders items. | LangChain again, with a *merge* prompt. |

```python
def synthesize(responses: List[dict]) -> dict:
    merge_prompt = PromptTemplate(
        input_variables=["chunks"],
        template="""
You have received several JSON fragments from different sections of a document.
Combine them into a single, coherent JSON object respecting the original schema.
Eliminate duplicate points and preserve the original order of appearance.

Fragments:
{chunks}
"""
    )
    merge_chain = LLMChain(llm=OpenAI(model="gpt-4-turbo"), prompt=merge_prompt)
    return merge_chain.run(chunks="\n".join(map(json.dumps, responses)))
```

The **synthesizer** guarantees a single, well‑formed output regardless of how many slices you processed.

---

## 5. Add External Tools (When Needed)  

If the task calls for up‑to‑date information (e.g., checking a stock ticker) I wrap a small **Tool** around a REST endpoint:

```python
from langchain.tools import BaseTool
import requests

class StockPriceTool(BaseTool):
    name = "stock_price"
    description = "Fetches the latest price for a given ticker symbol."

    def _run(self, ticker: str) -> str:
        resp = requests.get(f"https://api.example.com/price/{ticker}")
        resp.raise_for_status()
        return str(resp.json()["price"])
```

The agent can now invoke `stock_price` inside its reasoning chain. I keep the tool sandboxed to avoid unwanted side effects.

---

## 6. Evaluate and Iterate  

I run two automated checks after each run:

| Check | Implementation |
|-------|----------------|
| **Schema validation** | `jsonschema.validate` against a pre‑defined schema. |
| **Similarity score** | Compute `rouge_l` against a human reference using `rouge_score`. |

If the similarity falls below 0.85, I trigger a **re‑run** with an adjusted temperature (e.g., 0.4 → 0.2) and a higher `max_tokens` limit. The whole loop is orchestrated by a simple Airflow DAG, but a cron job works just as well for low volume.

---

## 7. Deploy as an API  

I expose the workflow behind a **FastAPI** endpoint:

```python
from fastapi import FastAPI, UploadFile
app = FastAPI()

@app.post("/process")
async def process(file: UploadFile):
    pdf_bytes = await file.read()
    result = run_workflow(pdf_bytes)   # all steps from 2‑6
    return result
```

The endpoint returns a
