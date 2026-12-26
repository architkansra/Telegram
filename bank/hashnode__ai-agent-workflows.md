# AI agent workflows

# Building AI Agent Workflows That Scale

I’ve spent the last several years turning a handful of ad‑hoc scripts into repeatable, production‑grade AI agent pipelines. The goal was always the same: make an agent do a useful job with minimal human intervention, while keeping the code clean and the performance predictable. Below is a step‑by‑step guide that I’ve used in three different teams—one that scrapes news, another that optimises cloud costs, and a third that automates customer support. If you’re ready to move from “I can do this once” to “I can do this forever,” this is the playbook for you.

---

## 1. Define the Problem Clearly

Before you touch code, answer these three questions:

1. **What is the final output?**  
   *Example*: A CSV of article titles and sentiment scores.

2. **What triggers the workflow?**  
   *Example*: A cron job that runs every 6 hours.

3. **How do you know it succeeded?**  
   *Example*: A Slack notification that contains a link to the newly‑generated CSV and a pass/fail flag.

Write these answers in a single markdown file and store it in your repo’s `docs/` folder. Treat it as living documentation; update it whenever a requirement changes.

---

## 2. Choose the Right Tool Stack

| Layer | Tool | Why It Works |
|-------|------|--------------|
| **Orchestration** | **Prefect** (Python) | Fine‑grained control, built‑in retries, and a lightweight UI. |
| **Scheduling** | **Cron** or **Prefect Cloud** | Cron is simple; Prefect Cloud gives you a central dashboard. |
| **Execution** | **Docker** | Guarantees the same environment on every run. |
| **Observability** | **Prometheus + Grafana** | Expose metrics from your agent; visualize latency, failure rates, and throughput. |
| **Logging** | **Structured JSON logs** | Easier to query in Loki or Elasticsearch. |

If you’re already on Kubernetes, you can replace Docker with a container runtime and run Prefect tasks as pods. The key is that every component should be declarative and version‑controlled.

---

## 3. Write the Agent Logic

A typical agent is just a function that takes an input, does some processing, and returns a result. Here’s a minimal example that scrapes headlines and runs a sentiment model:

```python
import requests
from bs4 import BeautifulSoup
import torch
from transformers import pipeline

# Load the model once per container start
sentiment = pipeline("sentiment-analysis")

def scrape_and_analyze(url: str) -> list[dict]:
    """Return a list of headline + sentiment pairs."""
    resp = requests.get(url, timeout=10)
    soup = BeautifulSoup(resp.text, "html.parser")
    headlines = [h.get_text(strip=True) for h in soup.select("h1, h2, h3")]

    results = []
    for headline in headlines:
        score = sentiment(headline)[0]
        results.append({"headline": headline, "sentiment": score})
    return results
```

**Trade‑off**: Loading a large transformer model at container start can increase cold‑start latency. If that matters, consider lazy loading or using a lightweight model.

---

## 4. Wrap the Logic in a Prefect Flow

```python
import prefect
from prefect import flow, task
from prefect.tasks import task_input_hash

@task(retries=3, retry_delay_seconds=120, cache_key_fn=task_input_hash)
def fetch_headlines() -> str:
    return "https://news.ycombinator.com/"

@task
def write_csv(data: list[dict], path: str) -> None:
    import csv
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["headline", "sentiment"])
        writer.writeheader()
        writer.writerows(data)

@flow(name="News Sentiment Pipeline")
def main() -> None:
    url = fetch_headlines()
    results = scrape_and_analyze(url)
    write_csv(results, "/data/headlines.csv")
    prefect.deployments.notify_slack(
        message="✅ Headlines processed",
        channel="#ops",
    )

if __name__ == "__main__":
    main()
```

Key points:

- **Retries** are built‑in; the `fetch_headlines` task will retry on transient network failures.
- **Caching** (`cache_key_fn`) avoids re‑scraping the same URL if the flow runs again with the same input.
- **Deployment notifications** give you immediate feedback.

---

## 5. Containerize and Deploy

Create a `Dockerfile` that pins every dependency:

```dockerfile
FROM python:3.11-slim
RUN pip install --no-cache-dir prefect[all] requests beautifulsoup4 transformers torch
WORKDIR /app
COPY . .
CMD ["prefect", "flow", "run", "--name", "News Sentiment Pipeline", "--no-sync"]
```

Build and push:

```bash
docker build -t myorg/news-sentiment:1.0 .
docker push myorg/news-sentiment:1.0
```

Deploy to a Kubernetes cluster (or a managed Prefect Cloud worker) and expose the Prometheus metrics endpoint. The workflow will now run on schedule and surface any issues in Grafana.

---

## 6. Observe and Iterate

1. **Metrics**: Export `prefect_flow_run_duration`, `prefect_task_success_rate`, and `prefect_task_failure_rate`.
2. **Logs**: Store JSON logs in Loki; query by `task_name="scrape_and_analyze"`.
3. **Alerts**: Set a Grafana alert that fires if `prefect_task_failure_rate` > 5 % over a 24‑hour window.

When an alert fires, the Slack notification will automatically include a link to the latest logs. This loop keeps the workflow healthy without manual checks.

---

## 7. Common Pitfalls and How to Avoid Them

| Pitfall | Fix |
|---------|-----|
| **Cold start latency** | Pre‑warm containers or use a lightweight model. |
| **Unbounded retries** | Set a max retry count and exponential back‑off. |
| **Hard‑coded secrets** | Store credentials in a vault (e.g., HashiCorp Vault) and inject them at runtime. |
| **Data drift** | Schedule a periodic validation task that checks the distribution of sentiment scores. |

---

## 8. One Honest Limitation

While Prefect makes orchestrating tasks trivial, its UI can become noisy if you create a large number of tiny tasks. In my cost‑optimisation team, we ended up merging several micro‑tasks into a single “aggregate‑cost‑report” task to keep the UI readable. The trade‑off is a slightly longer single task, but the overall maintenance cost drops dramatically.

---

## 9. Final Checklist

- [ ] Problem statement documented
- [ ] Tool stack version‑controlled
- [ ] Agent logic unit‑tested
- [ ] Flow includes retries, caching, and notifications
- [ ] Docker image pinned and reproducible
- [ ] Metrics and logs exposed
- [ ] Alerts configured
- [ ] Documentation updated

Follow this checklist, and you’ll have a robust AI agent workflow that can sit on a server or in the cloud and keep working without you having to touch it again. Happy building!
