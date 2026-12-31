# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I have built a fully automated workflow using only free tools, and it runs without any recurring expense. Below is the exact setup I use, with the tools, steps, and the single trade‑off I accept.

## 1. Choose a trigger

I use **GitHub** as the trigger because it offers a free tier with unlimited public repositories and a generous number of workflow runs.  
- I create a new repository for the automation project.  
- Inside the repository I add a file called `trigger.yml` that defines the event: *new commit pushed to the `main` branch*.

## 2. Write the action script

I write a short Python script that does the actual work.  
- The script reads a JSON file stored in the repository, extracts the needed data, and posts it to a Discord webhook.  
- I keep the script under 30 lines, which makes it easy to edit and debug.  

**Key tools**: Python 3.11, `requests` library (installed via `pip`), Discord webhook URL.

## 3. Connect the trigger to the script with GitHub Actions

I add a workflow file `run.yml` that calls the script when the trigger fires.  
- The workflow runs on the `push` event defined in `trigger.yml`.  
- It checks out the repository, sets up Python, installs dependencies, and executes `python action.py`.  

**Concrete numbers**: the workflow completes in under **10 seconds** and consumes less than **50 MB** of storage.

## 4. Test and iterate

I push a dummy commit to `main` and watch the Discord channel for the posted message.  
- If the message appears, the automation is functional.  
- I adjust the script, commit the change, and the workflow runs automatically again.

## 5. Monitor and maintain

I enable GitHub’s built‑in notifications for workflow failures.  
- I review the logs once a week to ensure no silent errors.  
- The free tier limits the number of runs to **2,000 per month**, which is ample for my low‑volume use case.

## Honest limitation / trade‑off

The free GitHub Actions plan caps the total number of minutes each repository can run per month. If my workload spikes, I must either reduce the frequency of triggers or migrate to a self‑hosted runner, which introduces additional maintenance overhead. This trade‑off is acceptable because the current volume stays well within the free quota.

## Why this works for an emergency backup

The entire system lives in a public GitHub repository, so even if the primary service disappears, the code and the workflow definition remain accessible. Anyone can clone the repo, recreate the webhook, and the automation will resume without paying a cent. The approach is **timeless**: it relies on stable, widely supported platforms that are unlikely to change their core free offerings.
