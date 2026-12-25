# Zero-cost automation

# Building Zero-Cost Automation Pipelines

I automate repetitive work because I hate copying data between two browser tabs late at night. The constraint was simple: I would not pay a monthly subscription for a workflow that runs while I sleep. After two years of running these pipelines on personal projects, I have settled on a stack that costs nothing and requires only a laptop or a cheap always-on device.

## The tools I actually use

- **Google Apps Script**: Free with any Google account. Runs JavaScript in Google’s cloud and can read/write Sheets, send Gmail, and trigger on form submissions.
- **Python 3**: Pre-installed on macOS and most Linux distributions. I use it for local file manipulation and API gluing.
- **cron**: Built into Unix-like systems. Schedules scripts without installing anything.
- **GitHub Actions**: Free minutes are included with accounts. I use it for cloud-scheduled jobs that should not run on my home hardware.
- **n8n (self-hosted)**: Free when you run it yourself via Docker. Gives a visual workflow builder without the platform fee.

None of these require a credit card to start.

## Example 1: Form responses to processed email

A Google Form feeds a Google Sheet. I attach an Apps Script project to the sheet that triggers on every form submission. The script does three things:

1. Reads the new row.
2. Sends a confirmation email through `GmailApp.sendEmail`.
3. Moves the row to a "Processed" sheet and clears the source row so the sheet does not grow forever.

The code is under forty lines. I have run this for months at a volume of roughly one hundred submissions per month with zero cost. The only setup is enabling the Gmail service in the Apps Script editor and authorizing the script once.

## Example 2: Sorting a downloads folder

On my laptop, a Python script runs every fifteen minutes through cron. It watches the Downloads folder, checks file extensions, and moves items into year-agnostic folders such as `Documents/PDFs`, `Documents/Installers`, and `Media/Images`.

Key parts of the script:

```python
from pathlib import Path
import shutil

downloads = Path.home() / "Downloads"
rules = {
    ".pdf": "Documents/PDFs",
    ".dmg": "Documents/Installers",
    ".exe": "Documents/Installers",
    ".jpg": "Media/Images",
    ".png": "Media/Images",
}

for file in downloads.iterdir():
    if file.is_file() and file.suffix.lower() in rules:
        destination = Path.home() / rules[file.suffix.lower()]
        destination.mkdir(parents=True, exist_ok=True)
        shutil.move(str(file), str(destination / file.name))
```

The cron entry looks like this:

```
*/15 * * * * /usr/bin/python3 /Users/you/scripts/sort_downloads.py >> /Users/you/logs/sort.log 2>&1
```

It costs nothing and has saved me from manually dragging files for years.

## Example 3: Scheduled cloud backup

I use GitHub Actions to run a nightly database dump and upload it to an S3-compatible bucket. The workflow file lives in a private repository. It checks out the repo, runs `pg_dump`, compresses the output, and uses `aws s3 cp` to push it to storage.

Because I self-host the runner on an old Intel NUC, the job does not consume GitHub’s free minutes at all. If you do not have spare hardware, the free tier of GitHub Actions still covers small backup jobs for most individual users.

## How to start without spending money

Pick one task you do manually at least once a week. Map the inputs and outputs. If the task
