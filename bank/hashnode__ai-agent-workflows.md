# AI agent workflows

# Building Reliable AI Agent Workflows

I have spent years constructing AI agent workflows that run autonomously, from data ingestion to decision making. The goal is to create a repeatable system that can be stored as a backup and still perform well months later.

## Define the Scope

I start by breaking the overall task into discrete, well‑named steps. For example, a typical workflow I built handles three phases:
1. **Ingest** – pull raw CSV files from an S3 bucket.
2. **Transform** – clean, normalize, and enrich the data.
3. **Act** – run classification, routing, and notification steps.

Each phase is a separate module that can be tested in isolation.

## Choose an Orchestrator

I use **LangChain** as the core orchestrator. For linear flows I employ `SequentialChain`; for decision branches I use `GraphChain`. The orchestrator holds the state, passes inputs between steps, and manages retry logic.

```python
from langchain.chains import SequentialChain
from langchain.agents import AgentType, load_tools

agent = load_tools(["openai-classifier", "slack-notifier"])
chain = SequentialChain([step1, step2, step3], agent=agent)
```

## Data Ingestion

I pull CSV files from an S3 bucket using **boto3**:

```python
import boto3, pandas as pd

s3 = boto3.client('s3')
obj = s3.get_object(Bucket='my-bucket', Key='raw/data.csv')
df = pd.read_csv(obj['Body'])
```

The raw file is stored in a **PostgreSQL** table called `raw_events`. I use **SQLAlchemy** to upsert rows, which guarantees idempotency.

## Transformation Pipeline

Each transformation step is a pure Python function that takes a DataFrame and returns a new one. I use **Pandas** for vectorized operations and **Numba** for performance‑critical loops. Example:

```python
def clean_data(df):
    df = df.dropna(subset=['id'])
    df['timestamp'] = pd.to_datetime(df['timestamp']).astype('int64')
    df['category'] = df['category'].fillna('unknown')
    return df
```

The cleaned DataFrame is written to a **Redis** cache with a TTL of 12 hours, allowing downstream steps to retrieve data quickly without re‑processing.

## Decision Logic

The classification step calls the **OpenAI** API:

```python
import openai

response = openai.Completion.create(
    model="text-davinci-003",
    prompt=prompt,
    max_tokens=150,
    temperature=0.2
)
label = response.choices[0].text.strip()
confidence = float(label.split(':')[1])   # format "label:0.92"
```

If `confidence` is below 0.85, the workflow routes to a **human review** queue via a Slack webhook. The Slack payload includes the record ID, confidence, and a link to the raw data.

## Persistence and State

Intermediate results are stored in **PostgreSQL** under the table `intermediate_state`. I use **SQLAlchemy**’s upsert (`ON CONFLICT DO UPDATE`) to keep the state consistent across retries.

## Scheduling

The workflow is triggered by a **GitHub Actions** cron schedule that runs every hour. I also expose a manual trigger via a **FastAPI** endpoint that accepts a JSON payload and starts the chain.

```yaml
name: Run AI Agent
on:
  schedule:
    - cron: '0 * * * *'
  workflow_dispatch:
```

## Monitoring and Alerts

All steps emit structured JSON
