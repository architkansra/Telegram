# Automation side hustles

# Building a Low‑Maintenance Automation Side Hustle: A Repeatable Playbook

I’ve run a handful of tiny automation products that each bring in a few hundred dollars a month with almost no daily work. Below is the exact process I follow, the tools I rely on, and the one trade‑off I’ve learned to accept.

---

## 1. Pick a repeatable, high‑value task

| Criteria | Why it matters |
|----------|----------------|
| **Frequency** – runs at least once a day | Guarantees recurring revenue |
| **Data‑rich** – produces a CSV, JSON, or PDF | Easy to package and sell |
| **Low legal risk** – public data or clear‑license APIs | Avoids takedown notices |

Typical candidates I’ve used:  
* Scraping public‑sector procurement notices and turning them into a daily digest.  
* Pulling price histories from an open‑source e‑commerce API and generating a “price‑drop” alert sheet.  
* Aggregating GitHub release notes for a niche framework into a weekly changelog.

---

## 2. Prototype locally with a single script

```python
# fetch.py
import requests, csv, os
from datetime import datetime

API = "https://api.example.com/v1/items"
OUT = "data/items_{:%Y%m%d}.csv".format(datetime.utcnow())

def main():
    resp = requests.get(API, timeout=10)
    resp.raise_for_status()
    rows = resp.json()["results"]

    os.makedirs("data", exist_ok=True)
    with open(OUT, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

if __name__ == "__main__":
    main()
```

* **Cost** – $0 (local machine).  
* **Time** – ~30 minutes to get a clean CSV.  
* **Verification** – Open the file, spot‑check 5 rows, confirm column names.

---

## 3. Harden the script for production

| Hardening step | Tool / command |
|----------------|----------------|
| **Virtual env** | `python -m venv .venv && source .venv/bin/activate` |
| **Dependencies** | `pip install requests pandas tenacity` |
| **Retry logic** | `tenacity.retry(stop=tenacity.stop_after_attempt(3), wait=tenacity.wait_exponential(multiplier=2))` |
| **Logging** | `logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")` |
| **Config via env** | `API = os.getenv("SOURCE_API")` |

Commit the repo, add a `Dockerfile` so the same image runs anywhere:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENTRYPOINT ["python", "fetch.py"]
```

---

## 4. Deploy on a $5‑$10 VPS

| Provider | Monthly cost | Specs |
|----------|--------------|-------|
| **DigitalOcean** | $6 | 1 vCPU, 1 GB RAM, 25 GB SSD |
| **Hetzner** | €4.50 | 1 vCPU, 2 GB RAM, 20 GB SSD |
| **Vultr** | $5 | 1 vCPU, 1 GB RAM, 25 GB SSD |

Steps (run once):

```bash
# 1. Create a non‑root user
adduser bot && usermod -aG docker bot

# 2. Install Docker & Compose
curl -fsSL https://get.docker.com | sh
apt-get install -y docker-compose-plugin

# 3. Pull the image (push to GHCR first)
docker pull ghcr.io/yourname/automation-fetch:latest

# 4. systemd timer (runs daily at 02:30 UTC)
cat > /etc/systemd/system/fetch.service <<'EOF'
[Unit]
Description=Fetch automation data
After=network-online.target
Wants=network-online.target

[Service]
User=bot
WorkingDirectory=/home/bot
ExecStart=/usr/bin/docker run --rm \
  -e SOURCE_API=https://api.example.com/v1/items \
  -v /home/bot/output:/app/data \
  ghcr.io/yourname/automation-fetch:latest
EOF

cat > /etc/systemd/system/fetch.timer <<'EOF'
[Unit]
Description=Run fetch daily

[Timer]
OnCalendar=*-*-* 02:30:00
Persistent=true

[Install]
WantedBy=timers.target
EOF

systemctl daemon-reload
systemctl enable --now fetch.timer
```

* **Result** – A fresh CSV lands in `/home/bot/output/` every morning.  
* **Monitoring** – `journalctl -u fetch.service -f` shows success/failure instantly.

---

## 5. Package the output for buyers

1. **Create a tiny static site** (GitHub Pages, Netlify, or Cloudflare Pages) that lists the latest file with a download button.  
2. **Add a Stripe Checkout session** (one‑time $12 or subscription $9/mo).  
3. **Automate fulfillment** with a 30‑line Python webhook:

```python
# fulfill.py (Flask)
import os, stripe, sendgrid
from flask import Flask, request
