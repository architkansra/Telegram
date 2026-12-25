# Zero-cost automation

# Zero-Cost Automation: My Setup for Hands-Off Repetitive Work

I used to pay for a monthly subscription to move files between folders and send myself reminders. The bill was small, but the principle annoyed me. I was paying for logic I could write myself. So I stripped my workflow down to tools that cost nothing and run on hardware I already own. This is how I automate repetitive tasks without spending money, and where I draw the line.

## The rule I follow before automating anything

I only automate tasks that meet three conditions:

1. The task repeats on a predictable schedule or trigger.
2. The input and output are structured enough that a script can handle them without guessing.
3. The time saved per week is at least ten times the time I spend writing and maintaining the script.

If a task fails any of those, I do it manually. I have a weekly spreadsheet reconciliation that takes twenty minutes. Automating it would require parsing inconsistent bank CSV exports, handling missing columns, and resolving duplicates. The maintenance would eat more time than the task itself, so I leave it alone.

## The zero-cost stack I actually use

I do not rely on SaaS platforms with free tiers that can disappear or change pricing. My stack runs locally or on free CI minutes I already have access to.

- **Python 3** for the heavy logic: file manipulation, text parsing, API calls, and spreadsheet generation.
- **Bash** (on Linux and macOS) or **PowerShell** (on Windows) for gluing commands together and moving files.
- **cron** on Linux/macOS or **Task Scheduler** on Windows for local scheduling.
- **GitHub Actions** for scripts that need to run in the cloud without a dedicated server. I use the free public-repository minutes.
- **sqlite3** for lightweight local storage when I need to remember state between runs.

That is the entire stack. No monthly fees, no API keys with usage caps that worry me, and no vendor lock-in.

## A concrete example: sorting my Downloads folder

My Downloads folder used to accumulate installers, PDFs, images, and zip files until I spent an hour every few weeks cleaning it manually. I replaced that with a 120-line Python script that runs every fifteen minutes through cron.

The script does the following:

1. Scans a target directory for files modified in the last hour.
2. Checks the file extension against a mapping I maintain in a JSON config file.
3. Moves each file into a matching subfolder (`Documents`, `Installers`, `Images`, `Archives`, `Other`).
4. Appends a line to a local log file so I can verify what moved and when.

Here is a simplified version of the core loop:

```python
import os
import shutil
from pathlib import Path

DOWNLOADS = Path.home() / "Downloads"
RULES = {
    ".pdf": "Documents",
    ".docx": "Documents",
    ".exe": "Installers",
    ".msi": "Installers",
    ".jpg": "Images",
    ".png": "Images",
    ".zip": "Archives",
    ".tar.gz": "Archives",
}

def sort_files():
    for path in DOWNLOADS.iterdir():
        if path.is_file():
            suffix = path.suffix.lower()
            folder = RULES.get(suffix, "Other")
            destination = DOWNLOADS / folder
            destination.mkdir(exist_ok=True)
            shutil.move(str(path), str(destination / path.name))
```

I run this with a cron entry:

```
*/15 * * * * /usr/bin/python3 /home/user/scripts/sort_downloads.py >> /home/user/logs/sort.log 2>&1
```

The result is that my Downloads folder stays near-empty without
