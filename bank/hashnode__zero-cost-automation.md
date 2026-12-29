# Zero-cost automation

# Zero-Cost Automation: My Self-Hosted Setup

I stopped paying for automation tools after I realized my monthly bill was $47 for tasks that took less than five minutes of compute time. The workflows were simple: watch a folder, rename files, send a notification, and log the result. I rebuilt the same system for zero cost using software I already owned and hardware I already had running.

Here is exactly how I did it, what I use, and where it breaks.

## The stack

I run everything on a single machine that never turns off: an old laptop with a broken screen, running Linux. It cost me nothing extra because it was already sitting in a drawer.

The software stack is:
- **Cron** for scheduling
- **Python 3** for the logic
- **Bash** for file handling
- **SMTP** through a free email account for alerts
- **Git** for version control and script backups

No cloud functions, no paid SaaS tiers, no credit card required.

## One concrete automation: the daily digest

My most-used automation scans a specific download folder every morning at 6:00. If it finds PDFs larger than 5 MB, it compresses them, moves them to an archive folder, and sends me a summary email with the original filename, compressed size, and timestamp.

The Python script is under 80 lines. It uses `os`, `shutil`, `datetime`, and `smtplib`. I store my email credentials in environment variables, never in the script itself.

The cron entry looks like this:

```
0 6 * * * /usr/bin/python3 /home/user/scripts/digest.py >> /home/user/logs/digest.log 2>&1
```

That line tells the machine: run the script at the zero minute of the sixth hour, every day of every month. The output appends to a log file so I can check what happened if an email never arrives.

## Handling errors without a monitoring service

I do not have a paid uptime monitor. Instead, the script writes an exit code to the log. Every Sunday, a second cron job scans the last seven days of logs and counts how many times the exit code was not zero. If the count is above zero, it prints a warning to my terminal the next time I log in.

It is primitive, but it works. I check the terminal when I open the laptop. If the warning appears, I know something failed during the week.

## The honest limitation

Because this runs on a single piece of hardware in my home, a power outage kills the automation. If the internet goes down, the script still runs, but the email cannot send. There is no redundancy, no service-level agreement, and no customer support. If the laptop's hard drive fails, I lose the logs and have to restore the scripts from my Git repository.

For personal workflows, that trade-off is acceptable. For anything where a missed run means lost revenue, I would not rely on this setup alone.

## Getting started

If you want to replicate this, start with one task that takes you under ten minutes and repeats on a schedule. Write the script first and run it manually until it works. Add it to cron second. Set up logging third. Only then worry about notifications.

Zero-cost automation is not about finding a magical free tool. It is about using what already runs in your house and accepting that you are the operations team.
