# Zero-cost automation

# Zero-Cost Automation: My Setup for Hands-Off Repetitive Tasks

I used to manually move downloaded files into folders, rename them, and log the results in a spreadsheet. It took twenty minutes each time, and I kept forgetting to do it until the pile became unmanageable. I decided to stop doing that work by hand, but I refused to pay a monthly subscription for a no-code automation platform. Instead, I built a zero-cost system using tools already on my computer and free tier accounts I already had.

Here is exactly how I set it up, what I run, and where it falls short.

## The Core Rule

Automation should cost time up front, not money forever. If a task repeats more than once a month and follows predictable rules, I script it. If it requires human judgment, I leave it alone.

## Tool 1: Python for File Handling

My most-used automation is a Python script that watches my downloads folder, identifies PDFs and CSVs by extension, and moves them into dated archive folders on my external drive. It also appends a row to a local CSV log with the filename and destination.

The script uses only the standard library: `os`, `shutil`, `pathlib`, and `csv`. No `pip install` required.

```python
import os
import shutil
from pathlib import Path
from datetime import datetime

downloads = Path.home() / "Downloads"
archive = Path("/Volumes/Backup/Downloads")
log_file = Path("/Users/me/scripts/automation_log.csv")

extensions = {".pdf", ".csv"}

for file in downloads.iterdir():
    if file.suffix.lower() in extensions:
        dest_folder = archive / datetime.now().strftime("%Y-%m")
        dest_folder.mkdir(parents=True, exist_ok=True)
        shutil.move(str(file), str(dest_folder / file.name))
        with open(log_file, "a", newline="") as log:
            writer = csv.writer(log)
            writer.writerow([file.name, str(dest_folder / file.name)])
```

I run this manually when I need it, but the real automation happens when I pair it with a scheduler.

## Tool 2: Cron and Task Scheduler

On macOS and Linux, I use `cron` to trigger the script without thinking about it. I open the crontab with `crontab -e` and add a line that runs the script on a schedule I define.

```
0 3 * * * /usr/bin/python3 /Users/me/scripts/archive_downloads.py >> /Users/me/scripts/cron.log 2>&1
```

On Windows, I use Task Scheduler. I create a basic task, set the trigger to run when I want, and point the action to `python.exe` with the full path to my script. The trade-off with local scheduling is simple: if the computer is asleep or turned off, the task does not run.

## Tool 3: GitHub Actions for Cloud Tasks

For jobs that need to run even when my laptop is closed, I use GitHub Actions. It is free for public repositories, and the free minutes are enough for light personal automation.

I created a private repository (free on GitHub) and added a workflow file at `.github/workflows/auto_label.yml`. The workflow checks for new issues in one of my projects and applies a label based on keywords in the title.

```yaml
name: Auto-label issues

on:
  issues:
    types: [opened]

jobs:
  label:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/github-script@v7
        with:
          script: |
            const issue = context.issue;
            const title = github.context.payload.issue.title.toLowerCase();
            let label = "triage";
            if (title.includes("bug")) {
              label = "bug
