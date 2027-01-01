# Zero-cost automation

# Zero‑Cost Automation: How I Run 30+ Daily Tasks Without Paying a Cent

I’ve been stitching together free services and tiny scripts for years. The result is a personal “automation layer” that moves data, posts updates, backs up files, and even restarts services—all without a single subscription fee. Below is the exact stack I use, the steps to reproduce it, and the one trade‑off I accept every day.

---

## 1. The Core Philosophy

| Principle | Why it matters |
|-----------|----------------|
| **Run where you already have compute** | My laptop, a Raspberry Pi, and a free GitHub Actions runner are always on. |
| **Prefer open‑source, self‑hosted tools** | No hidden rate limits, no sudden pricing changes. |
| **Keep each job under 5 minutes** | Free CI runners (GitHub Actions, GitLab CI) cap at 6 hours/month per account; short jobs stay well inside the quota. |
| **Version‑control everything** | A single `automation/` repo becomes the source of truth and the audit trail. |

---

## 2. Toolbox (All $0)

| Category | Tool | Free tier limits I actually hit |
|----------|------|---------------------------------|
| **CI / Scheduler** | GitHub Actions (public repos) | 2 000 min/month – I use ~300 min |
| **Workflow engine** | n8n (self‑hosted on a $5 /mo VPS, but can run on the Pi) | Unlimited nodes, 1 k executions/day |
| **Event bridge** | IFTTT (free) | 3 applets, 1 run/min – enough for webhook → email |
| **Scripting** | Python 3.11 + `requests`, `schedule` | No limits |
| **File sync** | `rsync` over SSH + `cron` | Unlimited |
| **Monitoring** | UptimeRobot (free) | 50 monitors, 5‑min checks |
| **Secrets** | GitHub Actions encrypted secrets + `.env.gpg` | Unlimited |

> **Why not Zapier / Make?** Their free plans cap at 100 tasks/month and 1 k operations. My daily volume (≈30 tasks × 7 days = 210 runs) would exceed that in a week.

---

## 3. Real‑World Example: “Morning Digest” Pipeline

**Goal** – Every weekday at 07:00 local time, pull the latest 5 GitHub issues from my `project‑alpha` repo, summarize them with a local LLM (llama.cpp), and post the markdown to a private Slack channel.

### 3.1. Repository Layout

```
automation/
├─ .github/
│  └─ workflows/
│     └─ morning-digest.yml
├─ scripts/
│  ├─ fetch_issues.py
│  ├─ summarize.py
│  └─ post_to_slack.py
├─ .env.gpg          # encrypted secrets (GPG‑encrypted)
└─ README.md
```

### 3.2. GitHub Actions Workflow (`.github/workflows/morning-digest.yml`)

```yaml
name: Morning Digest
on:
  schedule:
    - cron: "0 12 * * 1-5"   # 07:00 America/Chicago = 12:00 UTC
  workflow_dispatch:          # manual trigger for testing

jobs:
  build:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      GH_TOKEN: ${{ secrets.GH_PAT }}
      SLACK_WEBHOOK: ${{ secrets.SLACK_WEBHOOK }}
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install deps
        run: |
          python -m pip install --upgrade pip
          pip install requests pyyaml

      - name: Decrypt secrets
        run: gpg --quiet --batch --yes --decrypt --passphrase="$GPG_PASS" .env.gpg > .env
        env:
          GPG_PASS: ${{ secrets.GPG_PASS }}

      - name: Run pipeline
        run: |
          python scripts/fetch_issues.py
          python scripts/summarize.py
          python scripts/post_to_slack.py
```

*Total runtime*: ~1 min 30 s, well under the 5‑minute timeout.

### 3.3. `fetch_issues.py` (≈30 LOC)

```python
import os, json, requests, pathlib

GH_TOKEN = os.getenv("GH_TOKEN")
REPO = "myuser/project-alpha"
HEADERS = {"Authorization": f"token {GH_TOKEN}", "Accept": "application/vnd.github+json"}

def main():
    url = f"https://api.github.com/repos/{REPO}/issues?state=open&per_page=5&sort=created&direction=desc"
    resp = requests.get(url, headers=HEADERS, timeout=10)
    resp.raise_for_status()
    issues = resp.json()
    pathlib.Path("data/issues.json").write_text(json.dumps(issues, indent=2))

if __name__ == "__main__":
    main()
```

### 3.4. `summarize.py` (local LLM, ~2 s per issue)

```python
import json, subprocess, pathlib, os

MODEL = "/home/runner/llama.cpp/models/llama-2-7b-chat.q4_k_m.gguf"
PROMPT_TMPL = """Summarize the following GitHub issue in one sentence, keep technical terms:
Title: {title}
Body: {body}
Summary:"""

def summarize(text: str) -> str:
    proc = subprocess.run(
        ["./llama-cli", "-m", MODEL, "-p", text, "-n", "64", "--temp", "0.2"],
        capture_output=True, text=True, timeout=30,
    )
    return proc.stdout.strip()

def main():
    issues = json.loads(pathlib.Path("data/issues.json").read_text())
    out = []
    for i in issues:
