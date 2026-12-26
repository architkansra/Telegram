# Zero-cost automation

## Zero‑Cost Automation: A Practical Guide

I have built a reliable workflow that runs without spending a dime, using only free tools and a modest amount of setup time.

### Choose a trigger
I use a GitHub webhook that fires whenever a new commit is pushed to a repository. The webhook is free and requires only a few clicks in the repository settings.

### Run the automation
I deploy a tiny Python script on GitHub Actions. The workflow is defined in a YAML file that runs the script on a cron schedule (every 5 minutes). The free tier grants 2,000 minutes per month, which is more than enough for light‑weight tasks.

### Process the data
The script reads a JSON payload from the webhook, extracts the relevant fields, and appends a new row to a Google Sheet using the free API. I authenticate with an API key stored as a secret in the repository, so no credentials appear in the code.

### Notify the team
After writing to the sheet, the script sends a short message to a Discord channel via a webhook. The Discord webhook is also free and requires only the URL that I copied from the channel settings.

### Monitor and adjust
I add a simple log entry to a local file on my laptop. The file is rotated daily using a shell script that runs via a daily cron job on my home server. The script checks the file size and deletes entries older than 30 days to keep storage minimal.

### One honest limitation
The free GitHub Actions minutes are shared across all repositories in my account. If I add a heavy‑weight job, the quota can be exhausted, forcing me to pause other automations until the next month. This trade‑off means I must keep the script lightweight and avoid unnecessary loops.
