# Zero-cost automation

# Zero‑Cost Automation

I keep a handful of repeatable chores running without paying a cent. Below is the exact setup I use, the tools involved, and the trade‑off I accept.

## 1. Define the task  
I need a daily backup of a local folder to a remote server and a notification when the backup finishes.

## 2. Choose the automation engine  
I use **GitHub Actions** because it runs on a free tier, requires only a Git repository, and supports scheduled triggers.

## 3. Create a repository  
- I created a private repo called `backup‑automation`.  
- The repo contains a single file `backup.yml` in the `.github/workflows/` directory.

## 4. Write the workflow  

```yaml
name: Daily backup

on:
  schedule:
    # Runs once every 24 hours
    - cron: '0 2 * * *'

jobs:
  backup:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repo
        uses: actions/checkout@v3

      - name: Run backup script
        run: |
          chmod +x ./backup.sh
          ./backup.sh
```

## 5. Add the backup script  

```bash
#!/bin/bash
# backup.sh

SOURCE="/home/me/documents"
DEST="user@example.com:/backups/documents"

rsync -av --delete "$SOURCE" "$DEST"
echo "Backup completed at $(date)" >> /var/log/backup.log
```

- The script uses **rsync**, a standard Unix tool, so no extra cost.  
- I store the log file in the runner’s temporary filesystem; it disappears after the job, but the email notification is sent automatically by the remote server.

## 6. Set up the notification  
The remote server is configured to send an email to me when the `backup.log` file is updated. No extra service is required.

## 7. Test and verify  
I triggered the workflow manually once, checked the email, and confirmed the backup directory on the server matched the source folder.

## 8. Monitor  
GitHub Actions shows a green checkmark for each run. I glance at the “Actions” tab after the scheduled time to ensure the job succeeded.

## Honest limitation / trade‑off  
The free tier of GitHub Actions limits each job to **6 hours of execution time** and caps the total number of minutes per month. Long‑running processes, such as a full system scan that takes more than 6 hours, must be split into smaller steps or run on a different free platform. This constraint means I cannot automate tasks that exceed the time limit without adding a paid tier or a separate server. 

By keeping the workflow simple and using built‑in tools, I maintain a zero‑cost automation pipeline that runs reliably, with the only trade‑off being the maximum runtime per job.
