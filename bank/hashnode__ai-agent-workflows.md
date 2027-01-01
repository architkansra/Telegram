# AI agent workflows

# Building AI Agent Workflows That Actually Get Things Done

I’ve spent the past few years designing and tweaking AI agent workflows for a handful of clients who want to automate repetitive tasks, analyze data, or even create content. The core idea is simple: break a complex problem into a chain of smaller, well‑defined actions, let an LLM orchestrate those actions, and then wrap everything in a robust error‑handling layer. Below, I share a concrete, step‑by‑step recipe that you can adapt to almost any domain—whether you’re a data analyst, a product manager, or a solo developer.

---

## 1. Define the Problem and the Success Criteria

Before you write any code, answer these three questions:

| Question | Why it matters | How to answer it |
|----------|----------------|------------------|
| **What is the goal?** | The workflow only succeeds if it reaches a clear endpoint. | Write a one‑sentence mission statement. |
| **What are the inputs?** | The agent must know exactly what data it starts with. | List the data sources, file formats, and any credentials needed. |
| **What counts as success?** | You need an objective metric to stop the loop. | Define a boolean flag, a score threshold, or a file‑generation check. |

> **Trade‑off:** A too‑broad goal (e.g., “improve sales”) forces the agent to make many decisions that are hard to audit. Keep the scope tight.

---

## 2. Sketch the Action Map

Think of the workflow as a flowchart where each node is an *action* the LLM can call. Use a tool like **draw.io** or **Lucidchart** to make it visual. For example, a data‑cleaning agent might have:

1. **Load Data** – read CSV from S3.
2. **Validate Schema** – ensure required columns exist.
3. **Impute Missing Values** – fill NaNs with median.
4. **Normalize Columns** – scale numeric features.
5. **Export Cleaned File** – write to S3.

Each action should have:

- **Name** (human‑readable, e.g., `load_data`).
- **Parameters** (JSON schema).
- **Return type** (JSON or file path).

---

## 3. Build the Action Library

Create a Python package that exposes the actions as functions. Here’s a minimal example:

```python
# actions.py
import pandas as pd
import boto3
from botocore.exceptions import ClientError

s3 = boto3.client("s3")

def load_data(bucket: str, key: str) -> str:
    """Download CSV from S3 and return local path."""
    local_path = f"/tmp/{key.split('/')[-1]}"
    try:
        s3.download_file(bucket, key, local_path)
    except ClientError as e:
        raise RuntimeError(f"S3 error: {e}")
    return local_path

def validate_schema(file_path: str, required_columns: list) -> bool:
    df = pd.read_csv(file_path)
    missing = set(required_columns) - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    return True

def impute_missing(file_path: str) -> str:
    df = pd.read_csv(file_path)
    for col in df.select_dtypes(include="number").columns:
        df[col].fillna(df[col].median(), inplace=True)
    cleaned_path = file_path.replace(".csv", "_cleaned.csv")
    df.to_csv(cleaned_path, index=False)
    return cleaned_path

def normalize_columns(file_path: str) -> str:
    df = pd.read_csv(file_path)
    numeric = df.select_dtypes(include="number")
    df[numeric.columns] = (numeric - numeric.mean()) / numeric.std()
    normalized_path = file_path.replace(".csv", "_norm.csv")
    df.to_csv(normalized_path, index=False)
    return normalized_path

def export_cleaned(bucket: str, key: str, file_path: str) -> str:
    try:
        s3.upload_file(file_path, bucket, key)
    except ClientError as e:
        raise RuntimeError(f"S3 upload failed: {e}")
    return f"s3://{bucket}/{key}"
```

> **Honest limitation:** The library assumes you have IAM permissions and the appropriate AWS SDK installed. If you’re on a bare‑metal server, you’ll need to embed credentials securely.

---

## 4. Create the Prompt Template

The LLM needs a clear instruction set. A good template follows the **“Plan → Execute → Verify”** pattern:

```text
You are an AI orchestrator. Your task: {task_description}

You have access to the following tools:
{tool_list}

Follow these steps:
1. Plan the sequence of tool calls.
2. Execute each call with the proper arguments.
3. After each call, verify the output.
4. If a step fails, retry up to 2 times before aborting.

Return a JSON object:
{
  "status": "success" | "failed",
  "details": "...",
  "final_output": ...
}
```

Inject the `tool_list` by serializing the function signatures:

```python
tool_list = """
load_data(bucket: str, key: str) -> str
validate_schema(file_path: str, required_columns: list) -> bool
impute_missing(file_path: str) -> str
normalize_columns(file_path: str) -> str
export_cleaned(bucket: str, key: str, file_path: str) -> str
"""
```

---

## 5. Set Up the Orchestrator

Using the **OpenAI API** (or any LLM provider that supports function calling), wire everything together:

```python
import openai
import json
from actions import *

# Load your API key from env or secrets manager
openai.api_key = "..."

def orchestrate(task_description, input_params):
    # Build the function definitions
    functions = [
        {"name": "load_data", "parameters": {"type": "object",
            "properties": {"bucket": {"type": "string"},
                           "key": {"type": "string"}}}},
        # … repeat for each action …
    ]

    # Create the chat completion
    response = openai.ChatCompletion.create(
        model="gpt-4o",
        messages=[{
            "role": "system",
            "content": "You are an AI orchestrator that calls tools."
        }, {
            "role": "user",
            "content": f"{task_description}\nInput: {json.dumps(input_params)}"
        }],
        functions=functions,
        function_call="auto",
    )

    # Handle function calls
    message = response["choices"][0]["message"]
    if message.get("function_call"):
        func_name = message["function_call"]["name"]
        args = json.loads(message["function_call"]["arguments"])
        # Dynamically call the Python function
        result = globals()[func_name](**args)
        # Return the result back to the LLM for verification
        # (you can loop this as needed)
        return result
    else:
        return message["content"]
```

---

## 6. Add Robust Error Handling

1. **Retries** – wrap each function call in a `try/except` and retry a fixed number of times.
2. **Timeouts** – set a maximum execution time per step (e.g., 30 s).
3. **Logging** – log every tool call, arguments
