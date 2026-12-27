# Zero-cost automation

# Zero-Cost Automation: A Practitioner's Guide

## Overview  
I have built several zero‑cost automation pipelines that handle repetitive tasks without paying for a SaaS subscription. The approach relies on free tiers of widely available platforms and simple scripts that anyone can run on a personal machine or a free cloud service.

## Choosing the Right Trigger  
First, I identify the task that repeats most often – for example, pulling new RSS feeds, syncing a Google Sheet, or sending a Slack notification when a form is submitted. The trigger can be a webhook, a scheduled job, or a file drop. I keep the trigger logic simple: a HTTP endpoint that receives a POST request, or a cron‑style schedule that fires at regular intervals.

## Setting Up a Free Script Runner  
I use a lightweight Python script (version 3.11) that performs the core work. The script reads data, processes it, and writes the result back to the target service. I store the script in a public GitHub repository so that it can be invoked by a free CI/CD service.

### Example: GitHub Actions Schedule  
1. Create a new workflow file in `.github/workflows/automation.yml`.  
2. Define a schedule trigger using a cron expression (e.g., `0 */6 * * *` for every six hours).  
3. Add a step that checks out the repository and runs `python script.py`.  
4. Optionally, add a step that sends a Slack webhook using a secret token stored in the repository settings.

This setup costs nothing beyond the free GitHub Actions minutes, which are ample for low‑to‑moderate usage.

## Alternative: Google Apps Script  
If the task involves Google Workspace data, I write a Google Apps Script that runs on a time‑driven trigger (e.g., every day at midnight). The script can read a Google Sheet, call an external API, and write results back to the same sheet or another service. No external hosting is required; the script lives entirely within the free Google environment.

## Concrete Steps I Follow  

1. **Define the repetitive action** – e.g., “post a daily summary to a Slack channel.”  
2. **Write a minimal script** – Python code that fetches the data, formats it, and posts via a webhook URL.  
3. **Choose a free runner** –  
   - *GitHub Actions* for code‑centric workflows.  
   - *Google Apps Script* for spreadsheet‑centric tasks.  
   - *IFTTT* for simple webhook‑to‑app connections (free tier allows unlimited applets).  
4. **Configure the trigger** – set the schedule or webhook endpoint.  
5. **Store secrets securely** – use GitHub repository secrets or Google Apps Script properties to keep API keys out of the code.  
6. **Test the pipeline** – run the script manually once, verify the output, then enable the trigger.  
7. **Monitor quietly** – add a log line that writes to a free logging service (e.g., GitHub Actions logs) so I can see success or failure without extra cost.

## Tools and Numbers I Use  

- **Python 3.11** – runs on any machine, no licensing fee.  
- **GitHub Free** – provides 2,000 minutes of CI time per month, more than enough for a few hundred executions.  
- **IFTTT Free** – unlimited applets, each with a single webhook call per day.  
- **Google Sheets** – free storage up to 5 GB, sufficient for most small datasets.  

## One Honest Limitation  
The free tiers impose usage caps. For
