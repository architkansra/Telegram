# Zero-cost automation

# Zero-Cost Automation: How I Run Workflows Without Paying for SaaS

I used to pay a monthly subscription for a tool that did one thing: watch a folder, rename incoming PDFs, and save them to cloud storage. I replaced it with a 30-line Python script and a cron job running on an old laptop I already owned. My monthly cost dropped to zero, and the workflow still runs without me touching it.

Zero-cost automation means building repeatable processes using free tiers, open-source software, and hardware you already have. It is not about finding a loophole; it is about matching the tool to the task instead of defaulting to a paid subscription.

## The stack I actually use

I rely on four tools, all of which have a permanent free option:

- **Google Apps Script**: Free with a Google account. Runs JavaScript in the cloud and can trigger on Gmail, Sheets, Calendar, or time-based events.
- **n8n**: Self-hosted workflow engine. I run it in a Docker container on a Raspberry Pi. The source-available license allows self-hosting without a seat license.
- **GitHub Actions**: 2,000 free minutes per month on private repositories. Good for scheduled scripts, API polling, and file generation.
- **Shell scripts + cron**: Pre-installed on Linux and macOS. Best for local file moves, renames, and backups.

I do not use Zapier or Make for production zero-cost work. Their free tiers cap out at roughly 100 to 1,000 operations per month, which is enough for a demo but not for a daily business process.

## A concrete example: invoice archiving

Here is the exact workflow I run for incoming invoices:

1. Gmail applies the label `Invoice` to messages from a specific vendor.
2. An Apps Script bound to a Google Sheet triggers every hour.
3. The script searches Gmail for `label:Invoice has:attachment`, downloads each PDF, and saves it to a folder in Google Drive named by year and vendor.
4. It appends a row to the Sheet with the date, sender, filename, and Drive link.
5. It removes the `Invoice` label so the message is not processed twice.

The script is about 45 lines. It handles roughly 40 files per month without touching Google’s quota limits. Setup took one afternoon. Maintenance has been under five minutes per month.

## Step-by-step: how I start any zero-cost automation

I follow the same sequence every time:

1. **Pick a repetitive task** that takes at least five minutes per week and follows fixed rules. If a human has to make a judgment call each time, it is not ready for automation.
2. **Map the inputs and outputs.** For the invoice example: input is an email with a PDF attachment; output is a file in Drive and a row in a Sheet.
3. **Choose the cheapest tool that can do the job.** Local file operations go to a shell script. Cloud API glue goes to Apps Script. Multi-step logic across services goes to self-hosted n8n.
4. **Build the manual version first.** I perform the steps by hand two or three times to catch edge cases before writing code.
5. **Write the script with logging.** I always include timestamps and error messages in a log file. Silent failures are the most common reason free automations break.
6. **Schedule it.** I use cron for local scripts and time-driven triggers for Apps Script. I never rely on “run it when I remember.”
7. **Test for one week.** I check the output manually against the manual process. If they match, I turn off the manual version.

## Numbers I track

- **Cost:** $0 per month.
- **Setup time:** 1 to 4 hours per workflow
