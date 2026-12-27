# AI agent workflows

# Building and Deploying AI Agent Workflows that Last

When I first started working with AI agents, I was dazzled by the promise of “smart assistants” that could take over repetitive tasks. The reality was that a good workflow was the difference between an agent that simply ran and one that delivered consistent value. Below I’ll walk through the entire process I use—right from ideation to production—and share the trade‑offs that shape every decision.

---

## 1. Define the Problem Space

**What I do**

1. **Identify a repetitive, high‑volume task** that a human can do in under a minute but takes an agent hours if it’s not automated.  
   *Example:* Pulling the latest sales figures from a CRM, formatting them, and emailing a dashboard to stakeholders.

2. **Write a clear, single‑sentence problem statement.**  
   *“Generate and email a daily sales report to the marketing team.”*

3. **Map the existing manual workflow** in a flowchart. Highlight pain points, bottlenecks, and any decision points that could be automated.

**Why it matters**  
A precise problem statement keeps the scope tight and lets you evaluate success with a single metric (e.g., “report delivered in under 3 minutes” vs. “manual effort reduced by 80 %”).

---

## 2. Choose the Right Tool Stack

| Category | Tool | Why I Pick It |
|----------|------|---------------|
| LLM | OpenAI GPT‑4 or Claude 3 | High‑quality text generation and natural language understanding. |
| Prompt Engine | LangChain | Provides reusable prompt templates, chaining, and state management. |
| Orchestration | Airflow or Prefect | Handles scheduling, retries, and observability for multi‑step pipelines. |
| Data Access | SQLAlchemy + pandas | Robust data extraction and manipulation. |
| Notification | SendGrid or SMTP | Reliable email delivery with tracking. |
| Monitoring | Grafana + Prometheus | Visualize execution times, error rates, and agent health. |

*Trade‑off:* OpenAI’s API is easy to use but can be cost‑intensive for high‑volume workloads. If budget is tight, consider a self‑hosted LLM like Llama‑2 with a GPU backend, but expect longer inference times and more infrastructure maintenance.

---

## 3. Design the Agent Architecture

I treat an AI agent as a **pipeline of small, composable tasks** rather than a monolithic “do‑everything” function.

### 3.1. Task Breakdown

1. **Data Extraction** – Pull raw data from the source database.  
2. **Data Transformation** – Clean, aggregate, and format the data.  
3. **Report Generation** – Ask the LLM to turn the data into a polished report.  
4. **Delivery** – Send the report via email and log the outcome.

### 3.2. Prompt Engineering

For each LLM call I craft a *prompt template* that includes:

- **Context** – A short description of the task.  
- **Input** – Structured data passed as JSON.  
- **Instruction** – Explicit output format (e.g., “Return a markdown table.”).  
- **Constraints** – Time limits, length limits, or style guidelines.

**Example Prompt**

```markdown
You are a sales analyst.  
Given the following JSON data, generate a concise markdown table with columns: Region, Total Sales, Growth %.

{
  "North America": {"sales": 120000, "growth": 12},
  "Europe": {"sales": 95000, "growth": 8}
}
```

### 3.3. Error Handling

- **Retries** – If the LLM returns a malformed JSON, retry with a different prompt style.  
- **Fallbacks** – If the LLM fails twice, fall back to a static template with the raw data.  
- **Alerting** – Send a Slack message to the ops channel if the agent fails.

---

## 4. Build the Workflow in Code

Below is a minimal, illustrative example using Python, LangChain, and Prefect.

```python
# agent_workflow.py
import json
import pandas as pd
import requests
from langchain import PromptTemplate, OpenAI
from prefect import Flow, task, Parameter
from prefect.tasks.secrets import PrefectSecret

# 1. Data extraction
@task
def fetch_sales_data() -> pd.DataFrame:
    query = "SELECT region, SUM(sales) as sales, AVG(growth) as growth FROM sales GROUP BY region"
    # Replace with your DB connector
    df = pd.read_sql(query, con=engine)
    return df

# 2. Prompt creation
@task
def create_prompt(df: pd.DataFrame) -> str:
    data_json = df.to_dict(orient="records")
    template = PromptTemplate(
        input_variables=["data"],
        template=(
            "You are a sales analyst. Create a markdown table with columns "
            "Region, Total Sales, Growth %. Data: {data}"
        ),
    )
    return template.format(data=json.dumps(data_json))

# 3. LLM call
@task
def generate_report(prompt: str) -> str:
    llm = OpenAI(api_key=PrefectSecret("OPENAI_KEY"))
    return llm(prompt)

# 4. Email delivery
@task
def send_email(report: str) -> None:
    payload = {
        "personalizations": [{"to": [{"email": "marketing@example.com"}]}],
        "subject": "Daily Sales Report",
        "content": [{"type": "text/markdown", "value": report}],
        "from": {"email": "noreply@example.com"},
    }
    response = requests.post(
        "https://api.sendgrid.com/v3/mail/send",
        headers={"Authorization": f"Bearer {PrefectSecret('SENDGRID_KEY')}"},
        json=payload,
    )
    response.raise_for_status()

# Prefect Flow
with Flow("sales_report_agent") as flow:
    data = fetch_sales_data()
    prompt = create_prompt(data)
    report = generate_report(prompt)
    send_email(report)

if __name__ == "__main__":
    flow.run()
```

**What this shows**

- *Modularity*: Each step is a separate task, making debugging easier.  
- *Observability*: Prefect automatically logs execution times and status.  
- *Secrets Management*: Sensitive keys are pulled from Prefect’s secret store.

---

## 5. Test and Validate

| Test | What to Verify | Tool |
|------|----------------|------|
| Unit | Individual tasks produce expected outputs | PyTest |
| Integration | End‑to‑end flow runs without errors | Prefect’s test harness |
| Performance | Total runtime under 5 min | Timeit + Prefect metrics |
| Accuracy | Report matches manual benchmark | Manual review or diff |

Keep a *golden dataset*—a hand‑crafted report—to compare against automated outputs. If the LLM diverges, tweak the prompt or add a validation step that checks numeric totals.

---

## 6. Deploy and Monitor

1. **Containerize** the workflow (Docker).  
2. **Schedule** it with Prefect Cloud or a cron job.  
3. **Observe** metrics in Grafana: latency, success rate, email delivery.  
4. **Iterate**: Every month, review the logs. If the agent fails in a new environment
