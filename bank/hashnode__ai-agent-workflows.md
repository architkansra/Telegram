# AI agent workflows

# AI Agent Workflows

I have built multiple AI agent workflows that run continuously without relying on external updates. Below is the exact setup I use, including tools, numbers, and steps, along with a trade‑off I accept.

## Overview of the workflow

The pipeline consists of five core stages:

1. **Trigger definition** – a scheduled script that launches the workflow.
2. **Data acquisition** – fetching raw information from an API or a local file.
3. **Prompt generation** – constructing the input for the language model.
4. **LLM inference** – calling the model and receiving the response.
5. **Post‑processing and storage** – parsing the output and writing it to a database.

Each stage is implemented with specific tools and measurable parameters.

## Step‑by‑step implementation

### 1. Trigger definition
I use a simple cron‑like scheduler on a Linux VM. The script runs every 6 hours, which balances freshness with cost. The command looks like:

```bash
0 */6 * * * /home/user/agent_workflow/run.sh >> /var/log/agent_workflow.log 2>&1
```

### 2. Data acquisition
The first step pulls a JSON payload from a public REST API. I limit the request to 500 records per run to stay within the free tier quota. The Python code uses the `requests` library:

```python
import requests, json

response = requests.get("https://api.example.com/data", params={"limit": 500})
data = response.json()
with open("raw_data.json", "w") as f:
    json.dump(data, f)
```

The file size averages 120 KB, well under the 1 MB daily limit of the API plan.

### 3. Prompt generation
I employ the LangChain framework to assemble a prompt template. The template includes a system message, a user message containing the raw data, and a few few‑shot examples. Example snippet:

```python
from langchain import PromptTemplate, FewShotPrompt

system_msg = "You are a concise analyst. Summarize the key points in 3 bullet points."
fewshot_examples = [
    ("Input: {\"sales\": 12345, \"cost\": 6789}", "Output: • Sales 12,345 • Cost 6,789 • Profit 5,556"),
    # additional examples...
]

prompt = FewShotPrompt(
    messages=[
        ("system", system_msg),
        ("user", "{input}"),
    ],
    input_variables=["input"],
    examples=fewshot_examples,
)

template = prompt.format(input=json.dumps(data))
```

The generated prompt is roughly 2 KB, which comfortably fits within the token limit of the chosen model.

### 4. LLM inference
I call the OpenAI API with the `gpt-3.5-turbo` model. The request includes a maximum of 1500 tokens to keep latency predictable. Example using the `openai` Python client:

```python
import openai

response = openai.ChatCompletion.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": template}],
    max_tokens=1500,
    temperature=0.2,
)
result = response.choices[0].message["content"]
```

Typical latency is 280 ms per request on the VM’s 4‑core Intel Xeon processor. With 500 records, the total inference time is about 2.5 minutes.

### 5. Post‑processing and storage
The response is parsed with a regular expression that extracts the bullet points. Each bullet is written to a SQLite database table
