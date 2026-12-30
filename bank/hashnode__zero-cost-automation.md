# Zero-cost automation

# Zero‑Cost Automation: Building Reliable Workflows Without Spending a Dollar  

I’ve spent the last few years stitching together scripts, APIs, and free‑tier services to keep my side projects running without a monthly bill. The pattern that repeats is simple: pick a trigger, define a tiny transformation, and push the result somewhere useful. Below is the exact stack I use, the steps to wire it together, and the one trade‑off I accept every time.

---

## 1. Choose a trigger that costs nothing  

| Trigger source | Free tier limits | Why it works for me |
|----------------|------------------|---------------------|
| **GitHub Actions** (scheduled workflow) | 2,000 minutes/month on public repos | Runs on a cron schedule, no server to maintain |
| **GitLab CI/CD** (pipeline schedules) | 400 minutes/month on free tier | Same idea, useful if the repo lives on GitLab |
| **n8n cloud (self‑hosted on a free VPS)** | Unlimited runs if you host it yourself | Visual editor, easy to debug |
| **IFTTT** (applets) | 3 applets free | Good for quick “if this then that” without code |

I default to **GitHub Actions** because the YAML lives next to the code, version‑controlled, and the 2,000‑minute quota covers a daily job with a comfortable margin.

---

## 2. Define the minimal work unit  

A “job” should do **one** thing and finish in < 30 seconds. Example:  

```yaml
# .github/workflows/daily-sync.yml
name: Daily data sync
on:
  schedule:
    - cron: '0 3 * * *'   # 03:00 UTC every day
jobs:
  sync:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Install deps
        run: pip install -r requirements.txt
      - name: Run sync script
        env:
          API_KEY: ${{ secrets.API_KEY }}
        run: python sync.py
```

*`sync.py`* reads a public CSV, filters rows where `status == "active"`, and writes a JSON file to the repo’s `data/` folder. The whole run averages **12 seconds** and consumes ~0.2 minutes of the quota.

---

## 3. Persist the output where the next step can read it  

| Destination | Free tier | Access method |
|-------------|-----------|---------------|
| **GitHub repo (commit + push)** | Unlimited public repos | `git push` from the workflow |
| **GitHub Gist (secret)** | Unlimited | `gh gist create` |
| **Firebase Realtime Database (Spark plan)** | 1 GB storage, 10 GB/month download | REST API |
| **Supabase (free tier)** | 500 MB DB, 2 GB bandwidth | PostgREST |

I commit the generated JSON back to the same repo. The commit message includes the run ID (`github.run_id`) so I can trace any anomaly later.

```yaml
- name: Commit & push changes
  run: |
    git config user.name "github-actions[bot]"
    git config user.email "github-actions[bot]@users.noreply.github.com"
    git add data/active.json
    git commit -m "Update active.json (run ${{ github.run_id }})" || echo "No changes"
    git push
```

---

## 4. Consume the artifact downstream  

A static site (Hugo, Next.js, Astro) reads `data/active.json` at build time. The site is hosted on **GitHub Pages** (free for public repos) or **Netlify** (free tier). The build pipeline is another GitHub Action that triggers on `push` to `main`.

```yaml
# .github/workflows/deploy.yml
name: Deploy site
on:
  push:
    branches: [main]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Setup Node
        uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci && npm run build
      - name: Deploy to GitHub Pages
        uses: peaceiris/actions-gh-pages@v3
        with:
          github_token: ${{ secrets.GITHUB_TOKEN }}
          publish_dir: ./public
```

The site rebuilds automatically whenever the data file changes — zero manual steps.

---

## 5. Add observability without a paid SaaS  

* **Workflow run logs** – already in the Actions UI.  
* **Slack / Discord webhook** – one‑liner in the workflow to post success/failure.  

```yaml
- name: Notify Discord
  if: always()
  run: |
    STATUS="${{ job.status }}"
    curl -H "Content-Type: application/json" \
      -d "{\"content\":\"✅ Daily sync $STATUS (run ${{ github.run_id }})\n<https://github.com/${{ github.repository }}/actions/runs/${{ github.run_id }}|View logs>\"}" \
      ${{ secrets.DISCORD_WEBHOOK }}
```

The webhook URL lives in repository secrets, so no credentials leak.

---

## 6. The honest limitation  

**Execution time ceiling** – GitHub Actions gives 2,000 minutes/month on public repos. A daily 30‑second job uses ~15 minutes/month, leaving plenty of headroom. However, if you need **parallel** runs (e.g., processing 50 independent feeds simultaneously) you’ll hit the quota fast. The workaround is to **batch** work into a single longer job or move the heavy lifting to a self‑hosted runner (which is free but requires a machine you control).  

I accept this trade‑off because the simplicity of a fully managed, version‑controlled pipeline outweighs the occasional need to spin up a tiny VPS for burst workloads.

---

## 7. Checklist for a new zero‑cost automation  

1. **Identify the trigger** (cron, webhook, repo event).  
2. **Write a single‑purpose script** (< 30 s runtime).  
3. **Store secrets** in the CI provider’s secret store.  
4. **Persist output** in a location the next step can read (repo, Gist, free DB).  
5. **Add a tiny notification** (Discord/
