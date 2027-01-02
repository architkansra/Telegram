# Zero-cost automation

# Zero‑Cost Automation: Building Reliable Workflows Without Spending a Dime  

I’ve spent the last few years stitching together free services, open‑source tools, and a handful of scripts to keep repetitive work off my plate. The result is a set of pipelines that run continuously, cost nothing, and require only a few minutes of upkeep each month. Below is the exact stack I use, the steps to get a basic workflow running, and the one trade‑off I’ve learned to live with.

---

## Why I Stick to Free Tiers  

* **Predictable budget** – No surprise invoices when a job spikes.  
* **Portability** – Most free services expose standard APIs (REST, webhooks, cron) so I can move a workflow elsewhere if a provider changes its limits.  
* **Learning curve** – Working within constraints forces me to understand the underlying mechanics (queues, retries, idempotency) rather than relying on a managed “magic” layer.

---

## My Zero‑Cost Toolchain  

| Layer | Tool (free tier) | Typical limits I work within |
|-------|------------------|------------------------------|
| **Scheduler** | GitHub Actions (cron) | 2,000 minutes/month per repository |
| **Orchestration** | n8n (self‑hosted on a 1 vCPU/2 GB RAM VPS) | Unlimited executions, limited by VPS resources |
| **Event bridge** | IFTTT / Zapier free plans | 5 app‑lets / 100 tasks per month each |
| **Storage** | GitHub Repos (git LFS for binaries) | 1 GB per repo, 100 GB total |
| **Compute** | GitHub Codespaces (free 60 h/month) or local machine | 2 CPU, 4 GB RAM per session |
| **Monitoring** | UptimeRobot (free 50 monitors) | 5‑minute checks |

All of these services have a generous free tier that covers a personal‑scale workload (≈ 10 k‑task runs per month). If you need more, the same patterns scale to paid plans without rewriting code.

---

## Step‑by‑Step: A Concrete Example – Automated Markdown Backup  

**Goal** – Every night, commit the contents of a local `notes/` folder to a private GitHub repo, preserving history and keeping the repo size under 500 MB.

### 1. Prepare the repository  

```bash
# On your machine
git init notes-backup
cd notes-backup
git remote add origin git@github.com:yourname/notes-backup.git
# Enable Git LFS for any binary assets (PDFs, images)
git lfs install
git lfs track "*.pdf" "*.png" "*.jpg"
git add .gitattributes
git commit -m "init LFS"
git push -u origin main
```

### 2. Create a GitHub Actions workflow  

File: `.github/workflows/backup.yml`

```yaml
name: Nightly notes backup
on:
  schedule:
    - cron: '0 2 * * *'   # 02:00 UTC daily
  workflow_dispatch:      # manual trigger

jobs:
  backup:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repo (with LFS)
        uses: actions/checkout@v4
        with:
          lfs: true
          token: ${{ secrets.GH_TOKEN }}

      - name: Sync local notes folder
        run: |
          # The repo is cloned at $GITHUB_WORKSPACE
          rsync -av --delete ~/notes/ $GITHUB_WORKSPACE/notes/

      - name: Commit & push changes
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git add notes/
          if ! git diff --cached --quiet; then
            git commit -m "Automated backup $(date +'%Y-%m-%d')"
            git push
          else
            echo "No changes to commit"
          fi
```

* **Why `rsync`?** It only transfers changed files, keeping the Action runtime under 30 seconds (well within the 2,000‑minute quota).  
* **Secret `GH_TOKEN`** – a classic personal access token with `repo` scope, stored once in the repository settings.

### 3. Verify locally (optional)  

```bash
# Simulate the Action locally with act (https://github.com/nektos/act)
act -j backup -s GH_TOKEN=your_token_here
```

If the run finishes with “No changes to commit” or a green check, the pipeline is ready.

### 4. Add a lightweight monitor  

Create an UptimeRobot HTTP monitor that hits the GitHub Actions badge URL (`https://github.com/yourname/notes-backup/workflows/Nightly%20notes%20backup/badge.svg`). If the badge turns red, you’ll get an email within five minutes.

---

## Scaling the Pattern  

| Need | Adjustment | Cost impact |
|------|------------|-------------|
| More frequent runs (hourly) | Switch cron to `0 * * * *` and move heavy work to n8n on the VPS | Still free; VPS cost ≈ $4/mo if you need a dedicated box |
| Parallel jobs (multiple folders) | Add matrix strategy in the workflow (`strategy.matrix.folder: [notes, drafts, assets]`) | Consumes more Action minutes; stay under 2,000 min/mo |
| Larger binary assets | Enable Git LFS and prune old versions with `git lfs prune` quarterly | No extra cost; LFS storage counted
