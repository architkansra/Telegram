# Zero-cost automation

# Zero‑Cost Automation: Running CI/CD and Scheduled Tasks Without Paying a Cent  

I’ve spent the last few years stitching together free tiers from several platforms so that my personal projects and a handful of client prototypes never incur a hosting bill. Below is the exact stack I rely on, the concrete steps to get it running, and the one trade‑off I accept every time.

## Why I chase a $0 bill  

* **Predictable budgeting** – no surprise invoices when a workflow spikes.  
* **Portability** – every piece runs on standard containers or serverless runtimes, so I can move it later without rewriting.  
* **Learning surface** – the constraints force me to understand the underlying primitives (Docker, cron, event‑driven triggers) rather than leaning on a managed UI.

## Core free‑tier building blocks  

| Service | Free allowance (as of the current tier) | What I use it for |
|---------|------------------------------------------|-------------------|
| **GitHub Actions** | 2 000 minutes/month on Ubuntu runners, 5 concurrent jobs, 6 h max run time | CI/CD pipelines, nightly tests, artifact publishing |
| **GitLab CI/CD** | 400 CI minutes/month on shared runners, unlimited private repos | Alternative when a project lives on GitLab |
| **Cloudflare Workers (Free)** | 100 000 requests/day, 10 ms CPU per request | Edge‑side redirects, lightweight API glue |
| **Netlify Functions (Free)** | 125 k invocations/month, 10 s max execution | Form handling, webhook receivers |
| **n8n (self‑hosted on a $0 VPS via Oracle Cloud Free Tier)** | 1 CPU, 1 GB RAM, 50 GB block storage | Visual workflow orchestration, scheduled jobs, custom nodes |
| **IFTTT / Zapier (Free plans)** | 5 applets / 100 tasks per month | Quick “if this then that” prototypes without code |

All of these tiers have been stable for years; the numbers above are the publicly documented limits and rarely change without notice.

## End‑to‑end example: Nightly test suite on GitHub Actions  

### 1. Repository layout  

```
my‑project/
├─ .github/
│  └─ workflows/
│     └─ nightly‑tests.yml
├─ src/
│  └─ …                # application code
├─ tests/
│  └─ …                # pytest / jest / whatever
├─ Dockerfile          # optional, for a reproducible test env
└─ README.md
```

### 2. Workflow file (`.github/workflows/nightly‑tests.yml`)  

```yaml
name: Nightly Test Suite

on:
  schedule:
    # Runs at 02:30 UTC every day – adjust the cron to your preferred window
    - cron: "30 2 * * *"
  workflow_dispatch:   # manual trigger for debugging

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 30                # safety net against runaway suites
    strategy:
      matrix:
        python-version: ["3.10", "3.11"]   # test multiple runtimes in parallel
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}

      - name: Cache pip dependencies
        uses: actions/cache@v4
        with:
          path: ~/.cache/pip
          key: ${{ runner.os }}-pip-${{ hashFiles('requirements.txt') }}
          restore-keys: |
            ${{ runner.os }}-pip-

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt

      - name: Run test suite
        run: |
          pytest --maxfail=5 --tb=short -q

      - name: Upload coverage artifact
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: coverage-${{ matrix.python-version }}
          path: htmlcov/
```

**What this does**  

1. **Triggers** – a cron schedule (daily at 02:30 UTC) plus a manual button.  
2. **Matrix** – runs the same suite on two Python versions simultaneously, consuming two of the five concurrent‑job slots.  
3. **Caching** – restores the pip cache, shaving ~30 seconds per run.  
4. **Timeout** – caps each job at 30 minutes, well under the 6‑hour hard limit.  
5. **Artifacts** – stores HTML coverage reports for 90 days (GitHub’s default retention).  

With a typical suite of ~1 200 tests, each matrix leg finishes in ~4 minutes, costing ~8 minutes of the 2 000‑minute monthly budget. That leaves >1 900 minutes for other workflows.

## Second example: Scheduled data pull with self‑hosted n8n  

### 1. Provision the free Oracle Cloud VM  

* **Shape** – VM.Standard.E2.1.Micro (1 OCPU, 1 GB RAM).  
* **OS** – Ubuntu 22.04 LTS.  
* **Network** – open ports 22 (SSH) and 5678 (n8n UI) to your IP only.

### 2. Install Docker & n8n  

```bash
sudo
