# Zero-cost automation

# How I Automate 80% of My Repetitive Work Without Paying a Cent

I used to copy-paste the same JSON payloads between Postman and my terminal twelve times a day. Then I'd manually rename screenshots, move them to the right folder, and update a spreadsheet. The breaking point came when I spent three hours on a Friday reformatting 200 CSV rows because the upstream API changed a field name from `user_id` to `id`.

That weekend I built a system that now handles all of it. Zero monthly cost. Runs on hardware I already own.

## The Stack That Costs Nothing

**Hardware:** A 2019 Mac mini sitting in my closet (8GB RAM, 256GB SSD). Could be any always-on machine — Raspberry Pi 4, old laptop, desktop you leave running.

**Core tools:**
- **cron** — native scheduler, no daemon to manage
- **Python 3.11+** — standard library covers 90% of what I need
- **sqlite3** — embedded database, zero config, survives reboots
- **rsync** — file sync with resume, bandwidth limiting, checksum verification
- **ImageMagick** — batch image processing (`mogrify -resize 1200x -quality 85 *.png`)
- **jq** — JSON slicing in shell pipelines
- **GitHub Actions** — 2,000 free minutes/month for cloud-triggered workflows

**One paid piece:** A $5/year domain for webhook endpoints. Optional — you can use ngrok's free tier or Cloudflare tunnels.

## Three Automations That Save Me 15 Hours Weekly

### 1. API Response Archival (Saves ~6 hrs/week)

Every time I hit an external API during development, the request/response pair gets stored automatically.

```python
# ~/.local/bin/api_logger.py
import sqlite3, json, sys, uuid
from datetime import datetime
from pathlib import Path

DB = Path.home() / ".api_log.db"

def init():
    with sqlite3.connect(DB) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS calls (
                id TEXT PRIMARY KEY,
                timestamp TEXT,
                method TEXT,
                url TEXT,
                request_headers TEXT,
                request_body TEXT,
                response_status INTEGER,
                response_headers TEXT,
                response_body TEXT,
                latency_ms INTEGER
            )
        """)

def log_call(method, url, req_headers, req_body, resp):
    call_id = str(uuid.uuid4())[:8]
    with sqlite3.connect(DB) as conn:
        conn.execute("""
            INSERT INTO calls VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            call_id,
            datetime.utcnow().isoformat(),
            method,
            url,
            json.dumps(dict(req_headers)),
            json.dumps(req_body) if req_body else None,
            resp.status_code,
            json.dumps(dict(resp.headers)),
            resp.text,
            int(resp.elapsed.total_seconds() * 1000)
        ))
    return call_id
```

I wrap `requests.Session` with a subclass that calls `log_call` on every request. The database now has 47,000 entries. When the payment provider changed their error format last quarter, I queried:

```sql
SELECT response_body FROM calls 
WHERE url LIKE '%payments%' 
AND response_status >= 400 
ORDER BY timestamp DESC LIMIT 20;
```

Found the pattern change in 30 seconds. Previously: grep through logs for an hour.

**Trade-off:** The database grows ~200MB/month. I run a monthly cron to archive anything older than 90 days to a compressed Parquet file on Backblaze B2 (first 10GB free).

### 2. Screenshot Pipeline (Saves ~4 hrs/week)

Documentation screenshots used to be: capture → rename → resize → optimize → move to repo → commit. Now:

```bash
# ~/bin/screenshot-pipeline.sh
#!/bin/bash
WATCH_DIR="$HOME/Pictures/Screenshots"
TARGET_DIR="$HOME/projects/docs-site/static/img/auto"
LOG="$HOME/.screenshot_pipeline.log"

inotifywait -m -e close_write --format "%f" "$WATCH_DIR" | while read file; do
    # Skip non-images
    [[ "$file" =~ \.(png|jpg|webp)$ ]] || continue
    
    src="$WATCH_DIR/$file"
    # Wait for file to finish writing
    sleep 0.5
    
    # Generate semantic name: feature-area-description-timestamp
    timestamp=$(date -u +"%Y%m%d-%H%M%S")
    base="${file%.*}"
    # If filename already descriptive, keep it
    if [[ ${#base} -gt 15 ]]; then
        new_name="${base}-${timestamp}.webp"
    else
        new_name="capture-${timestamp}.webp"
    fi
    
    dest="$TARGET_DIR/$new_name"
    
    # Convert, resize, optimize in one pass
    magick "$src" -resize "1600x>" -quality 82 -strip "$dest" 2>>"$LOG"
    
    # Clean up original
    rm "$src"
    
    echo "$(date -u) Processed $file -> $new_name" >> "$LOG"
done
```

Run via systemd user service (or launchd on macOS). Watches the default screenshot folder. Every capture gets converted to WebP, capped at 1600px wide, stripped of EXIF, and dropped into my docs repo's static folder. I `git add -A && git commit -m "auto: screenshots $(date +%F)"` once a week.

**Limitation:** `inotifywait` doesn't survive sleep/wake reliably on Linux. On macOS I use `fswatch` with a launchd plist. If you dual-boot or suspend frequently, add a cron that runs `rsync` as a fallback.

### 3. GitHub Issue → Notion Sync (Saves ~5 hrs/week)

My team tracks work in GitHub Issues but stakeholders live in Notion. Manual sync was a dedicated role. Now a GitHub Action runs on every issue event:

```yaml
# .github/workflows/sync-notion.yml
name: Sync Issues to Notion
on:
  issues:
    types: [opened, closed, reopened, edited, labeled, unlabeled]
  issue_comment:
    types: [created, edited]

jobs:
  sync:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@v4
      
      - name: Sync to Notion
        env:
          NOTION_TOKEN: ${{ secrets.NOTION_TOKEN }}
          NOTION_DB_ID: ${{ secrets.NOTION_DB_ID }}
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          python - << 'EOF'
          import os, json, requests, sys
          
          notion_headers = {
              "Authorization":
