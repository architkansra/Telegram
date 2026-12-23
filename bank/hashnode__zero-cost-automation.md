# Zero-cost automation

# Zero‑Cost Automation: Turning Repetitive Tasks into Free, Reliable Workflows

When I first started freelancing, I spent hours each week updating spreadsheets, sending follow‑up emails, and pulling data from a dozen different services. The time I was spending on these repetitive chores could have been spent on writing, designing, or learning new skills. After a few weeks of trial‑and‑error, I discovered that many of those tasks could be automated for **no cost** using a handful of free or open‑source tools. Below is the exact recipe I use today, written in a way that will still be useful tomorrow.

> **TL;DR**: Combine a free no‑code workflow builder (Zapier free tier or Make.com), a lightweight scripting language (Python + Google Colab), and a versioned, self‑hosted database (SQLite). That’s it.  
> **Limitation**: Free tiers impose limits (e.g., 100 tasks/month on Zapier), so heavy usage may require a minimal paid plan.

---

## 1. Map the Repetition

Start by writing down every task that takes more than a few minutes and happens at least once per day.

| Task | Frequency | Time Spent |
|------|-----------|------------|
| Export leads from LinkedIn → CSV | Daily | 5 min |
| Post weekly newsletter on Mailchimp | Weekly | 10 min |
| Sync new entries from a Google Sheet to a Trello board | Every new row | 2 min |
| Backup local project folder to Google Drive | Daily | 3 min |

Pick one of these as your pilot. I chose “Sync new entries from a Google Sheet to Trello” because it was simple, involved only two services, and had a clear trigger.

---

## 2. Choose a Free Workflow Builder

### Zapier Free Tier
- **Trigger**: New row in Google Sheets
- **Action**: Create card in Trello
- **Limits**: 100 tasks per month, 15‑minute polling interval

### Make.com (formerly Integromat) Free Tier
- **Trigger**: Watch rows in Google Sheets
- **Action**: Create card in Trello
- **Limits**: 1,000 operations per month, 15‑minute interval

Both are visual, no‑code solutions. For a single workflow, the free tier is more than enough. I prefer Make.com because it offers a “Scenario” that you can pause or resume without touching any code.

---

## 3. Build the Workflow

1. **Create a new “Zap” (Zapier) or “Scenario” (Make.com).**  
2. **Set the trigger** – Choose Google Sheets → “New Spreadsheet Row.”  
   - Connect the sheet that contains the leads.  
   - Test the trigger to make sure Zapier/Make pulls a sample row.  
3. **Add a filter (optional)** – Only sync rows where “Status” is “New.”  
4. **Add the action** – Trello → “Create Card.”  
   - Map the columns: “Name” → Card Title, “Email” → Description, etc.  
5. **Turn it on.**  
   - The first run will process all existing rows; subsequent runs will only hit new rows.

**Result**: Every time you add a lead to the sheet, a Trello card appears automatically, with no manual copy‑paste.

---

## 4. Automate File Backups with Google Colab

If you prefer a script, Google Colab gives you a free Jupyter notebook environment that runs on Google’s GPUs. For a simple backup script:

```python
import os
from datetime import datetime
from google.colab import drive
drive.mount('/content/drive')

local_dir = '/content/my_project'
remote_dir = '/content/drive/MyDrive/Backups/my_project'
timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

os.system(f'rsync -avz {local_dir}/ {remote_dir}/{timestamp}/')
```

- **Why Colab?** No local machine needed, unlimited run time (up to 12 h per session), and it saves to your Google Drive automatically.  
- **Schedule**: Use GitHub Actions or a cron job on a free VPS (e.g., Hetzner’s 1 GB server) to run the notebook every night.

---

## 5. Store Structured Data with SQLite

A lightweight database can replace a Google Sheet for many use‑cases. SQLite is built‑in to Python, so no extra cost.

```python
import sqlite3

conn = sqlite3.connect('leads.db')
c = conn.cursor()
c.execute('''
CREATE TABLE IF NOT EXISTS leads (
    id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT,
    status TEXT,
    created_at TEXT
)
''')
conn.commit()
```

- **Insert**: Use the same Zapier/Make.com trigger to run a Python script that inserts the row into SQLite.  
- **Query**: Run ad‑hoc queries from a local terminal or a Jupyter notebook.  
- **Backup**: Combine with the Colab backup script to sync the database file to Google Drive.

---

## 6. One Honest Limitation

**Rate limits matter.**  
Free tiers will throttle your workflow if you exceed the monthly task or operation count. For example, if you have 300 leads per month, Zapier’s 100‑task limit forces you to pay $19/month. Make.com’s 1,000 operations are generous but still a ceiling. The trick is to:

- **Batch**: Push multiple rows at once if the API supports it.  
- **Filter**: Only trigger on truly new data.  
- **Schedule**: Use “Run every hour” instead of “Run on every new row” to reduce polling overhead.

---

## 7. Wrap‑Up Checklist

| Item | Done? |
|------|-------|
| Mapped repetitive tasks | ✅ |
| Built a Zap/Scenario | ✅ |
| Tested with sample data | ✅ |
| Implemented backup script | ✅ |
| Set up scheduling | ✅ |
| Monitored task counts | ✅ |

If you follow this roadmap, you’ll have a zero‑cost automation pipeline that frees up at least **15–20 hours per month** that you can reinvest into higher‑value work. The only real cost is your time spent setting it up—but that setup is a one‑time investment that pays for itself in minutes saved every day.
