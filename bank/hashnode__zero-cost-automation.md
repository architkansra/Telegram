# Zero-cost automation

# Zero-Cost Automation: How I Run Workflows Without Paying for SaaS

I used to pay $29 a month for an automation platform to move data between three tools I already used. The workflow was simple: when a form was submitted, add a row to a spreadsheet, send a Slack message, and create a task in a project board. The price felt wrong for something that ran for maybe ten seconds a day.

I rebuilt the same system for zero dollars. It has been running for over two years without a subscription bill. Here is how I did it, the exact stack I use, and where it breaks.

## The free stack I actually use

I only count a tool as zero-cost if it has a permanent free tier or can be self-hosted on hardware I already own. Trial periods do not count.

- **n8n (self-hosted)**: A visual workflow builder. I run it in Docker on an old laptop that sits on my desk. It handles API connections, conditional logic, and scheduled triggers.
- **GitHub Actions**: Free for public repositories and includes 2,000 minutes per month for private ones. I use it for scripts that need to run on a schedule without leaving a computer on.
- **Google Apps Script**: Free with a Google account. It runs in the cloud and can read Gmail, write to Google Sheets, and manage Drive files.
- **Bash and cron**: Built into Linux and macOS. I use it for local file renaming, log rotation, and moving backups between folders.
- **Make.com free tier**: Limited to 1,000 operations per month. I keep it as a backup for quick webhooks, but I do not rely on it for anything critical.

## A concrete example: receipt archiving

Every month I receive about 40 receipts by email. I used to download them manually and log them in a spreadsheet. Now the process runs without me.

I wrote a Google Apps Script that:
1. Searches Gmail for messages with the label `receipts` received in the last hour.
2. Downloads every PDF attachment.
3. Saves the files to a specific Drive folder named by month.
4. Appends a row to a Google Sheet with the sender, date, subject, and file link.
5. Removes the label so the message is not processed twice.

To set it up, open a Google Sheet, go to **Extensions > Apps Script**, paste the code, and add a time-driven trigger to run every hour. The script processes roughly 40 receipts per month and saves me about 30 minutes of manual work. The cost is zero because it stays within Google’s daily quota for personal accounts.

For more complex logic, I use the self-hosted n8n instance. A typical workflow looks like this:

- Webhook receives a form submission.
- IF email contains an invoice, THEN extract the total amount using a regex.
- IF amount is greater than 500, THEN create a high-priority task in the project board.
- ELSE, add a row to the accounting spreadsheet.

All of this runs on the old laptop. The only electricity cost is the one I would pay anyway to keep the machine on.

## Where zero-cost automation fails

The honest trade-off is support. When a paid platform breaks, you email support and someone fixes it. When my self-hosted n8n instance crashes after a Docker update, I am the support team. I have spent Saturday mornings reading logs because a node deprecated an authentication method or a cron job filled up a disk.

Free tiers also have hard ceilings. GitHub Actions stops after the monthly minutes are used. Google Apps Script throttles if too many scripts run at once. Make.com cuts off at 1,000 operations. You have to design workflows that stay inside
