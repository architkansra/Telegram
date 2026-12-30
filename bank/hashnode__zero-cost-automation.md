# Zero-cost automation

# Building Zero‑Cost Automation Pipelines That Run Forever

I started automating repetitive tasks because I hated copying the same CSV file into a spreadsheet every morning. The first script saved me ten minutes a day; the second saved an hour. When I added a third, the time savings compounded and I realized I could run the whole chain without paying a cent for hosting or SaaS subscriptions. Below is the exact stack and the step‑by‑step workflow I use today.

## The core principle  

**Run everything on infrastructure you already control.**  
If you have a laptop, a Raspberry Pi, or a spare VPS with a free tier, you already own the compute. The only cost is electricity, which is negligible for the lightweight jobs I describe.

## Tools that cost nothing (and why I chose them)

| Tool | What it does | Free tier limits I stay inside |
|------|--------------|--------------------------------|
| **cron / systemd timers** | Schedule scripts on any Linux box | Unlimited |
| **GitHub Actions** | Run CI/CD jobs on GitHub’s runners | 2,000 minutes/month on private repos |
| **n8n (self‑hosted)** | Visual workflow engine with 200+ nodes | Runs on my own hardware, no exec‑limit |
| **SQLite** | Embedded database for state & logs | Unlimited, file‑based |
| **rclone** | Sync files to any cloud storage (Google Drive, OneDrive, etc.) | Free API quotas from providers |
| **Python 3.11 + standard library** | Glue code, parsing, API calls | No external dependencies required |

All of these run on a single $0 /month DigitalOcean droplet (the “starter” tier) that I keep alive for other side projects. If you prefer a home server, a Raspberry Pi 4 (4 GB) draws ~3 W idle—about $3 /year in electricity.

## A concrete end‑to‑end example  

**Goal:** Pull a daily sales export from an internal FTP server, transform it, and append the clean rows to a Google Sheet that the sales team reads.

### 1. Write the extraction script (≈30 lines)

```python
# fetch_sales.py
import ftplib, csv, io, os, sys
from pathlib import Path

FTP_HOST = os.getenv("FTP_HOST")
FTP_USER = os.getenv("FTP_USER")
FTP_PASS = os.getenv("FTP_PASS")
REMOTE_PATH = "/exports/sales_latest.csv"
LOCAL_PATH = Path("/tmp/sales_latest.csv")

def download():
    with ftplib.FTP(FTP_HOST) as ftp:
        ftp.login(FTP_USER, FTP_PASS)
        with LOCAL_PATH.open("wb") as f:
            ftp.retrbinary(f"RETR {REMOTE_PATH}", f.write)

if __name__ == "__main__":
    download()
    sys.exit(0)
```

*No third‑party packages; runs on the system Python.*

### 2. Transform & load (≈45 lines)

```python
# transform_load.py
import csv, sqlite3, os, sys
from pathlib import Path
import gspread
from oauth2client.service_account import ServiceAccountCredentials

DB_PATH = Path("/var/lib/automation/sales.db")
SHEET_KEY = os.getenv("GSHEET_KEY")
CREDS_FILE = Path("/etc/automation/gsheets_creds.json")

def init_db():
    with sqlite3.connect(DB_PATH) as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS sales (
                id INTEGER PRIMARY KEY,
                date TEXT,
                sku TEXT,
                qty INTEGER,
                revenue REAL,
                UNIQUE(date, sku)
            )
        """)

def load_csv():
    inserted = 0
    with sqlite3.connect(DB_PATH) as con, open("/tmp/sales_latest.csv") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                con.execute(
                    "INSERT OR IGNORE INTO sales (date, sku, qty, revenue) VALUES (?,?,?,?)",
                    (row["date"], row["sku"], int(row["qty"]), float(row["revenue"]))
                )
                inserted += con.total_changes
            except Exception as e:
                print(f"skip row {row}: {e}", file=sys.stderr)
    return inserted

def push_to_sheet(new_rows):
    scope = ["https://spreadsheets.google.com/feeds",
             "https://www.googleapis.com/auth/drive"]
    creds = ServiceAccountCredentials.from_json_keyfile_name(CREDS_FILE, scope)
    client = gspread.authorize(creds)
    sheet = client.open_by_key(SHEET_KEY).sheet1
    sheet.append_rows(new_rows, value_input_option="USER_ENTERED")

if __name__ == "__main__":
    init_db()
    added = load_csv()
    if added:
        # pull only the rows we just inserted
        with sqlite3.connect(DB_PATH) as con:
            rows = con.execute(
                "SELECT date, sku, qty, revenue FROM sales WHERE rowid > (SELECT MAX(rowid) FROM sales) - ?",
                (added,)
            ).fetchall()
        push_to_sheet(rows)
    print(f"Inserted {added} new rows")
```

*Only two external libs (`gspread`, `oauth2client`) – both installable via `pip install --user` and cached globally.*

### 3. Schedule with a systemd timer (zero‑cost, reliable)

**/etc/systemd/system/fetch-sales.service**

```ini
[Unit]
Description=Fetch & transform sales export
After=network-online.target

[Service]
Type=oneshot
EnvironmentFile=/etc/automation/sales.env
ExecStart=/usr
