# Zero-cost automation

# Zero‑Cost Automation

I built a fully automated workflow without spending a single dollar. Below is the exact setup I used, the tools I chose, and the practical trade‑off I accept.

## The Core Idea
I wanted a system that runs recurring tasks without any recurring fees. The solution combines three free components:

1. **GitHub Actions** – free for public repositories and for private repos with a limited number of minutes per month.
2. **n8n (self‑hosted)** – an open‑source workflow engine that runs on a cheap virtual machine.
3. **Google Sheets** – free spreadsheet service that I use as a data store and trigger source.

## Step‑by‑Step Implementation

### 1. Create the GitHub repository
- I created a new repository called `zero-cost-automation`.
- Inside, I added a folder named `workflows`.

### 2. Write the Python script
- File: `script.py`
- Language: Python 3.9
- Dependencies: `requests`, `pandas`
- Functionality: fetches data from a public API, normalizes it with pandas, and appends a new row to a Google Sheet via the Sheets API.

### 3. Set up the GitHub Actions workflow
File: `.github/workflows/automation.yml`

```yaml
name: Run Automation
on:
  schedule:
    - cron: '0 * * * *'   # every hour, expressed in UTC
  workflow_dispatch:      # manual trigger
jobs:
  execute:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.9'

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt

      - name: Run script
        env:
          GOOGLE_APPLICATION_CREDENTIALS: ${{ secrets.GOOGLE_CREDS }}
        run: python script.py
```

- The `cron` expression runs the workflow on the hour, every hour.
- `workflow_dispatch` lets me trigger it manually when needed.
- All secrets (Google service‑account JSON) are stored in the repository’s **Secrets** UI; no cost incurred.

### 4. Deploy n8n on a free‑tier VM
- I chose **Oracle Cloud Free Tier** (always‑free VM instance with 1 CPU, 1 GB RAM).
- SSH into the VM, installed Docker, and ran:
  ```bash
  docker run -p 5678:5678 -d n8n/n8n
  ```
- n8n’s UI is reachable at `http://<VM_IP>:5678`.
- I created a workflow that:
  1. Triggers on a **Webhook** node (the same endpoint used by the GitHub Action).
  2. Calls the Python script via a **Shell Command** node.
  3. Sends a confirmation email using Gmail (free).

### 5. Connect Google Sheets as the data store
- In Google Sheets, I created a sheet with columns: `timestamp`, `value`, `source`.
- In n8n, a **Google Sheets** node reads the latest row and writes a new row after each script execution.
- The sheet is accessed via the same service‑account credentials used by the script, keeping everything free.

## Concrete Numbers and Tools

| Component               | Tool / Service                | Cost | Key Settings |
|-------------------------|------------------------------|------|--------------|
| Version control & CI    | GitHub (public repo
