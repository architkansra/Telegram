# Automation side hustles

# Building a Resilient Automation Side Hustle: Architecture, Code, and the Maintenance Tax

Most advice around "passive income" for developers focuses on building massive SaaS platforms or selling digital templates. Both paths require substantial marketing overhead and customer support queues that feel like a second full-time job.

A cleaner path exists in headless automation services: small, purpose-built background pipelines that solve a single operational headache for non-technical clients, running on cheap compute with minimal intervention.

I run a handful of these background workers. One of the most reliable monitors local municipal planning boards for commercial zoning updates, formats the raw filings into structured summaries, and dispatches them to commercial contractors who bid on local renovations. It generates roughly $600 each month from twelve local clients on a $5 VPS.

Here is the exact architecture, the implementation details, and the operational catch most people ignore.

---

## The Architecture: Event-Driven Plumbing

An automated side hustle should never require complex frontend dashboards. If you build a dashboard, you have to support UI bugs, responsive layouts, and browser compatibility.

Instead, rely on an ingress-process-egress pattern:

1. **Ingress:** A scheduled cron job or an incoming webhook grabs unstructured data (public records, client-submitted CSVs, or API endpoints).
2. **Transform:** A containerized script parses, cleans, normalizes, and filters the data against client preferences.
3. **Egress:** The output is delivered via the client's existing workflow—typically email, Slack webhook, or an automated Google Sheet update.
4. **Billing:** A bare-bones Stripe Billing link handles monthly credit card recurring charges with an automated cancellation portal.

Clients do not care if you have a polished React UI. They care that high-value information lands where they already work.

---

## Minimal Implementation Example

Below is a stripped-down version of a scraping and notification worker written in Python. It tracks changes on a target table, updates a local SQLite database to prevent duplicate notifications, and alerts subscribers through Resend.

```python
import sqlite3
import hashlib
import requests
from bs4 import BeautifulSoup

DATABASE = "tracker.db"
RESEND_API_KEY = "re_your_api_key_here"

def init_db():
    with sqlite3.connect(DATABASE) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS seen_records (
                hash TEXT PRIMARY KEY,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

def get_record_hash(content: str) -> str:
    return hashlib.sha256(content.encode("utf-8")).hexdigest()

def check_source():
    # Example target: a public notice list
    url = "https://example-city-gov.local/planning/notices"
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    rows = soup.select(".notice-row")
    
    new_items = []
    
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        for row in rows:
            text = row.get_text(strip=True)
            row_hash = get_record_hash(text)
            
            cursor.execute("SELECT 1 FROM seen_records WHERE hash = ?", (row_hash
