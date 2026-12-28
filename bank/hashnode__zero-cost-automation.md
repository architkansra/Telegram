# Zero-cost automation

# Zero-Cost Automation: My No-Budget Stack for Online Earnings

I run several small online earning projects, and none of them pay for automation. My monthly software bill for workflows is exactly zero dollars. I built this out of necessity when I had no budget, and I kept it because removing cost removed the pressure to generate immediate ROI from every tool.

Here is the stack I use, the specific workflows it handles, and the trade-off I accept to keep it free.

## The Free Stack

I rely on four categories of tools, all with permanent free tiers or no cost at all:

- **Glue logic:** Make.com (free tier allows a set number of operations per month) and Google Apps Script.
- **Data storage:** Google Sheets and GitHub (private repositories are free).
- **Notifications:** Discord webhooks and email via SMTP.
- **Scheduling:** GitHub Actions free minutes and time-driven triggers in Google Apps Script.

I do not use paid middleware. If a service requires a credit card to start, I do not use it.

## Workflow 1: Lead Capture and Logging

When someone submits a form on one of my landing pages, the submission hits a Google Sheet. A Google Apps Script bound to that sheet watches for new rows. When a new row appears, the script:

1. Sends me a Discord message with the lead’s name and email.
2. Adds a timestamp and a status label of "New."
3. Sends an auto-reply email from a free SMTP relay.

This takes about five minutes to configure. It saves me from checking the form manually, which I was doing three times a day. That is roughly ninety minutes of checking reclaimed each month.

## Workflow 2: Content Distribution

I publish to one primary platform. From there, an RSS feed triggers a Make scenario that:

1. Reads the new item.
2. Formats a short message.
3. Posts it to two secondary channels via their webhooks.

The free tier of Make limits operations, so I only syndicate high-value posts. I manually review the output before it goes live. This keeps the operation count low enough to stay within the free allowance.

## Workflow 3: Uptime Monitoring

I have a GitHub Action scheduled to run every fifteen minutes. It pings a few critical URLs. If a response code is not 200, the action sends a Discord alert to a private channel. Because GitHub Actions provides free minutes each month, this monitoring costs nothing.

I do not monitor every page, only the ones that directly affect earnings. Checking five endpoints instead of fifty keeps me well inside the free minute limit.

## One Honest Limitation

The free tiers have hard ceilings. When a workflow breaks at midnight, there is no support team to open a ticket with. I either debug it myself or it stays broken until I have time to look at it. I accept that trade-off because paying for monitoring would cost more than the revenue those specific workflows generate.

## The Rule I Follow

I only automate something after I have done it manually at least twenty times. If I have not done it twenty times, I do not know where the edge cases are, and an automation will break in ways I cannot predict. Once the task is boring and repeatable, I build the zero-cost version.

Automation should buy back time, not create a new expense. Keeping the cost at zero means the time I save is pure profit.
