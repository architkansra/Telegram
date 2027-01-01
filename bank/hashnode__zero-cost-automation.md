# Zero-cost automation

# Zero-Cost Automation: Scripts That Run While You Sleep

I stopped paying for automation services after I realized my laptop already had everything I needed. The first script I wrote moved 342 files from my Downloads folder into labeled subfolders by file type. It took twenty lines of Bash and ran every night at 2:00 AM. I have not opened that folder manually in years.

## The stack costs nothing

You do not need a subscription to automate repetitive work. These tools are already on most computers or are free to use without entering a credit card.

- **Bash or Zsh** — built into macOS and Linux. Windows users can run the same scripts through WSL or Git Bash.
- **cron** — the time-based job scheduler on Unix-like systems. Windows has Task Scheduler.
- **Python 3** — preinstalled on most systems. The standard library handles file movement, HTTP requests, and email without extra packages.
- **Git and GitHub** — free public repositories for version control and remote storage.
- **GitHub Actions** — free compute minutes for public repositories, useful when you need automation that runs in the cloud instead of on your machine.

## A real example: organizing Downloads

This is the script I still use. It watches my Downloads folder and sorts files into `Documents`, `Images`, `Archives`, and `Other`.

```bash
#!/bin/bash

DOWNLOADS="$HOME/Downloads"
LOG="$HOME/Library/Logs/downloads-sort.log"

mkdir -p "$DOWNLOADS/Documents" "$DOWNLOADS/Images" "$DOWNLOADS/Archives" "$DOWNLOADS/Other"

find "$DOWNLOADS" -maxdepth 1 -type f | while read -r file; do
    ext="${file##*.}"
    case "$ext" in
        pdf|doc|docx|txt|rtf) mv "$file" "$DOWNLOADS/Documents/" ;;
        jpg|jpeg|png|gif|webp) mv "$file" "$DOWNLOADS/Images/" ;;
        zip|tar|gz|dmg|pkg) mv "$file" "$DOWNLOADS/Archives/" ;;
        *) mv "$file" "$DOWNLOADS/Other/" ;;
    esac
    echo "$(date) - Moved $file" >> "$LOG"
done
```

To make it run automatically, I saved it as `sort-downloads.sh`, made it executable with `chmod +x`, and added this line to my crontab:

```
0 2 * * * /Users/yourname/scripts/sort-downloads.sh
```

That entry means the script runs at 2:00 AM every day. My computer must be awake for it to trigger, which is the only real requirement.

## Scaling to the cloud without paying

When I needed a check to run even when my laptop was closed, I moved the logic to GitHub Actions. I wrote a Python script that pings a list of URLs and writes the results to a file. The workflow file looks like this:

```yaml
name: Uptime Check
on:
  schedule:
    - cron: '*/15 * * * *'
  workflow_dispatch:

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run uptime check
        run: python scripts/uptime.py
```

This runs every fifteen minutes on GitHub’s servers. Public repositories get a generous monthly allotment of free minutes, which is more than enough for a lightweight script that finishes in seconds. If the repository is private, the free minutes are smaller but still usable for low-frequency tasks.

## One honest limitation

Free automation runs on hardware you do not fully control. If you
