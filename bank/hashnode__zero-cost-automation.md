# Zero-cost automation

# Building Zero-Cost Automation That Actually Runs

I stopped paying for automation when my monthly connector bill exceeded the time the workflows saved. I rebuilt everything on free tiers and self-hosted tools. The result runs without a credit card, and it has for over a year.

Here is the stack I use, one concrete workflow, and the trade-off I accept to keep it free.

## The zero-cost stack

I rely on four tools. None require a paid plan for the volume I run.

- **n8n**: Self-hosted via Docker on hardware I already own. It is a visual workflow builder with hundreds of nodes. Because I host it, there is no per-task fee.
- **GitHub Actions**: 2,000 free minutes per month on private repositories. I use it for scheduled scripts that run on a cron schedule.
- **Google Apps Script**: Free with a Google account. It lives inside Gmail, Sheets, and Drive, and triggers on events like new emails or form submissions.
- **Make free tier**: 1,000 operations per month. I use it only for lightweight connections between apps that do not have native n8n nodes.

## A concrete workflow: invoice intake

This is the first automation I moved off a paid plan. It handles incoming invoices without manual copying.

**Trigger**: An email arrives in Gmail with the subject line containing `INVOICE` and an attachment.

**Steps**:
1. Google Apps Script scans the inbox every five minutes for unread messages matching the subject filter.
2. When it finds a match, it downloads the attachment to a specific folder in Google Drive.
3. It extracts the sender, date, and attachment name, then appends a row to a Google Sheet with those four columns.
4. It marks the email as read and adds the label `Processed`.
5. If the script encounters an attachment larger than 25 MB, it skips the file and sends an error email to me.

**Numbers**: I process roughly 60 invoices per month. At the previous paid tool’s rate, that would cost about $18 monthly. On this stack, the cost is $0. The script runs within Google’s daily quota for personal accounts and has never failed due to volume.

## How I host n8n for free

I run n8n in a Docker container on a machine that is already powered on for other tasks. I expose it locally through Tailscale so I can access the workflow editor from anywhere without opening ports on my router. If you do not have spare hardware, the free tier of a cloud provider’s compute instance can work, but you must monitor the instance hours so you do not drift into paid territory.

## One honest limitation

Free tiers have hidden ceilings. Make’s 1,000 operations disappear quickly if you poll an API every minute, and GitHub Actions minutes vanish if you run long container jobs. I hit the Make limit once during a testing loop and had to switch that specific connection to Google Apps Script. Zero-cost automation is free only if you stay inside the limits, which means you cannot scale infinitely without eventually paying or self-hosting more.

## The rule I follow

Before I build any automation, I ask whether the task happens often enough to justify the maintenance. If it runs fewer than ten times per month, I do it by hand. Automation should save time, not create a new system to debug.
