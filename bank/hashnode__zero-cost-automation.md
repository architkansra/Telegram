# Zero-cost automation

# Zero-Cost Automation: Running Workflows Without a Monthly Bill

I stopped paying for automation SaaS tools after my monthly bill crossed $40 for workflows that mostly sat idle. I rebuilt the same logic on free tiers and self-hosted tools running on hardware I already owned. The setup took a weekend, and the system has run without a subscription since.

## The zero-cost stack I actually use

I rely on four layers, none of which require a credit card:

- **GitHub Actions** for scheduled code execution. I write a YAML file, push it to a repository, and the runner executes on a cron schedule using the free minutes included with a free account.
- **n8n** self-hosted on an old laptop running Linux. It handles visual workflow logic, HTTP requests, and data transformation without sending my data to a third-party cloud.
- **Make.com** free tier for lightweight app connections when I need a pre-built integration and do not want to write code. It caps operations per month, which is enough for low-volume personal workflows.
- **Cron** on the same laptop for local tasks such as moving files, renaming downloads, and triggering local scripts at set intervals.

## A concrete example: automated link archiving

Here is one workflow I run end to end for $0:

1. I save a link to a private GitHub repository issue using a mobile share sheet.
2. GitHub Actions triggers on the `issues` event.
3. A Python script runs inside the action, fetches the URL, extracts the article title and main text, and appends the result to a Markdown file in the repo.
4. A second action commits the updated file and pushes it back.

The entire chain costs nothing beyond the electricity already used by my computer and GitHub’s free build minutes. I check the archive file once a week and have never hit the free-tier limit because the volume is low—roughly ten to twenty links per week.

## Honest limitation

The trade-off is maintenance. When an API changes, a free tier alters its limits, or my laptop goes offline, there is no support ticket to file. I fix it myself or the workflow stops. Zero-cost automation trades money for time and technical upkeep.

## How to start without spending money

Pick one repetitive task that takes under five minutes and happens on a schedule. Automate only that task using a single free tool. Once it runs reliably for a month, add a second workflow. Do not try to replace your entire digital life in one weekend; the free tiers have operation limits, and debugging multiple new systems at once is frustrating.

The goal is not to eliminate every paid tool. It is to stop paying for automation you barely use, and keep the rest running on infrastructure you control.
