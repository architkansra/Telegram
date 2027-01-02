# Zero-cost automation

# Building a Production-Grade Automation Engine for Exactly $0/Month

Paying $30 to $50 every month for low-volume automation tools like Zapier or Make never sat right with me. The convenience is real, but once a workflow steps beyond simple two-step triggers, visual automation builders hit pricing walls fast. Multi-step routing, data formatting, custom logic, and webhook handling quickly force you into paid tiers.

For workflows that do not require sub-second execution, you can build an infinitely flexible, robust automation pipeline using infrastructure that cloud platforms offer for free. 

Here is the exact architecture I use to run daily scraping, data enrichment, and publishing jobs without spending a dime.

---

## The Free Stack

The stack relies on three components that provide generous free allowances:

1. **Execution Engine:** GitHub Actions. Private repositories receive 2,000 free minutes of compute each month on Linux runners. Public repositories offer unlimited minutes (though sensitive data should never live there).
2. **State & Storage:** GitHub repository commits (for flat-file databases like JSON/SQLite) or the Supabase free tier (500 MB Postgres database, plenty for metadata).
3. **Alerting & Interface:** Telegram Bot API or Discord Webhooks for push alerts and remote command triggers.

If a task takes 30 seconds to run and runs every 4 hours, that amounts to 6 runs per day, 180 runs per month, and roughly 90 minutes of total runner time. That is less than 5% of GitHub’s monthly private allowance.

---

## Step 1: Writing the Execution Script

Python handles messy data parsing better than any visual builder. Here is a standalone script (`worker.py`) that fetches data from an endpoint, cleans it, compares it against an existing local state to prevent duplicates, and sends an alert:

```python
import os
import json
import requests

DATA_FILE = "state.json"
WEBHOOK_URL = os.environ.get("DISCORD_WEBHOOK")

def load_previous_state():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"seen_ids": []}

def save_state(state):
    with open(DATA_FILE, "w") as f:
        json.dump(state, f, indent=2)

def run():
    state = load_previous_state()
    seen = set(state.get("seen_ids", []))
    
    # Example: Querying a data source
    response = requests.get("https://api.example.com/items?limit=10", timeout=10)
    response.raise_for_status()
    items = response.json()

    new_items = []
    for item in items:
        item_id = item["id"]
        if item_id not in seen:
            new_items.append(item)
            seen.add(item_id)

    if not new_items:
        print("No new records found.")
        return

    # Process and notify
    for item in new_items:
        payload = {
            "content": f"**New Item Processed:** {item.get('title')}\nLink: {item.get('url')}"
        }
        requests.post(WEBHOOK_URL, json=payload, timeout=10)

    # Persist updated state
    save_state({"seen_ids": list(seen)[-1000:]}) # Keep latest 1000 IDs
    print(f"Processed {len(new_items)} new items.")
