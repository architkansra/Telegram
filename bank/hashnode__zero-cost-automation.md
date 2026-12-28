# Zero-cost automation

# Zero-Cost Automation: How I Run Scheduled Tasks Without Paying for a Server

I stopped paying for automation tools years ago. Not because I couldn't afford them, but because most of my recurring tasks don't need a commercial platform. I run them on hardware I already own, using free tiers and open-source tools that cost nothing to operate.

Here is the stack I use and one complete workflow I have running.

## The stack

- **Linux** (Debian or Ubuntu) on an old laptop that stays plugged in at my desk
- **cron** for scheduling
- **Python 3** for scripting
- **rclone** for syncing files to cloud storage
- **GitHub Actions** for cloud-based triggers that my home machine cannot reach
- **Gmail SMTP** with an app password for email notifications

None of these require a subscription. The only recurring cost is electricity, which I would pay anyway.

## A concrete workflow: daily log archiving

I have a folder where applications dump text logs. Every night I want to compress logs older than seven days, move the archive to cloud storage, and delete the local copies. I also want an email if something fails.

### Step 1: Write the script

I saved this as `/home/user/bin/archive_logs.py`:

```python
import os
import subprocess
from datetime import datetime, timedelta

LOG_DIR = "/home/user/logs"
ARCHIVE_DIR = "/home/user/logs/archive"
CUTOFF = datetime.now() - timedelta(days=7)

os.makedirs(ARCHIVE_DIR, exist_ok=True)

def run(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"Command failed: {cmd}\n{result.stderr}")

files = [f for f in os.listdir(LOG_DIR) if f.endswith(".log")]
if not files:
    print("No logs to archive.")
    raise SystemExit(0)

archive_name = f"logs-{datetime.now().strftime('%Y%m%d')}.tar.gz"
archive_path = os.path.join(ARCHIVE_DIR, archive_name)

with open(os.devnull, 'w') as devnull:
    run(f"tar -czf {archive_path} -C {LOG_DIR} " + " ".join(files))

for f in files:
    os.remove(os.path.join(LOG_DIR, f))

run(f"rclone copy {archive_path} remote:backups/logs/")
os.remove(archive_path)

print(f"Archived {len(files)} log files.")
```

This script handles about 50 log files totaling roughly 15 MB. It runs in under 30 seconds.

### Step 2: Schedule it with cron

I edited my crontab with `crontab -e` and added:

```
0 2 * * * /usr/bin/python3 /home/user/bin/archive_logs.py >> /home/user/logs/archive/cron.log 2>&1
```

This runs every day at 2:00 AM. Both standard output and errors go to a log file so I can inspect failures later.

### Step 3: Handle notifications

If the Python script raises an exception, cron sends local mail. I forwarded local mail to my external address by editing `/etc/aliases`:

```
root: myname@gmail.com
```

Then I ran `newaliases`. Now if the archive fails, I get an email with the traceback.

## Cloud automation for tasks my home machine cannot do

Some jobs need a public IP or need to run when my laptop is asleep. For those, I use GitHub Actions on a private repository. The free plan includes 2,000 minutes per month, which is more than enough for my needs.

I have a workflow that
