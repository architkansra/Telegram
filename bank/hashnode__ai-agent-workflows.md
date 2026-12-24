# AI agent workflows

# Building Reliable AI Agent Workflows

I design AI agent workflows that can run unattended for months, producing consistent output without human intervention. Below is the exact process I follow, with the tools, numbers, and steps that keep the system stable.

## 1. Define the Core Task and Sub‑tasks  
I start by writing a one‑sentence description of the overall goal, then break it into three to five discrete sub‑tasks. For example, a content‑generation agent might have the sub‑tasks:  
- **Research**: retrieve a list of relevant URLs.  
- **Summarize**: produce a 150‑word summary of each page.  
- **Outline**: create a structured outline for the final article.  
- **Write**: generate the full article using the outline.

## 2. Choose a Framework and Set Up the Environment  
I use **Python 3.11** with the **LangChain** library (version 0.2.2) because it provides a clear chain‑of‑thought interface. My development machine has **16 GB RAM** and a **4‑core CPU**, which is sufficient for the workload I test.

```bash
pip install langchain openai python-dotenv sqlite3
```

## 3. Build the Prompt Templates  
I create a prompt template for each sub‑task, keeping the token limit at **1500 tokens** to stay within the free tier of the OpenAI API. Example for the summarization step:

```python
summarize_prompt = PromptTemplate(
    input_variables=["text"],
    template="Summarize the following text in exactly 150 words: {text}"
)
```

## 4. Implement the Chain with Error Handling  
I chain the prompts using a `SequentialChain` and add a retry mechanism:

- **Maximum attempts**: 3  
- **Initial delay**: 5 seconds  
- **Backoff factor**: 2 (delay doubles after each retry)

```python
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=5, min=5, max=60))
def call_openai(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1500,
        timeout=30
    )
    return response.choices[0].message.content
```

## 5. Store Intermediate Results  
I persist each sub‑task’s output in a **SQLite** database (`workflow.db`). Each row contains:
- `id` (UUID primary key)  
- `step` (text label)  
- `output` (text)  
- `token_count` (integer)  

This design lets me replay or debug any step without rerunning the whole pipeline.

## 6. Orchestrate the Agent  
The agent runs in a loop that processes a batch of **50** items per minute. I limit the loop to **10,000** total tokens per execution to control cost, which translates to roughly **6** full article cycles before needing a reset.

## 7. Monitoring and Alerting  
I add a lightweight Prometheus exporter that reports:
- **Success rate** (target > 98%)  
- **Average latency** (target < 12 seconds per step)  
- **Token usage** (capped at 1500 per call)

If any metric deviates, an alert is sent to my Slack channel via a webhook.

## Honest Limitation / Trade‑off  
The primary trade‑off is **cost versus control**. Raising the token limit improves accuracy on complex tasks but increases API expense and can cause occasional timeouts, slowing the overall throughput. I mitigate this by capping each call at 1500 tokens and accepting a modest drop in nuance for higher reliability and lower bills.
