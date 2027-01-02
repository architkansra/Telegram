# Zero-cost automation

# Zero-Cost Automation

I have built a zero‑cost automation pipeline that handles repetitive tasks without any paid services. Below is the step‑by‑step setup I use, along with the concrete tools and numbers that make it work.

## Identify the repetitive task  
I look for actions that occur on a regular pattern, such as:
- Adding a new row to a Google Sheet whenever a form is submitted.
- Sending a notification when a file is uploaded to a cloud folder.
- Updating a project board when a GitHub issue changes status.

## Choose a free trigger service  
I use **IFTTT** (free tier) to watch for events like “new file in Dropbox” or “new row in Google Sheets”. The free tier allows up to 100 active applets, which is sufficient for my needs.

## Write a lightweight script  
I write a short Python script that:
1. Reads the incoming data (for example, the contents of a newly added row).
2. Performs the required transformation or calculation.
3. Writes the result back to the destination (e.g., updates a CSV file, posts to a Slack channel, or creates a new issue on GitHub).

The script runs on a **GitHub Actions** workflow that triggers on the same event that IFTTT detects. The workflow is defined in a single YAML file and costs nothing because GitHub Actions provides a generous amount of free compute minutes each month.

## Connect the pieces  
In IFTTT, I create an applet:
- **If** “new file added to Dropbox folder / automation”  
- **Then** “webhook POST to https://github.com/username/repo/dispatches/<branch>”

The webhook payload contains a minimal JSON payload that my GitHub Action reads. The Action checks the branch name, pulls the latest script from the repository, and executes it.

## Concrete numbers and tools  
- **IFTTT**: free, 100 active applets, no cost.  
- **GitHub Actions**: free tier includes 2,000 minutes of runner time per month; my workflow uses less than 5 minutes per execution.  
- **Python**: version 3.11, standard library only, no external packages, keeping the script lightweight.  
- **Google Sheets**: free with a personal account, used as a data store for simple lookups.  
- **CSV file**: stored in the repository, size under 1 KB, updated by the script.

## One honest limitation  
The free tier of GitHub Actions caps the total compute minutes, so I must keep each run short. If a task requires longer processing, I split it into multiple smaller steps, which adds a slight overhead but stays within the free limits.

## How it feels in practice  
I run this setup for several months now, and the automation reliably handles the tasks without any manual intervention. The only trade‑off is the need to keep each execution concise to stay within the free compute allowance, which means I occasionally batch several related actions into a single run. This approach gives me true zero‑cost automation while maintaining full control over the workflow.
