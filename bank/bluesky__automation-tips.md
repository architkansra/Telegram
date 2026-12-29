# Automation tips

# Automation Tips That Actually Stuck

I've run the same small set of automations for years, and most of them started as one annoying task I got tired of doing by hand. Here's what survived.

**1. Automate the boring, repeatable stuff first.** Not the fancy stuff. My oldest script still running just renames downloaded files into a consistent format and moves them into folders. It saves maybe four minutes a day. But it's four minutes *every* day, and it's never broken.

**2. Make failures loud.** Silent automations are liabilities. Every script I keep writes a line to a log file and exits with a non-zero status on error. A nightly cron job emails me the tail of that log only if the exit code wasn't zero. I'd rather get 30 false alarms a year than miss one silent failure.

**3. Make them idempotent.** Running the same job twice should produce the same result, not a duplicate or a crash. I learned this the hard way after a backup script ran twice and appended the same archive to itself until the disk filled. Now every script checks "did I already do this today?" before doing anything.

**4. Keep the stack boring.** My automations run on cron, bash, and Python. Nothing else. No orchestrator, no message queue. When something breaks at 2am, I want to read one file, not trace a flow through six services.

**5. One script, one job.** The script that backs up the database does not also rotate logs and send a notification. Those are three scripts. Composed via cron, not crammed together. When one fails, I know exactly where.

**6. Review quarterly and kill the dead ones.** I keep a list of every automation with its last run date. If something hasn't fired in 90 days, I delete it. Half the time I've forgotten what it even did.

The honest trade-off: automation is maintenance, not magic. I spend a few hours every quarter fixing scripts that broke because a tool changed an output format or a path moved. For rare tasks, doing it by hand is genuinely cheaper. If you'd run something less than monthly, don't automate it — just keep a checklist.

Tools I actually use: cron, bash, Python, `rsync` for file sync, `rclone` for cloud uploads, a single log file per script rotated with `logrotate`. Nothing fancy. That's the point.
