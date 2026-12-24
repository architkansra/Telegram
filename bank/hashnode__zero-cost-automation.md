# Zero-cost automation

# Building a Zero-Cost Automation Engine with GitHub Actions and Python

Commercial automation platforms solve an obvious problem, but they create a new one: operational cost creep. When you run multi-step workflows that trigger several hundred times a day, usage-based tiers scale rapidly. Paying $30 to $100 every month just to run basic JSON transformations and trigger webhooks is an unnecessary tax on small-scale projects.

For background syncs, data collection, and system reporting, you can run an entirely serverless automation stack for exactly zero dollars. 

Here is how I structure and deploy production automation pipelines using GitHub Actions as a cron runner, flat files as the state layer, and outbound webhooks for alerting.

---

## The Architecture

A reliable automation loop needs four components:

1. **A Trigger:** A scheduler or incoming event.
2. **A Compute Environment:** A temporary sandbox that runs script logic.
3. **A State Store:** A place to remember what was processed during the previous execution.
4. **An Output Channel:** A destination for alerts, reports, or transformed data.

Instead of paying for third-party middleware, you can map these functions directly to developer infrastructure:

| Component | Tool | Cost |
| :--- | :--- | :--- |
| Compute & Trigger | GitHub Actions (Ubuntu runner) | $0 (2,000 free minutes/month on private repos) |
| Execution Logic | Python (standard library + minimal dependencies) | $0 |
| State Storage | Git repository itself (flat JSON or SQLite) | $0 |
| Notifications | Discord Webhooks or Telegram Bot API | $0 |

If you optimize your scripts to finish within 15 to 20 seconds, running a workflow every single hour uses roughly 240 compute minutes a month—well below the 2,000-minute free threshold.

---

## Step 1: The Execution Script

Below is a production-tested Python pattern that fetches an external resource, checks whether the data has already been handled, records the new state, and triggers an alert.

Save this as `scripts/run_task.py`:

```python
import json
import os
import urllib.request
from pathlib import Path

STATE_FILE = Path("state.json")
WEBHOOK_URL = os.environ.get("ALERT_WEBHOOK_URL")

def get_latest_item():
    """Fetch external data. Replace with your API endpoint or scraping target."""
    url = "https
