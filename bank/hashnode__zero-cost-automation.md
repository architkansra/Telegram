# Zero-cost automation

# Zero-Cost Automation: How I Run Scheduled Tasks Without Paying for Software

Last month, my Downloads folder held 847 files. I stopped sorting them by hand after I wrote a 52-line Python script that now renames and files everything while I sleep. It has not cost me a cent, and it runs on a machine I already own.

Here is exactly how I built it, what I use, and where it falls short.

## The zero-cost rule

I only automate with tools that are already on my computer or freely available with no account required. That means no monthly SaaS subscriptions, no "free trial" that converts to paid, and no credit card on file.

My stack looks like this:

- **Python 3** (pre-installed on macOS and most Linux distributions; a free download on Windows)
- **cron** on macOS/Linux or **Task Scheduler** on Windows (built into the operating system)
- **curl** and **jq** (pre-installed on most Unix-like systems; portable binaries exist for Windows)
- **Git** (for version control; free and open source)

If a tool asks me to upgrade to unlock scheduling, I do not use it.

## A concrete example: the Downloads janitor

I wanted files in `~/Downloads` to stop piling up. The script checks for files older than seven days and moves them into subfolders by type: `Images`, `Documents`, `Installers`, and `Archives`.

Here is the core logic:

```python
import os
import shutil
from datetime import datetime, timedelta

DOWNLOADS = os.path.expanduser("~/Downloads")
CUTOFF = datetime.now() - timedelta(days=7)

FOLDERS = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".md"],
    "Installers": [".dmg", ".pkg", ".exe", ".msi"],
    "Archives": [".zip", ".tar", ".gz", ".rar"],
}

def organize():
    moved = 0
    for name in os.listdir(DOWNLOADS):
        path = os.path.join(DOWNLOADS, name)
        if not os.path.isfile(path):
            continue
        if datetime.fromtimestamp(os.path.getmtime(path)) > CUTOFF:
            continue
        ext = os.path.splitext(name)[1].lower()
        for folder, extensions in FOLDERS.items():
            if ext in extensions:
                target = os.path.join(DOWNLOADS, folder, name)
                os.makedirs(os.path.join(DOWNLOADS, folder), exist_ok=True)
                shutil.move(path, target)
                moved += 1
                break
    print(f"Moved {moved} files")

if __name__ == "__main__":
    organize()
```

I saved this as `janitor.py` in `~/scripts/`.

## Scheduling it for free

On macOS or Linux, I edit my crontab with `crontab -e` and add:

```
0 2 * * * /usr/bin/python3 /Users/yourname/scripts/janitor.py >> /Users/yourname/scripts/janitor.log 2>&1
```

This runs the script every night at 2:00 AM and appends output to a log file so I can verify it worked.

On Windows, I open Task Scheduler, create a basic task, set it to run daily at 2:00 AM, and point the action to `python.exe` with the argument `C:\Users\yourname\scripts\janitor.py`.

After one month of running, the script had moved
