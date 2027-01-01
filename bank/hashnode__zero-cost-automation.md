# Zero-cost automation

# Zero-Cost Automation: Running Pipelines Without Paying for Infrastructure

I built my first zero-cost automation because I was tired of copying data between two spreadsheets every Monday morning. It took me forty minutes each week, and I kept forgetting to do it until Tuesday. I wrote a script, hooked it to a free scheduler, and now it runs while I sleep. I have not paid for automation infrastructure in years.

Here is how I approach it, the specific stack I use, and the one trade-off you have to accept.

## The mindset: pay with time, not money

Paid automation tools sell convenience. They give you polished dashboards, pre-built connectors, and customer support. Zero-cost automation means you provide the glue code, the error handling, and the maintenance. The software is free; your time is the currency.

I only automate tasks that meet three conditions:
- The task repeats on a predictable schedule or trigger.
- The task is rules-based, not judgment-based.
- A failure will not cost me money or data if I do not notice it for twenty-four hours.

If a process fails those tests, I do not automate it yet.

## My zero-cost stack

I use three layers that cost nothing to run:

**1. GitHub Actions**  
For anything tied to code or a repository, I use GitHub Actions. It runs workflows on virtual machines provided by GitHub. Public repositories get unlimited free minutes; private repositories get a monthly allotment that is enough for personal scripts. I use it for tasks like checking whether a website is still online, pulling an API response into a CSV, or triggering a notification when a dependency updates.

**2. n8n self-hosted**  
For visual workflows with multiple steps, I run n8n in a Docker container on hardware I already own. n8n is fair-code licensed, so self-hosting it is free. I connect it to services that offer free tiers or webhooks, and I let it handle the branching logic: if condition A, send email; if condition B, write to a spreadsheet.

**3. Cron on existing hardware**  
For simple, single-command tasks, I use the cron daemon on a machine that is already running. A Raspberry Pi, an old laptop, or a virtual private server I pay for anyway can execute a bash script at any interval I choose. There is no additional cost because the hardware is already amortized.

## A concrete example: archiving starred repositories

I wanted a list of every GitHub repository I star, saved to a Google Sheet so I could review them later. Doing it manually meant opening GitHub, copying the URL, opening the sheet, and pasting. I automated it in four steps.

**Step 1: Get a personal access token**  
I generated a GitHub personal access token with `public_repo` scope. This token lets a script read my starred repositories without me entering a password.

**Step 2: Write the Python script**  
The script uses the GitHub REST API to list starred repositories, then appends new entries to a Google Sheet via the Google Sheets API. It compares the repository ID against what is already in the sheet so it does not create duplicates. The script is about sixty lines long.

**Step 3: Store secrets safely**  
I put the GitHub token and Google credentials in GitHub Secrets, never in the code itself. The workflow pulls them in as environment variables at runtime.

**Step 4: Schedule the workflow**  
I created a GitHub Actions workflow file that runs the script once per day. The YAML file is roughly twenty lines. It checks out the repository, sets up Python, installs dependencies, and executes the script.

The whole thing runs on GitHub's infrastructure. I do not own a server for this, and I do not pay a monthly subscription.

##
