# Zero-cost automation

# Zero-Cost Automation: My Free-Tool Stack for Online Earning

I run my online earning system on exactly zero dollars of monthly software costs. I did not start with a budget, and I still do not pay for the core automation layer. Every piece of the pipeline uses a free tier or an open tool that has been stable for years.

Here is the stack I use and the exact workflow that keeps it running.

## The Tools

- **Google Sheets** as the database and ledger
- **Gmail** for outbound messages
- **Make.com** on the free plan as the workflow engine
- **Telegram** for instant alerts

All four are free to start. I have never upgraded any of them.

## The Workflow

I built one scenario that handles lead intake end to end. It works like this:

1. A visitor fills out a form connected to a Google Sheet.
2. Make.com watches that sheet for new rows.
3. When a new row appears, the scenario sends a confirmation email through Gmail using a template I wrote once.
4. It sends me a Telegram message with the lead’s name and email.
5. It marks the row as "contacted" in the same sheet so I do not follow up twice.

The whole scenario takes under ten minutes to set up. Once it is live, it runs without me opening my laptop.

## Numbers That Matter

- **Monthly software spend:** $0
- **Leads processed per month:** roughly 300 to 400, depending on traffic
- **Manual follow-up time saved:** about five hours per week
- **Error rate:** near zero, as long as the source data has an email column

I stay inside the free operation limit by only triggering the scenario on new rows, not by polling constantly. That keeps the task count low enough that I never hit a paywall.

## One Honest Limitation

The free workflow engine caps the number of operations per month. If a campaign suddenly drives thousands of submissions in a single day, the scenario pauses until the next billing cycle. I accept that trade-off because paying for scale would defeat the purpose of a zero-cost system. For my current volume, the limit has never been a problem.

If you are starting from scratch, copy this exact shape: sheet as the source of truth, one automation tool to move data, email for delivery, and a chat app for alerts. Keep the logic simple, stay within the free tier, and let it run while you focus on the offer instead of the admin.
