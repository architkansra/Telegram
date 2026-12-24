# Zero-cost automation

# Zero-cost automation: my $0 stack for scheduled tasks

I stopped paying for automation when my monthly SaaS bill crossed $40 for tools that mostly ran in the background while I slept. I replaced every paid piece with free alternatives and haven’t looked back. Here is exactly what I run, what it costs, and where it breaks.

## The setup

I use three layers: local cron on an old laptop, GitHub Actions for cloud scheduling, and Google Apps Script for spreadsheet glue. None of these require a credit card.

### Layer 1: Local cron on old hardware

I keep a repurposed laptop running Linux in a closet. It handles anything that needs local file access or a persistent IP address. Crontab is built in, so scheduling is free.

My crontab entry looks like this:

```bash
0 6 * * * /home/user/scripts/backup_photos.sh >> /home/user/logs/backup.log 2>&1
```

This runs a Bash script every morning at 6:00 that copies new photos from an SD card to an encrypted external drive, then logs success or failure. The script uses `rsync` with `--ignore-existing` so it never duplicates files. Total runtime: about 4 minutes. Hardware cost: $0 because I already owned the laptop. Electricity is the only ongoing expense, roughly $2–$3 per month where I live.

### Layer 2: GitHub Actions for cloud jobs

For tasks that need to run from the internet rather than my laptop, I use GitHub Actions on a private repository. The free tier includes 2,000 minutes per month for private repos, which is more than enough for light automation.

A sample workflow file (`.github/workflows/digest.yml`):

```yaml
name: Daily digest
on:
  schedule:
    - cron: '0 8 * * *'
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run script
        run: python scripts/digest.py
        env:
          TELEGRAM_TOKEN: ${{ secrets.TELEGRAM_TOKEN }}
          CHAT_ID: ${{ secrets.CHAT_ID }}
```

The Python script checks an RSS feed, formats new items, and sends them to a Telegram chat using the Bot API. Telegram bots are free to create and use. I store the token and chat ID in GitHub Secrets so they never appear in the code.

### Layer 3: Google Apps Script for spreadsheet automation

When I need to move data between Google Sheets and Gmail, I use Google Apps Script. It runs on Google’s servers, requires no hosting, and includes a generous daily trigger allowance for personal accounts.

Example: I have a function that scans a sheet for rows marked “follow up,” drafts an email in Gmail, and marks the row as “sent.” It runs once per hour via a time-driven trigger. The setup takes five minutes inside the Sheets extensions menu, and the code lives entirely in the browser.

## Specific numbers I track

| Tool | Free limit | My actual usage |
|------|-----------|-----------------|
| GitHub Actions (private) | 2,000 minutes/month | ~150 minutes/month |
| Google Apps Script triggers | 100/day (consumer accounts) | ~24/day |
| Cron on local hardware | Unlimited | 3 jobs daily |
| Telegram Bot API | Unlimited for personal use | ~30 messages/month |

I do not pay for a VPS, a Zapier plan, an IFTTT subscription, or any middleware. The entire stack runs on resources I already had or services that provide a permanent free tier.

## One honest limitation

Free automation makes me the on-call engineer. When GitHub Actions
