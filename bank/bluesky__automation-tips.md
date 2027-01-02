# Automation tips

# Three automation habits that saved me hours every week

I spent years doing repetitive computer work before I realized most of it could run itself. Not with fancy AI agents — with boring, reliable scripts. Here are the three habits that stuck.

**1. Automate the second occurrence, not the first.** The first time I do something manually, I don't know if I'll ever do it again. The second time, I've proven it's recurring. That's when I stop and build. I keep a single text file called `tasks.txt` where I log every manual process over two minutes. Once an item appears twice, it moves to my "build" list. This rule alone cut my mental overhead because I stopped building automations for one-off jobs I'd never repeat.

**2. Use shell aliases for everything under 30 seconds.** I have 40+ aliases in `~/.zshrc`. `gs` for `git status`, `ll` for `ls -la`, `mkcd` that creates and enters a directory in one move. Each saves maybe 10 seconds. But across 80 commands a day, that's 13 minutes daily — over an hour a week. The compound effect surprised me. I add a new alias every time I type the same long command three times in a week.

**3. Cron for the boring-but-critical.** Backups, log rotation, clearing temp folders. I run `crontab -e` and schedule a daily 2 AM job that tars my project directories and uploads to object storage. The script is 14 lines. It has run every night for two years without me touching it. The key detail: I pipe output to a log file and have a separate cron job that emails me if the log hasn't been updated in 25 hours. That's the watchdog. Without it, a silent failure means no backup for weeks.

**The trade-off:** Automation creates a dependency on your own system. When I switched machines last year, I spent half a day recreating my alias file and cron jobs from memory because I'd never documented them. Now I keep `dotfiles/` in a git repo. The automation saves time only if you can rebuild it.

Start small. One alias today. One cron job this month. The hours come back.
