# Zero-cost automation

# Zero‑Cost Automation: How I Run Daily Tasks Without Paying a Cent

I’ve been automating repetitive work for years, and the only budget line I ever allocate to it is **$0**. Below is the exact stack, the concrete steps I follow, and the one trade‑off I accept every time I add a new job.

---

## The Core Idea

Automation does not need a paid SaaS platform. The combination of **GitHub Actions**, **cron‑style scheduling**, and a few **shell scripts** gives me a fully managed, version‑controlled runner that costs nothing as long as I stay inside the free tier limits.

---

## Toolbox (All Free)

| Tool | Why I Use It | Free Tier Limits (as of the last time I checked) |
|------|--------------|---------------------------------------------------|
| **GitHub Actions** | Native CI/CD, matrix builds, secret storage | 2,000 minutes/month for private repos; unlimited for public |
| **GitHub Pages** (optional) | Host a tiny status dashboard | Unlimited static sites |
| **cron syntax** inside workflow `on.schedule` | Human‑readable scheduling | No extra cost |
| **Bash / Python 3** | Portable, zero‑dependency scripts | Built‑in on the runner |
| **GitHub Secrets** | Store API keys, tokens safely | Unlimited secrets per repo |
| **Dependabot** (optional) | Keep base images up‑to‑date | Free |

---

## Step‑by‑Step Setup

### 1. Create a Dedicated Repository
```bash
gh repo create zero-cost-automation --private --clone
cd zero-cost-automation
```
*Private* keeps the workflow minutes counted against the 2,000‑minute quota; *public* would give unlimited minutes but exposes the code.

### 2. Add a Workflow File
`.github/workflows/daily.yml`

```yaml
name: Daily Housekeeping

on:
  schedule:
    # Runs at 03:15 UTC every day
    - cron: "15 3 * * *"
  workflow_dispatch:   # manual trigger for testing

jobs:
  cleanup:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - name: Checkout repo
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install deps
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt

      - name: Run cleanup script
        env:
          GH_TOKEN: ${{ secrets.GH_TOKEN }}
          SLACK_WEBHOOK: ${{ secrets.SLACK_WEBHOOK }}
        run: python scripts/cleanup.py
```

*Key points*  
- **`cron: "15 3 * * *"`** – runs once a day, no time‑zone surprises.  
- **`timeout-minutes: 10`** – protects the minute quota from a runaway script.  
- **Secrets** – `GH_TOKEN` (personal access token with `repo` scope) and `SLACK_WEBHOOK` for notifications.

### 3. Write the Actual Work (`scripts/cleanup.py`)

```python
#!/usr/bin/env python3
"""
Delete branches older than 30 days that have no open PRs.
Send a one‑line summary to Slack.
"""
import os, sys, json, datetime, subprocess, requests

GH_TOKEN = os.getenv("GH_TOKEN")
SLACK_WEBHOOK = os.getenv("SLACK_WEBHOOK")
REPO = "myorg/my‑main‑repo"
DAYS_THRESHOLD = 30

def gh_api(path):
    url = f"https://api.github.com/repos/{REPO}{path}"
    headers = {"Authorization": f"token {GH_TOKEN}"}
    r = requests.get(url, headers=headers)
    r.raise_for_status()
    return r.json()

def delete_branch(ref):
    url = f"https://api.github.com/repos/{REPO}/git/refs/heads/{ref}"
    headers = {"Authorization": f"token {GH_TOKEN}"}
    r = requests.delete(url, headers=headers)
    return r.status_code == 204

def main():
    branches = gh_api("/branches?per_page=100")
    cutoff = datetime.datetime.utcnow() - datetime.timedelta(days=DAYS_THRESHOLD)
    removed = []

    for b in branches:
        name = b["name"]
        # skip protected / main
        if name in ("main", "develop", "release"):
            continue
        # fetch last commit date
        commit = gh_api(f"/commits/{b['commit']['sha']}")
        committed_at = datetime.datetime.strptime(
            commit["commit"]["author"]["date"], "%Y-%m-%dT%H:%M:%SZ"
        )
        if committed_at < cutoff:
            # ensure no open PR
            prs = gh_api(f"/pulls?head={REPO}:{name}&state=open")
            if not prs:
                if delete_branch(name):
                    removed.append(name)

    # Notify Slack
    if removed:
        text = f"🧹 Deleted {len(removed)} stale branches: {', '.join(removed)}"
    else:
        text = "🧹 No stale branches to delete today."
    requests.post(SLACK_WEBHOOK, json={"text": text})

if __name__ == "__main__":
    main()
```

*Numbers that matter*  
- **30‑day threshold** – adjustable via `DAYS_THRESHOLD`.  
- **100 branches per API call** – pagination handled automatically by the loop if you add a `while` for `next` links (omitted for brevity).  
- **~2 minutes** average runtime → ~60 minutes/month, well under the 2,000‑minute ceiling.

### 4. Store Secrets
In the repo **Settings → Secrets → Actions**, add:
- `GH_TOKEN` – a classic PAT with `repo` scope.
- `SLACK_WEBHOOK` – Incoming Webhook URL from Slack.

### 5. Test Locally (Optional)
```bash
export GH_TOKEN=ghp_xxx
export SLACK_WEBHOOK=https://hooks.slack.com/services/...
python scripts/cleanup.py
```
If it prints the Slack message, the workflow will succeed.

### 6. Push & Forget
```bash
git add .github/workflows/daily.yml scripts/cleanup.py requirements.txt
git
