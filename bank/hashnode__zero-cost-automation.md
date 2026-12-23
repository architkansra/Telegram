# Zero-cost automation

# Zero-Cost Automation: The Workflows I Run for $0 a Month

I operate on a simple rule: any task that repeats more than twice a week and takes longer than ten minutes either gets automated or gets cut. My budget for tooling is zero dollars, so every workflow I rely on is built from free tiers, open-source tools, or a script I wrote once and never touched again. Here is the exact stack, the numbers that matter, and the one place where the whole approach stops being worth it.

## The Constraint I Design Around

I do not start by asking which tools are free. I start by listing the manual steps in a workflow and counting how many times a human has to touch the data. If the answer is more than two touches, the workflow is a candidate. If the data lives in more than two apps, it is a strong candidate. The goal is not elegance; the goal is removing my own hands from the process.

## The Stack That Costs Nothing

These are the tools I actually use, with their free limits written down so I do not accidentally exceed them:

- **GitHub Actions**: 2,000 minutes per month on private repositories, unlimited on public ones. I use this to run scheduled Python scripts.
- **Google Apps Script**: free with a Google account, with daily quotas of 20,000 URL fetch calls and 6 hours of total script runtime. I use this for anything that touches Gmail, Sheets, or Drive.
- **Make**: 1,000 operations per month on the free tier. I use this when I need a visual scenario between two SaaS apps and do not want to write the API glue.
- **Zapier**: 100 tasks per month free. I keep this only for single-step zaps between apps Make does not support.
- **n8n (self-hosted)**: free if you run it on a machine you already own or on a free-tier cloud instance. I use this when I need logic that Make cannot express without paying.
- **Telegram Bot API**: free, unlimited messages to chats I own. I use this as my notification channel instead of Slack or email.
- **Airtable free tier**: 1,000 records per base, 1 GB of attachments. I use it as a lightweight database for pipelines that outgrow Google Sheets.

If a workflow cannot fit inside these limits, I do not bend the workflow to fit. I either split it across two tools or I accept that it belongs in the paid category.

## Example One: Content Republishing

I write a post once and want it available in three places. Doing this by hand takes about 25 minutes per post, mostly copy-pasting and reformatting.

The automated version:

1. I publish the canonical version as a Markdown file in a GitHub repository.
2. A GitHub Actions workflow triggers on push to the main branch.
3. The workflow runs a Python script that reads the Markdown file, converts it to the target format for each platform using a template, and pushes it via each platform's API.
4. The script sends me a Telegram message listing which platforms succeeded and which returned an error.

Total manual time after setup: about 30 seconds to review the diff and push. The workflow consumes roughly 4 minutes of GitHub Actions time per run, which keeps me well under the monthly limit.

## Example Two: Lead Capture to Spreadsheet

A form submission arrives by email. I want the sender's name, email, and message in a Google Sheet, plus a Telegram alert if the message contains the word "urgent."

The automated version:

1. A Gmail filter labels matching emails with `lead`.
2. A Google Apps Script trigger runs every 15 minutes and searches for unread emails with that label.
3. The script parses the sender and body, appends a row to the target Sheet, marks the email as read, and sends a Telegram message only if the body contains "urgent."
4. If parsing fails, the script logs the raw email to a separate tab called `failed` instead of silently dropping it.

This uses zero external tools. The only cost is 15 minutes of my time per quarter to check the `failed` tab.

## The Honest Limitation

Zero-cost automation is not free. It costs time, and it costs fragility. Free tiers change their limits without warning. A script that worked last month can break because an API added a required field. When something breaks at 2 a.m., there is no support ticket to file. I am the support team.

The other cost is maintenance debt. Every free workflow I build is a small program I now own. I have about a dozen of them, and roughly one breaks every few months. That is two to four hours of unplanned debugging work per month. If I valued that time at even a modest hourly rate
