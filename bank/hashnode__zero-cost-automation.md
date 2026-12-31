# Zero-cost automation

# Zero‑Cost Automation That Still Scales

I’ve spent the last few years stitching together free services and open‑source tools to keep repetitive work off my plate. The goal isn’t just “free” – it’s “free *and* reliable enough to run without babysitting.” Below is the exact stack I use, the steps to get it running, and the one trade‑off I accept.

---

## 1. Core Philosophy

| Principle | How I Apply It |
|-----------|----------------|
| **No recurring spend** | Only services with a genuine free tier or fully self‑hosted options. |
| **Version‑controlled** | Every workflow lives in a Git repo so I can roll back or audit. |
| **Observable** | Logs, metrics, and alerts are built‑in, not an afterthought. |
| **Portable** | Moving a job from GitHub Actions to GitLab CI takes < 10 minutes. |

---

## 2. Toolbox (All $0)

| Category | Tool | Why It Stays Free |
|----------|------|-------------------|
| **CI/CD** | GitHub Actions (2 000 min/mo on public repos) | Generous minutes, native YAML, marketplace actions. |
| **Self‑hosted runner** | `act` locally + a tiny VPS (≈ $0 if you already have a spare box) | Runs the same YAML offline, no minute limits. |
| **Workflow engine** | n8n (self‑hosted via Docker) | Visual nodes, 400+ integrations, no SaaS limits. |
| **Event bridge** | Huginn (Docker) | “Agents” that scrape, watch RSS, hit APIs – all on your hardware. |
| **Scheduling** | systemd timers / cron on the same VPS | Zero‑dependency, rock‑solid. |
| **Secrets** | GitHub Encrypted Secrets + `sops` for local files | No extra vault service needed. |
| **Monitoring** | Prometheus + Grafana (both Docker) | Pull metrics from n8n, Huginn, custom scripts. |
| **Notifications** | ntfy.sh (self‑hosted) or Gotify | Push to phone/desktop without a paid plan. |

> **One honest limitation** – The free tier of GitHub Actions caps you at 2 000 minutes per month on private repos. If a workflow spikes (e.g., a massive test matrix), you’ll hit the ceiling and the run will queue. I mitigate this by moving heavy jobs to the self‑hosted runner on my VPS.

---

## 3. End‑to‑End Example: Daily Backup → Encrypt → Push → Notify

### 3.1. Repository Layout

```
repo/
├─ .github/
│  └─ workflows/
│     └─ backup.yml
├─ scripts/
│  ├─ backup.sh
│  └─ encrypt.sh
├─ docker/
│  ├─ n8n.dockerfile
│  └─ docker-compose.yml
└─ README.md
```

### 3.2. `backup.sh` – 12 lines, runs in < 30 s

```bash
#!/usr/bin/env bash
set -euo pipefail

# 1. Dump Postgres (assumes PGPASSWORD in env)
pg_dump -h "$PGHOST" -U "$PGUSER" "$PGDATABASE" > /tmp/dump.sql

# 2. Tar + gzip (≈ 15 MB for a 200 MB DB)
tar -czf /tmp/backup_$(date +%F).tar.gz /tmp/dump.sql

# 3. Output path for next step
echo "/tmp/backup_$(date +%F).tar.gz"
```

### 3.3. `encrypt.sh` – AES‑256 via `age`

```bash
#!/usr/bin/env bash
set -euo pipefail
FILE=$1
age -r "$AGE_PUBLIC_KEY" -o "${FILE}.age" "$FILE"
echo "${FILE}.age"
```

### 3.4. GitHub Actions Workflow (`.github/workflows/backup.yml`)

```yaml
name: Daily DB Backup
on:
  schedule:
    - cron: '15 2 * * *'   # 02:15 UTC – runs on GitHub’s runners
  workflow_dispatch:       # manual trigger

jobs:
  backup:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    env:
      PGHOST: ${{ secrets.PGHOST }}
      PGUSER: ${{ secrets.PGUSER }}
      PGPASSWORD: ${{ secrets.PGPASSWORD }}
      PGDATABASE: ${{ secrets.PGDATABASE }}
      AGE_PUBLIC_KEY: ${{ secrets.AGE_PUBLIC_KEY }}
    steps:
      - uses: actions/checkout@v4

      - name: Run backup script
        id: dump
        run: |
          path=$(bash scripts/backup.sh)
          echo "dump_path=$path" >> $GITHUB_OUTPUT

      - name: Encrypt
        id: enc
        run: |
          enc_path=$(bash scripts/encrypt.sh "${{ steps.dump.outputs.dump_path }}")
          echo "enc_path=$enc_path" >> $GITHUB_OUTPUT

      - name: Upload artifact (retention 30 days)
        uses: actions/upload-artifact@v4
        with:
          name: db-backup
          path: ${{ steps.enc.outputs.enc_path }}
          retention-days: 30

      - name: Notify via ntfy
        run: |
          curl -H "Title: DB Backup ✅" \
               -H "Tags: database,backup" \
               -d "Encrypted backup stored as artifact" \
               https://ntfy.example.com/alerts
```

**Result:** Every night the database is dumped, compressed, encrypted, stored as a GitHub Actions artifact (30‑day retention), and a push notification lands on my phone. No external storage bill, no manual steps.

---

## 4. Scaling the Pattern

| New Task | Reusable Piece | Added Eff
