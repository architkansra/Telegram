# Zero-cost automation

# Zero-Cost Automation: My $0 Stack for Repetitive Tasks

I stopped paying for automation tools. My monthly software budget for workflow automation is zero dollars, and it has stayed there for as long as I have been running these systems. I do not use a "free trial that converts to paid." I use tools with permanent free tiers or self-hosted open-source options, and I combine them so the free limits of one tool never block the whole process.

Here is the exact stack I use, the specific workflows I run, and the one trade-off you should accept before copying this setup.

## The Tools

I rely on four tools. None of them require a credit card to start, and none of them charge me for the volume I process.

**Google Apps Script**  
Free with any Google account. It runs JavaScript in Google's cloud and can read/write Google Sheets, send Gmail, create Calendar events, and trigger on a timer. I use it for anything tied to spreadsheets or email.

**GitHub Actions**  
Free for public repositories and includes a generous monthly minute allowance for private repositories. I use it for scheduled tasks that need to run code, fetch APIs, or move files between services.

**n8n (self-hosted)**  
The workflow builder is open-source. I run it on a free cloud instance that stays active without a monthly bill. It connects to HTTP APIs, webhooks, and dozens of services through a visual interface. If you do not want to self-host, the cloud free tier has execution limits that work for low-volume personal automation.

**IFTTT (free tier)**  
I use this only for simple one-to-one triggers, such as "if I post to this RSS feed, then save a copy to a Google Sheet." The free plan limits the number of applets, so I keep it to three or four essential connections.

## A Concrete Workflow: Form Response Follow-Up

This is the automation I run most often. It costs nothing and handles a task I used to do manually.

1. A prospect fills out a Google Form connected to a Google Sheet.
2. A Google Apps Script bound to that sheet checks for new rows every hour.
3. If a row has no entry in the "Follow-up Sent" column, the script sends a templated email from my Gmail account and writes "yes" into that column.
4. If the prospect replies, a Gmail filter labels the thread "Hot Lead," and a second script moves that lead into a separate tracking sheet.

The script runs on a time-driven trigger. I set it to execute every 60 minutes. It processes roughly 20 to 30 submissions per week without touching any paid quota.

## A Concrete Workflow: Scheduled API Check

Some tasks need to run even when my computer is off. For those, I use GitHub Actions.

I created a repository with a single Node.js script that hits a public API, parses the JSON response, and posts a message to a Discord webhook if a condition is met. The `.github/workflows/schedule.yml` file contains a cron expression:

```yaml
name: Scheduled Check
on:
  schedule:
    - cron: '0 */6 * * *'
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: node check.js
    env:
      WEBHOOK_URL: ${{ secrets.WEBHOOK_URL }}
```

This runs every six hours. GitHub provides enough free build minutes for this job to execute thousands of times per month before I would approach a limit.

## Where n8n Fits

I use n8n for multi-step logic that would be painful to write as raw code. Example: when a new item is added to a Google Sheet, n8n waits two days
