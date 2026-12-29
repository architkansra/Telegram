# Zero-cost automation

# Zero-Cost Automation: The Stack I Run Without a Credit Card

I used to pay $29 a month for a workflow tool that copied rows between two spreadsheets. It took me two weekends to rebuild the same thing with free tools, and I haven't missed a payment since.

Here is exactly what I use, how I put it together, and where it breaks.

## The tools that cost nothing

I stick to four categories. None of them require a credit card to start, and none of them lock my data behind a paywall if I stop using them.

**GitHub Actions**  
Free accounts get 2,000 minutes per month of build time on private repositories. That is enough to run a scheduled script every hour for the whole month with minutes to spare. I use it as a cloud cron job.

**Python 3**  
It is already installed on macOS and most Linux distributions. On Windows, the official installer is free. I write scripts with only the standard library so I never have to manage paid dependencies or worry about a library changing its license.

**n8n (self-hosted)**  
The desktop app and the self-hosted version are free. I run it in a Docker container on an old laptop I already own. It gives me a visual workflow builder without the per-task pricing of cloud automation platforms.

**Built-in task schedulers**  
cron on Linux and macOS, Task Scheduler on Windows. These run local scripts at boot, daily, or on idle without any external service.

## A concrete automation I run every day

I monitor a public API that updates once per day. When a specific value changes, I want a note in my task list. I used to check it manually. Now it runs automatically.

### Step 1: The script

I wrote a Python script called `check_update.py`. It uses `urllib` to fetch JSON from the API, compares the latest value to a number stored in a text file, and if the value is higher, it creates a GitHub issue using the GitHub REST API with a personal access token.

The script is under 60 lines. It does not use `requests` or any external package because I want it to run anywhere Python exists without `pip install`.

### Step 2: The schedule

In my repository, I created `.github/workflows/daily_check.yml`:

```yaml
name: Daily Check
on:
  schedule:
    - cron: '0 9 * * *'
  workflow_dispatch:

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run check script
        run: python check_update.py
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

The `cron: '0 9 * * *' line means the workflow runs at 09:00 UTC every day. I can trigger it manually with `workflow_dispatch` if I need to test a fix.

### Step 3: Secrets

I store my personal access token in the repository's Secrets and variables settings. The script reads it from an environment variable, never hard-coded in the file.

### Step 4: Logging

Every run uploads the output as a workflow artifact. I keep the last 30 runs. If something breaks, I can download the log and see exactly which line failed.

## Where I draw the line with visual builders

I tried building the same check in n8n. It took me twenty minutes to drag nodes onto the canvas and connect them. It looked great until I realized the self-hosted instance needed Docker Compose, a reverse proxy, and certificate renewal if I wanted to reach it from outside my house.

For a single daily check, that was too much maintenance. I use n8n for multi-step visual
