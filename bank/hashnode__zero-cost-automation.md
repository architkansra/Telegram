# Zero-cost automation

# Zero-Cost Automation: The Stack I Use to Run Workflows for $0

I stopped paying for automation when my monthly bill hit $47 for a workflow that moved rows between two spreadsheets. It felt absurd to pay nearly fifty dollars to copy data that took three seconds to move. So I rebuilt the same process using only free tiers, self-hosted tools, and scripts I run on hardware I already owned. It has been running without a subscription for over two years.

Here is exactly what I use, how I put it together, and where it falls short.

## The tools that cost nothing

I rely on a mix of self-hosted software and generous free tiers. None of these require a credit card to start.

- **n8n (self-hosted)** – I run this on an old laptop with Ubuntu and Docker. It handles visual workflows: webhooks, HTTP requests, and conditional logic. The software is free; I only pay for electricity.
- **GitHub Actions** – 2,000 free minutes per month on private repositories. I use it for scheduled jobs, like checking a website for changes once a day.
- **Google Apps Script** – Free with any Google account. It runs serverless JavaScript bound to Google Sheets, Forms, or Gmail. Limit: 100 triggers per day per user, and individual scripts can run for up to six minutes.
- **Make.com** – Free tier includes 1,000 operations per month. Good for connecting apps that do not have webhooks.
- **SendGrid** – 100 emails per day on the free plan. Enough for alerts and basic notifications.
- **Cron** – Built into Linux. I use it for local scripts that back up folders or rotate logs.

## A concrete automation I run

One of my most useful zero-cost workflows captures form submissions and turns them into tasks.

1. A visitor fills out a Google Form.
2. The form writes to a linked Google Sheet.
3. A Google Apps Script bound to that sheet fires on every new submission (`onFormSubmit` trigger).
4. The script sends an HTTP POST to an n8n webhook running on my laptop.
5. n8n parses the payload, checks if the email domain matches a blocklist, and if it passes, creates a card in Trello using Trello’s free API.
6. If the submission fails validation, n8n sends an email through SendGrid’s free tier explaining why.

The entire chain costs $0 per month. The only resource I consume is the laptop’s idle power and a few hundred operations on Make or n8n when I test changes.

## Where the numbers matter

Free tiers are not unlimited, so I design around the constraints:

- **Google Apps Script:** I keep each function under two minutes to avoid the six-minute hard limit. I batch updates so I do not burn through the daily trigger quota.
- **GitHub Actions:** I schedule jobs at odd hours (e.g., 03:15 UTC) so they do not collide with my CI/CD builds and eat into the 2,000-minute monthly allowance.
- **n8n:** Because I self-host, the bottleneck is RAM. My laptop has 8 GB, and n8n stays under 512 MB for simple workflows. If I add heavy image processing, I would need to offload that or upgrade the machine.
- **SendGrid:** I stay under 100 emails per day. If I need more, I switch to a different free SMTP relay or consolidate notifications into a daily digest.

## The honest limitation

Zero-cost automation trades money for time and fragility. Because I am stitching together five or six free services, if one provider changes its API, lowers its free-tier limits, or blocks self-hosted webhooks
