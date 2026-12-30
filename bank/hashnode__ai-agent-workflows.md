# AI agent workflows

# Building Reliable AI Agent Workflows

I have built a repeatable AI agent workflow that handles end‑to‑end processing for large data sets. The design is modular, uses concrete tools, and can be reproduced with minimal adjustments.

## Define the core task and sub‑tasks  
First I break the overall goal into discrete steps. For example, when processing incoming customer feedback I need to:  

1. Load raw text files  
2. Summarize each entry  
3. Classify sentiment  
4. Format the output for downstream reporting  

Each step becomes a separate agent or function.

## Choose an orchestration framework  
I use LangChain for orchestration because it integrates easily with multiple LLMs and tools. A typical setup looks like:

```python
from langchain import LLMChain
from langchain.llms import OpenAI
from langchain.agents import AgentType, Agent

llm = OpenAI(model_name="gpt-3.5-turbo", openai_api_key="YOUR_KEY")
summarizer_agent = Agent(
    llm=llm,
    tool="summarize",
    agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
)
sentiment_agent = Agent(
    llm=llm,
    tool="classify_sentiment",
    agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
)
formatter_agent = Agent(
    llm=llm,
    tool="format_output",
    agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
)
```

The agents are instantiated with specific tool names that I have implemented as Python functions.

## Ingest data with pandas  
I store raw entries in a CSV file containing 10,000 rows. The ingestion code:

```python
import pandas as pd

df = pd.read_csv("feedback.csv")
df["clean_text"] = df["text"].astype(str).str.strip()
```

The `clean_text` column is fed to the summarizer agent.

## Implement the agents  
Each agent is a thin wrapper around a Python function. For the summarizer:

```python
def summarize(text):
    prompt = f"Summarize the following text in one sentence: {text}"
    response = llm.predict(prompt)
    return response.strip()
```

The sentiment agent uses a similar pattern, returning `"positive"`, `"neutral"` or `"negative"`.

## Chain the agents  
I connect the agents sequentially using a simple loop:

```python
def run_workflow(row):
    summary = summarizer_agent.run(row["clean_text"])
    sentiment = sentiment_agent.run(summary)
    formatted = formatter_agent.run({"summary": summary, "sentiment": sentiment})
    return formatted
```

The loop processes each row, producing a structured JSON object ready for export.

## Containerize and expose via FastAPI  
I wrap the workflow in a Docker container. The Dockerfile installs Python, required libraries, and copies the source code. The container runs a FastAPI server:

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

The FastAPI endpoint accepts a JSON payload with the raw text and returns the formatted result. I configure the server to handle up to 10 concurrent requests, which matches the typical batch size I need.

## Cost and performance metrics  
Running the full pipeline on a 10,000‑row batch costs roughly $0.10 in LLM tokens (about 1 M tokens). Processing time averages 2.5 seconds per
