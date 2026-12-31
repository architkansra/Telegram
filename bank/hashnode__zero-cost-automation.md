# Zero-cost automation

# Zero‑Cost Automation: Building Reliable Workflows Without Spending a Dime

I’ve run dozens of production‑grade pipelines without ever paying for a CI/CD platform. The trick is stitching together free tiers, open‑source tooling, and a little bit of scripting. Below is the exact playbook I follow every time I need a new automated task — whether it’s a nightly database backup, a weekly report generator, or a continuous deployment pipeline for a side project.

---

## Why Zero‑Cost Matters

* **Predictable budget** – No surprise invoices when a workflow spikes.
* **Portability** – All the pieces run on standard Linux containers, so moving between hosts is a copy‑paste job.
* **Learning curve** – You learn the underlying mechanics (cron, shell, Git) instead of a vendor’s DSL.

---

## My Zero‑Cost Toolbox

| Tool | Free Tier Limits (as of the last time I checked) | What I Use It For |
|------|---------------------------------------------------|-------------------|
| **GitHub Actions** | 2,000 minutes/month for private repos, 500 MB artifact storage | CI/CD, scheduled jobs, matrix builds |
| **GitLab CI/CD** | 400 minutes/month per namespace, 1 GB artifact storage | Alternative when I need more concurrent runners |
| **n8n (self‑hosted)** | Unlimited runs on any VM; I run it on Oracle Cloud Free Tier (2 OCPU, 24 GB RAM) | Visual workflow orchestration, webhook handling |
| **Cron (systemd timers)** | Unlimited on any Linux box | Simple one‑liner scripts, log rotation |
| **rclone** | Unlimited, open source | Cloud‑storage sync (Google Drive, OneDrive, S3‑compatible) |
| **SQLite + Litestream** | Unlimited, file‑based | Lightweight DB backups with continuous replication |
| **Healthchecks.io (free tier)** | 20 checks, 1 minute interval | Dead‑man’s switch for every scheduled job |

All of these run on commodity Linux (Ubuntu 22.04 LTS, Debian 12, or Alpine) — no proprietary agents required.

---

## Step‑by‑Step Example: Nightly PostgreSQL Backup to Google Drive

> **Goal** – Dump a 2 GB PostgreSQL database every night, compress it, and store the last 14 days in a Google Drive folder.  
> **Cost** – $0.  
> **Time to first run** – ~15 minutes.

### 1. Prepare the host

```bash
# On a fresh Ubuntu VM (Oracle Free Tier works great)
sudo apt-get update && sudo apt-get install -y postgresql-client rclone cron
```

### 2. Configure rclone for Google Drive

```bash
rclone config   # Follow the interactive prompts: name = gdrive, type = drive, scope = drive.file
# After auth, note the remote name (e.g., gdrive)
```

### 3. Write the backup script (`/usr/local/bin/pg-backup.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail

DB_HOST="db.internal"
DB_NAME="app_prod"
DB_USER="backup_user"
RETENTION_DAYS=14
DEST="gdrive:backups/postgres"

TIMESTAMP=$(date -u +"%Y%m%dT%H%M%SZ")
FILE="/tmp/${DB_NAME}-${TIMESTAMP}.dump.gz"

# Dump + compress in one pipe (≈ 30 s for 2 GB on 2 vCPU)
pg_dump -h "$DB_HOST" -U "$DB_USER" -d "$DB_NAME" | gzip -c > "$FILE"

# Upload
rclone copy "$FILE" "$DEST" --progress

# Prune old files (keep last 14)
rclone delete "$DEST" --min-age "${RETENTION_DAYS}d" --rmdirs

# Clean up local temp
rm -f "$FILE"
```

Make it executable:

```bash
sudo chmod +x /usr/local/bin/pg-backup.sh
```

### 4. Schedule with a systemd timer (more reliable than cron)

**/etc/systemd/system/pg-backup.service**

```ini
[Unit]
Description=Nightly PostgreSQL backup to Google Drive
After=network-online.target
Wants=network-online.target

[Service]
Type=oneshot
ExecStart=/usr/local/bin/pg-backup.sh
User=ubuntu
```

**/etc/systemd/system/pg-backup.timer**

```ini
[Unit]
Description=Run pg-backup daily at 02:30 UTC

[Timer]
OnCalendar=*-*-* 02:30:00
Persistent=true
RandomizedDelaySec=15m

[Install]
WantedBy=timers.target
```

Enable and start:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now pg-backup.timer
```

### 5. Add a dead‑man’s switch (Health
