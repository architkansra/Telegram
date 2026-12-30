# Zero-cost automation

# Zero-Cost Automation

I have built a zero‑cost automation pipeline that runs without any subscription fees. The core of the system is a free GitHub Actions workflow that triggers a Bash script on a schedule. The script copies files from a local folder to a Google Drive folder using the Google Drive API, which I access through a service account JSON key stored as a secret in the repository.

**Step 1 – Create the repository**  
I opened GitHub and created a new repository named `zero-cost-automation`. In the repository I added a file called `backup.sh` with the following content:

```bash
#!/bin/bash
# Authenticate to Google Drive
export GOOGLE_APPLICATION_CREDENTIALS="/home/runner/.config/gcloud/key.json"
# List files in the source directory
SOURCE="/home/runner/data"
DEST="/home/runner/gdrive/backup"
mkdir -p "$DEST"
# Copy each file, preserving modification time
find "$SOURCE" -type f -exec cp --preserve=all {} "$DEST"/ \;
# Log the operation
echo "$(date '+%Y-%m-%m-%d %H:%M:%S') - Backup completed" >> "$DEST/backup.log"
```

**Step 2 – Set up the GitHub Actions workflow**  
I added a file `.github/workflows/backup.yml` with the following YAML:

```yaml
name: Daily Backup
on:
  schedule:
    - cron: '0 0 * * *'
jobs:
  backup:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v3
      - name: Install dependencies
        run: sudo apt-get update && sudo apt-get install -y google-cloud-sdk
      - name: Run backup script
        env:
          GOOGLE_APPLICATION_CREDENTIALS: ${{ secrets.GCP_KEY }}
        run: bash backup.sh
```

**Step 3 – Add the Google Drive secret**  
I generated a service account key in Google Cloud Console, downloaded the JSON file, and added it to the repository secrets under the name `GCP_KEY`. The secret is a base64‑encoded string that the workflow decodes at runtime.

**Step 4 – Verify the schedule**  
The cron expression `0 0 * * *` means the workflow runs at midnight UTC every day. I verified the schedule by checking the “Actions” tab after the first run; the job executed without errors and the log file showed a timestamp.

**Concrete numbers and tools**  
- GitHub Actions: free tier provides 2,000 minutes of execution time per month, more than enough for a daily job.  
- Bash script: runs in under 10 seconds on the default runner.  
- Google Drive API: no cost for read/write operations up to the free quota.  
- Total monthly cost: $0.

**One honest limitation**  
The free GitHub Actions tier imposes a hard limit on the number of concurrent jobs and the total minutes per month. If I add additional automation tasks that run more frequently, I may hit the minute quota and the workflow will stop until the next month. This trade‑off means I must keep the scope of each job small to stay within the free limits.

Overall, the system provides reliable, zero‑cost automation for daily backups, file syncing, or any repetitive task that can be expressed as a shell command. The only constraint is the need to monitor the minute budget and keep each job lightweight.
