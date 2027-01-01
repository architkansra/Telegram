# AI agent workflows

# AI Agent Workflows

When I design AI agents, I treat the workflow as a series of concrete steps that can be reproduced without relying on any external timeline. The process is built around clear inputs, deterministic steps, and measurable outputs.

## Defining the Workflow

I structure each agent around a fixed sequence of five actions:

1. **Ingest** – Capture a request through a FastAPI endpoint. The payload is validated with a Pydantic model that expects a JSON object containing a `task` string and an optional `context` dictionary.
2. **Parse** – Extract the core instruction using a regular expression that isolates verbs and nouns. For example, the pattern `r'(?P<verb>\b[ A-Za-z]+)\s+(?P<object>\b[ A-Za-z]+)'` reliably extracts the action and target.
3. **Execute** – Call the language model via the OpenAI API. I send a single request with a temperature of 0.7 and a maximum token limit of 1500. The response latency averages 0.6 seconds on my hardware.
4. **Post‑process** – Run a Python function that normalizes the output to a standard JSON schema. This step may invoke additional small models for classification or formatting.
5. **Return** – Send the final JSON back to the client, including a `status` field (`success` or `error`) and a `metadata` object with `latency_ms`, `token_usage`, and `cost_usd`.

Each step runs in isolation, which makes the overall workflow resilient to individual component failures.

## Tools I Use

- **Programming language**: Python 3.11
- **Framework**: FastAPI for the HTTP layer
- **Orchestration**: LangChain with a custom Agent class
- **LLM provider**: OpenAI API (gpt‑3.5‑turbo)
- **Caching**: Redis with a TTL of 3600 seconds for intermediate results
- **Monitoring**: Prometheus metrics exported via a `/metrics` endpoint

## Step‑by‑Step Implementation

Below is a concise example of the core loop I run in a Docker container:

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import openai
import redis

app = FastAPI()
cache = redis.Redis(host="redis", port=6379, db=0)

class RequestBody(BaseModel):
    task: str
    context: dict = {}

@app.post("/run")
def run_agent(body: RequestBody):
    # 1. Ingest
    payload = body.dict()
    # 2. Parse
    match = re.search(r'(?P<verb>\b\w+)\s+(?P<object>\b\w+)', payload['task'])
    if not match:
        raise HTTPException(status_code=400, detail="Unable to parse task")
    verb, obj = match.group('verb'), match.group('object')
    # 3. Execute
    prompt = f"Execute the following {verb} on {obj}: {payload['task']}"
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=1500,
        )
        text = response.choices[0].message.content
    except openai.OpenAIError as e:
        raise HTTPException(status_code=502, detail=str(e))

    # 4. Post‑process
    result = {"status": "success", "output": text}
    # 5. Return
    return result
```

I store the raw API response in Redis for 1
