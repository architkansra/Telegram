# AI agent workflows

# Building AI Agent Workflows that Scale

When I first started designing AI‑powered agents, I imagined a single script that could do everything: fetch data, analyze it, and act. That dream quickly turned into a messy spaghetti of functions. Over time I discovered a pattern that keeps my agents reliable, testable, and easy to evolve: **workflow‑oriented design**.

Below is a step‑by‑step guide that you can copy, paste, and run. It uses Python, Docker, and a handful of open‑source tools that have stood the test of time. Feel free to swap in your own stack, but keep the principles the same.

---

## 1. Define the Problem Space

> *“What does the agent need to accomplish?”*

Start with a clear, concise statement. Example:

> *“The agent should monitor a public API for new user sign‑ups, validate the data, and push a notification to a Slack channel.”*

Write this down in a **requirements doc** (one page, bullet‑point style). This will be the anchor for all later decisions.

### Quick sanity check

| Check | How to verify |
|-------|--------------|
| Scope is limited | No more than 3–5 high‑level steps |
| Data sources are stable | API docs are available, no frequent breaking changes |
| Output format is clear | Slack message format is defined (e.g., JSON payload) |

---

## 2. Sketch the Workflow

Use a simple diagramming tool (draw.io, Lucidchart, or even pen & paper). For the example above, the flow looks like:

```
[API Poll] → [Data Validator] → [Slack Notifier]
```

Add **error branches**:

```
[API Poll] → (fail?) → [Retry Loop]
```

Keep the diagram **flat**—no deep nesting. Each node should be a single responsibility.

---

## 3. Pick the Right Toolset

| Component | Recommended Tool | Why |
|-----------|------------------|-----|
| Orchestration | Prefect 2.x | Declarative, supports retries, schedules |
| API requests | httpx | Async, modern, type‑safe |
| Validation | pydantic | Fast, clear schema definitions |
| Messaging | slack-sdk | Official, well‑documented |
| Logging | structlog | Structured logs, easy to query |
| Docker | Docker Compose | Reproducible dev environment |

> **Trade‑off**: Prefect’s free tier limits concurrent runs. If you need more, you’ll pay for the Pro plan.

---

## 4. Write the Code

### 4.1. Project Layout

```
agent/
├── Dockerfile
├── docker-compose.yml
├── src/
│   ├── __init__.py
│   ├── api.py
│   ├── validator.py
│   ├── notifier.py
│   └── workflow.py
└── tests/
    └── test_workflow.py
```

### 4.2. `api.py`

```python
import httpx
from typing import Any, Dict

API_URL = "https://example.com/api/users"

async def fetch_new_users() -> list[Dict[str, Any]]:
    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.get(API_URL)
        response.raise_for_status()
        return response.json()  # assume list of user dicts
```

### 4.3. `validator.py`

```python
from pydantic import BaseModel, EmailStr, ValidationError
from typing import List

class User(BaseModel):
    id: int
    email: EmailStr
    signup_ts: str  # ISO8601

def validate_users(raw: List[dict]) -> List[User]:
    users = []
    for item in raw:
        try:
            users.append(User(**item))
        except ValidationError as exc:
            # Log and skip bad record
            print(f"Invalid user: {exc}")
    return users
```

### 4.4. `notifier.py`

```python
from slack_sdk.webhook import WebhookClient
from typing import List

SLACK_URL = "https://hooks.slack.com/services/..."

def send_notifications(users: List[User]) -> None:
    client = WebhookClient(SLACK_URL)
    for user in users:
        message = f"New user signed up: *{user.email}* (ID: {user.id})"
        client.send(text=message)
```

### 4.5. `workflow.py`

```python
import prefect
from prefect import flow, task
from src.api import fetch_new_users
from src.validator import validate_users
from src.notifier import send_notifications

@task(name="Fetch Users")
async def fetch_task() -> list[dict]:
    return await fetch_new_users()

@task(name="Validate Users")
def validate_task(raw: list[dict]) -> list[User]:
    return validate_users(raw)

@task(name="Notify Slack")
def notify_task(validated: list[User]) -> None:
    send_notifications(validated)

@flow(name="User Signup Monitor")
def user_signup_flow() -> None:
    raw = fetch_task()
    valid = validate_task(raw)
    notify_task(valid)

if __name__ == "__main__":
    user_signup_flow()
```

### 4.6. Docker

**Dockerfile**

```dockerfile
FROM python:3.12-slim

WORKDIR /app
COPY pyproject.toml ./
RUN pip install -e .
COPY src src/
COPY tests tests/

CMD ["python", "-m", "src.workflow"]
```

**docker-compose.yml**

```yaml
version: "3.9"
services:
  agent:
    build: .
    environment:
      - SLACK_URL=${SLACK_URL}
    restart: unless-stopped
    deploy:
      replicas: 1
```

---

## 5. Run & Test

```bash
# Build the image
docker compose build

# Run once (debug)
docker compose run agent

# Schedule with Prefect
prefect deployment create --name prod
prefect deployment apply prod
prefect agent start
```

Unit tests in `tests/test_workflow.py` should cover:

* Successful fetch → validation → notification
* Invalid user data → logged and skipped
* API error → retry logic (Prefect handles)

Run tests with:

```bash
pytest tests
```

---

## 6. Monitoring & Observability

1. **Structured Logs** – `structlog` emits JSON; send to Loki or ELK.
2. **Metrics** – Prefect automatically exposes run counts and durations.
3. **Alerts** – Set a Prefect alert on task failures; forward to PagerDuty or email.

---

## 7. One Honest Limitation

> **State Management** – This workflow is stateless; it will re‑process the same user if the API returns duplicate records. To handle idempotency you must store processed IDs (e.g., in Redis or a small SQLite DB). That adds another layer of complexity and a new point of failure.

---

## 8. Scaling Up

When your agent needs to handle more data or more complex logic:

1. **Chunking** – Pull data in pages, process each page in a separate Prefect task.
2. **Parallelism** – Increase `max_concurrency` in Prefect’s `flow
