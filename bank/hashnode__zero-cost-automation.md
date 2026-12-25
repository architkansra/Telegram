# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I begin by listing every repetitive task that eats up my time: backing up a project folder, pulling a daily report from a web service, and sending a summary email to my inbox. Each of these actions follows the same pattern, so they are perfect candidates for automation.

The first concrete step is to write a short script that performs the core work. For the backup task I use a Bash script that runs `rsync` to copy files to an external drive. The script is 12 lines long and relies only on the standard Linux utilities `rsync` and `date`. For the report, I write a Python script (15 lines) that calls a free API, parses JSON with the built‑in `json` module, and formats a markdown file with `pandas`. Both scripts need no paid libraries; they run on any machine with Python 3 installed.

Next, I choose a scheduler that costs nothing. On my Linux workstation I add a cron entry:

```
*/5 * * * * /home/me/backup.sh >> /home/me/backup.log 2>&1
```

This runs the backup script every five minutes. On Windows I create a scheduled task with `schtasks` that triggers every five minutes as well. The scheduler is built into the operating system, so there is no subscription fee.

Testing is straightforward. I execute each script manually first, verify the output, and check the log file for errors. Once satisfied, I let the scheduler handle the timing. The logs grow slowly; a 10 MB log file lasts for months before I need to rotate it.

A concrete limitation I accept is the reliance on the host machine staying powered on. If the computer is asleep or shut down, the scheduled job will not run, and missed executions cannot be automatically recovered. This trade‑off keeps the solution free of cost but sacrifices guaranteed exact timing.
