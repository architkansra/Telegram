# Zero-cost automation

# Zero-Cost Automation: Building Reliable Workflows Without Spending a Dime

I’ve spent the last few years stitching together scripts, CI pipelines, and self‑hosted tools to keep my side projects running without a monthly bill. The pattern that repeats itself is simple: pick a free execution environment, write the smallest possible glue code, and let the platform handle scheduling and retries. Below is the exact playbook I use today, complete with the tools, commands, and the one trade‑off I still live with.

---

## 1. Why “zero‑cost” matters for a solo operator

* **Predictable budget** – No surprise invoices when a workflow spikes.
* **Portability** – All the pieces run on commodity Linux or in a free CI runner, so moving hosts is a copy‑paste job.
* **Learning curve** – You learn the underlying primitives (cron, webhooks, Git) instead of a vendor’s DSL.

---

## 2. The toolbox I actually run

| Category | Tool (free tier) | What it gives me | Typical limits |
|----------|------------------|------------------|----------------|
| **Scheduler** | `cron` on a $5/mo VPS (or a always‑on Raspberry Pi) | Runs any script every *n* minutes/hours | Requires a host you control |
| **CI/CD** | GitHub Actions (2 000 min/mo on private repos) | Executes containers on push, schedule, or `workflow_dispatch` | 2 000 min/month, 6 h max per job |
| **Workflow engine** | n8n self‑hosted (Docker) | Visual nodes for HTTP, DB, Google Sheets, etc. | You maintain the server |
| **Event bridge** | IFTTT / Zapier free tier (100 tasks/mo) | Quick webhook → Google Sheet / Slack / Email | 100 runs/month, limited actions |
| **Storage** | GitHub Packages / Docker Hub (public) / Cloudflare R2 (10 GB free) | Artifact storage for logs, backups, containers | Public only on Docker Hub; R2 free tier 10 GB |

All of these have a **hard $0 price tag** as long as you stay inside the quoted limits.

---

## 3. A concrete end‑to‑end example: Nightly static‑site backup to Cloudflare R2

> **Goal** – Every 6 hours, tar the `public/` folder of my Hugo site, encrypt it, and push it to an R2 bucket.  
> **Cost** – $0 (GitHub Actions minutes + 10 GB R2).  
> **Time to first run** – ~5 minutes.

### 3.1. Prerequisites (one‑time)

1. **Cloudflare account** → create an R2 bucket named `hugo-backups`.  
2. Generate an **API token** with `Object Read/Write` scope.  
3. Store the token and bucket endpoint as **GitHub repository secrets**:  
   * `R2_ACCOUNT_ID`  
   * `R2_ACCESS_KEY_ID`  
   * `R2_SECRET_ACCESS_KEY`  
   * `R2_BUCKET` (`hugo-backups`)  
   * `ENCRYPTION_PASSPHRASE` (any long random string).

### 3.2. The workflow file (`.github/workflows/backup.yml`)

```yaml
name: Backup Hugo public folder to R2

on:
  schedule:
    - cron: '0 */6 * * *'   # every 6 hours
  workflow_dispatch:        # manual trigger

jobs:
  backup:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - name: Checkout repo
        uses: actions/checkout@v4

      - name: Install Hugo (static site generator)
        run: |
          sudo apt-get update -y
          sudo apt-get install -y hugo

      - name: Build site (produces ./public)
        run: hugo --minify

      - name: Create encrypted tarball
        env:
          PASS: ${{ secrets.ENCRYPTION_PASSPHRASE }}
        run: |
          tar -czf - public | \
          openssl enc -aes-256-cbc -pbkdf2 -pass pass:"$PASS" -out backup-${{ github.run_id }}.tar.gz.enc

      - name: Upload to Cloudflare R2
        env:
          AWS_ACCESS_KEY_ID: ${{ secrets.R2_ACCESS_KEY_ID }}
          AWS_SECRET_ACCESS_KEY: ${{ secrets.R2_SECRET_ACCESS_KEY }}
          AWS_ENDPOINT_URL: https://${{ secrets.R2_ACCOUNT_ID }}.r2.cloudflarestorage.com
        run: |
          aws s3 cp backup-${{ github.run_id }}.tar.gz.enc \
            s3://${{ secrets.R2_BUCKET }}/backup-${{ github.run_id }}.tar.gz.enc \
            --endpoint-url $AWS_ENDPOINT_URL

      - name: Clean up local artifact
        if: always()
        run: rm -f backup-${{ github.run_id }}.tar.gz.enc
```

**What this does, step‑by‑step**

| Step | Command | Why it matters |
|------|---------|----------------|
| Checkout | `actions/checkout@v4` | Gives the runner the repo source. |
| Install Hugo | `apt-get install -y hugo` | No custom Docker image needed; 30 s install. |
| Build | `hugo --minify` | Generates the exact `public/` folder you want to back up. |
| Encrypt | `tar … | openssl enc …` | AES‑256 with a passphrase you control; the file never leaves the runner unencrypted. |
| Upload | `aws s3 cp … --endpoint-url …` | Uses the S3‑compatible API that R2 exposes. |
| Clean | `rm -f …` | Keeps
