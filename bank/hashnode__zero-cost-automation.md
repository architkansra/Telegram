# Zero-cost automation

# Zero-Cost Automation: Building a Production-Grade Stack Without Spending a Dollar

I've spent the last three years automating everything from invoice processing to social media scheduling without paying for a single SaaS subscription. My monthly tool bill is exactly $0. Here's the stack that actually works in production.

## The Core Philosophy

Zero-cost automation isn't about finding free tiers—it's about owning your infrastructure. Every "free tier" eventually gets priced out, rate-limited, or deprecated. When you control the runtime, the only limits are hardware and time.

My rule: if I can't self-host it on a $5 VPS or run it locally via cron, it doesn't exist.

## The Stack (All Open Source, All Self-Hosted)

### Orchestration: n8n (Self-Hosted)

Not the cloud version. The community edition running on a $5 DigitalOcean droplet (or Hetzner, Linode, whatever).

```yaml
# docker-compose.yml
version: '3.8'
services:
  n8n:
    image: n8nio/n8n:latest
    restart: unless-stopped
    ports:
      - "5678:5678"
    environment:
      - N8N_BASIC_AUTH_ACTIVE=true
      - N8N_BASIC_AUTH_USER=admin
      - N8N_BASIC_AUTH_PASSWORD=${N8N_PASSWORD}
      - N8N_HOST=${DOMAIN}
      - N8N_PORT=5678
      - N8N_PROTOCOL=https
      - NODE_ENV=production
      - WEBHOOK_URL=https://${DOMAIN}/
      - GENERIC_TIMEZONE=America/New_York
    volumes:
      - n8n_data:/home/node/.n8n
    networks:
      - internal

  postgres:
    image: postgres:15-alpine
    restart: unless-stopped
    environment:
      - POSTGRES_DB=n8n
      - POSTGRES_USER=n8n
      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    networks:
      - internal

volumes:
  n8n_data:
  postgres_data:

networks:
  internal:
```

**Why PostgreSQL instead of SQLite:** After losing two weeks of workflow history to a corrupted SQLite file during a droplet resize, I learned the hard way. PostgreSQL adds ~200MB RAM but survives reboots, resizes, and migrations.

**Resource usage on $5 droplet (1GB RAM):**
- n8n: ~350MB
- PostgreSQL: ~180MB
- Nginx + Certbot: ~50MB
- Headroom: ~420MB

That's enough for 50+ active workflows running every 5 minutes.

### Scheduling: Systemd Timers (Not Cron)

Cron emails you on failure. Systemd timers give you structured logs, dependencies, and `systemctl list-timers --all` visibility.

```ini
# /etc/systemd/system/invoice-processor.service
[Unit]
Description=Process incoming invoices
After=network-online.target
Wants=network-online.target

[Service]
Type=oneshot
User=automation
WorkingDirectory=/opt/automation/invoices
ExecStart=/usr/bin/python3 process_invoices.py
EnvironmentFile=/opt/automation/invoices/.env
StandardOutput=journal
StandardError=journal

# /etc/systemd/system/invoice-processor.timer
[Unit]
Description=Run invoice processor every 15 minutes

[Timer]
OnCalendar=*:0/15
Persistent=true
RandomizedDelaySec=5m

[Install]
WantedBy=timers.target
```

Enable: `systemctl enable --now invoice-processor.timer`

**The trade-off:** systemd timers don't have a pretty UI. You'll `journalctl -u invoice-processor -f` to debug. If you need a dashboard, that's what n8n's execution log is for.

### Webhooks & Ingress: Nginx + Cloudflare Tunnel

No open ports on the VPS. Cloudflare Tunnel (cloudflared) creates an outbound-only connection to Cloudflare's edge. Free, DDoS-protected, handles SSL.

```yaml
# /etc/cloudflared/config.yml
tunnel: automation-tunnel
credentials-file: /etc/cloudflared/credentials.json

ingress:
  - hostname: n8n.yourdomain.com
    service: http://localhost:5678
    originRequest:
      noTLSVerify: true
  - hostname: api.yourdomain.com
    service: http://localhost:8080
  - service: http_status:404
```

Run as a systemd service. Zero open ports on the droplet. `ufw default deny incoming` stays enabled.

### Data Layer: SQLite (for simple) / PostgreSQL (for shared)

Most of my automations are single-worker, single-purpose. SQLite is perfect—zero config, portable, backs up with `cp`.

```python
# Lightweight pattern I use everywhere
import sqlite3
from contextlib import contextmanager

DB_PATH = "/opt/automation/data/automation.db"

@contextmanager
def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()

def init_db():
    with db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS processed_files (
                id INTEGER PRIMARY KEY,
                file_hash TEXT UNIQUE NOT NULL,
                processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                metadata JSON
            )
        """)
        conn.commit()
```

**When I upgrade to PostgreSQL:** multiple workers, complex queries, or n8n needing a shared backend. The migration is a one-time `pgloader` run.

### Secrets: SOPS + age

Never commit `.env` files. Encrypt them with SOPS and age keys.

```bash
# Generate age key once
age-keygen -o ~/.config/sops/age/keys.txt

# Encrypt
sops --encrypt --age age1... --input-type dotenv .env > .env.enc

# Decrypt at runtime (in systemd service)
ExecStartPre=/usr/bin/sops --decrypt --output /opt/automation/invoices/.env /opt/automation/invoices/.env.enc
```

The decrypted `.env` exists only in memory during the service run. The encrypted `.env.enc` lives in git.

### Monitoring: Uptime Kuma (Self-Hosted)

Another container on the same droplet. Monitors n8n health endpoint, API endpoints, certificate expiry.

```yaml
# Added to docker-compose.yml
  uptime-kuma:
    image: louislam/uptime-kuma:1
    restart: unless-stopped
    volumes:
      - uptime_kuma_data:/app/data
    networks:
      - internal
    # Exposed via Cloudflare Tunnel ingress rule
```

Push notifications via ntfy
