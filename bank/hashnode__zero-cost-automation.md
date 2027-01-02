# Zero-cost automation

# Building Zero-Cost Automation Pipelines That Actually Run

I stopped paying for automation when I realized my monthly SaaS bill was higher than the value the tasks were saving me. I rebuilt everything using free tiers, open-source software, and hardware I already owned. The system has been running for years without a single invoice.

Here is the exact stack I use, a concrete example of a pipeline I built, and the one trade-off you need to accept before you start.

## The zero-cost stack

I rely on four tools that cost nothing when used within their limits.

**GitHub Actions**
Free accounts get 2,000 minutes of compute per month for public repositories. That is enough for small scripts that run on a schedule. I use it to trigger API calls, parse responses, and push data to other services.

**Google Apps Script**
This is a free JavaScript environment tied to a Google account. It can read and write Google Sheets, send emails, and respond to webhooks. The daily limit is 90 minutes of total execution time, which is more than enough for lightweight automation.

**Self-hosted n8n**
I run n8n on an old laptop connected to my home network. It is a visual workflow tool that connects hundreds of services without writing code. Since I host it myself, there is no monthly fee. The only cost is electricity, which I was already paying.

**Python with cron**
For anything that needs custom logic, I write a Python script and schedule it with cron. It runs on the same laptop that hosts n8n. No cloud compute required.

## A concrete automation: daily data export

I needed to pull records from an internal API and append them to a Google Sheet every day. Here is how I built it for zero dollars.

**Step 1: Write the fetch script**
I wrote a Python script that authenticates with the API using an environment variable, requests the last 24 hours of records, and converts the JSON response into a CSV string.

**Step 2: Create the receiving endpoint**
I deployed a Google Apps Script web app that accepts a POST request. It parses the CSV string and appends each row to a specific sheet. The script logs every row it writes so I can verify the data later.

**Step 3: Schedule the runner**
I added a GitHub Actions workflow file to a private repository. The workflow runs on a schedule, checks out the repository, installs Python dependencies, and executes the script. The script sends the CSV to the Apps Script webhook URL.

**Step 4: Verify the output**
The next morning, the sheet contains the new rows. If the API is down, the GitHub Action fails and sends me an email. I check the log once a week to make sure nothing broke.

Total monthly cost: $0.

## The honest limitation

Free tiers have hard ceilings. GitHub Actions stops after 2,000 minutes. Google Apps Script stops after 90 minutes of execution per day. If your automation grows beyond those limits, you must either optimize the code or move to a paid plan. I hit the Apps Script limit once when I tried to process 10,000 rows in a single trigger. I had to split the job into smaller batches across multiple days. Zero-cost automation works, but it does not scale infinitely without engineering effort.

## What I would automate next

If I were starting over, I would begin with one repetitive task that takes less than five minutes a day. I would connect two free tools, verify the output manually for a week, and only then add scheduling. Most failed automation projects start with a complex workflow and no proof that the individual steps work. Start small, keep it free, and expand only after the first pipeline runs without intervention.
