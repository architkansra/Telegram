# Zero-cost automation

# Zero-Cost Automation: A Hands-On Guide

## Choosing the Trigger

I start every automation by picking an event that already exists in my workflow.  
A new file appears in a specific folder on my cloud storage.  
A new row is added to a Google Sheet.  
An email with a particular subject lands in my inbox.  

These events are free to monitor because the platforms provide webhook or API endpoints at no charge.

## Setting Up the Action

When the trigger fires, I run a lightweight script that performs the desired task.  
I use Python 3 with the `requests` library to call a public API.  
The script is stored in a GitHub repository and is invoked by a GitHub Action.  

The GitHub Action is configured to run whenever a new commit is pushed to the `main` branch.  
No paid runner is required; the free tier of GitHub Actions supplies up to 2,000 minutes of execution time per month, which is ample for simple tasks.

## Concrete Details

- **Trigger**: New CSV file placed in the `incoming` folder of a free Dropbox account.  
- **Action**: A Python script reads the CSV, extracts the first column, and posts each value to a Discord webhook.  
- **Tools**:  
  - Python 3.11 (downloaded from python.org)  
  - `requests` library (installed via `pip install requests`)  
  - GitHub repository (free tier)  
  - GitHub Action workflow file (`.github/workflows/auto.yml`)  
  - Discord webhook URL (generated in the Discord server settings)  

**Workflow steps**  
1. Drop the CSV into the `incoming` folder.  
2. GitHub detects the new commit (the file upload creates a commit).  
3. The workflow runs the script.  
4. The script iterates over the rows, sending a Discord message for each entry.  

The script runs in under 30 seconds per file, well within the free minute quota.

## Numbers and Limits

- Free Dropbox storage: 2 GB (more than enough for occasional CSVs).  
- Free GitHub Actions minutes: 2,000 per month; a typical run consumes 10–15 minutes, allowing dozens of executions.  
- Free Discord webhook: unlimited messages, no rate limits for low‑volume usage.  

## One Honest Limitation

The free GitHub Actions quota can be exhausted if many files are processed in a short period, forcing the automation to pause until the next month’s allotment resets. This trade‑off means I must batch files or throttle the upload rate to stay within the free limits.

## Maintaining the System

I monitor the repository’s “Actions” tab for any failure notifications.  
If a run fails, I inspect the logs, fix the script, and push an updated commit, which automatically triggers a new attempt.  

Because the components are all free and widely documented, the setup can be replicated by anyone without incurring cost.

---  

This guide provides a repeatable, zero‑cost automation pattern that relies on event‑driven triggers and free cloud services. The only constraint is the modest execution quota of the free CI runner, which can be managed by careful workload planning.
