# Zero-cost automation

# Zero-Cost Automation: My $0 Stack for Running an Online System

I built my first automated earning system with a budget of exactly zero dollars. Not a trial, not a freemium plan that converts to paid after thirty days—zero. The trick is not finding one magic free tool. It is stitching together free tiers so their limits overlap without leaving gaps.

Here is the stack I use, the exact workflow, and the one trade-off you should know before you copy it.

## The tools

I rely on five services that all have permanent free tiers:

- **Google Sheets**: Acts as the database and front-end. Free.
- **GitHub Actions**: Runs scripts on a schedule. The free tier includes 2,000 minutes of compute time per month, which is more than enough for a few daily jobs.
- **Make.com**: Connects the apps and moves data between them. The free plan allows 1,000 operations per month.
- **Brevo**: Handles transactional email. The free plan allows 300 emails per day.
- **Telegram Bot API**: Sends alerts to my phone when a human response is needed. Free.

None of these require a credit card to start, and none of them force an upgrade at a specific usage level that would break the system.

## The workflow

This is the exact sequence I run for outreach and follow-up in an online-earning setup:

**Step 1: Collect leads**  
A web form or a manual paste drops new rows into a Google Sheet. Each row has a name, email, website, and status column. I keep the sheet under 5,000 rows so lookups stay fast.

**Step 2: Schedule the check**  
A GitHub Action workflow triggers a Python script every six hours. The script reads the sheet, finds rows where status is empty, and checks that the email address is valid using a basic regex. It skips anything already marked as contacted or bounced.

**Step 3: Send the first message**  
The script pushes valid leads to Make.com. Make creates a draft in Brevo using a plain-text template I wrote myself. No HTML, no images, just a short message and one question. Brevo sends it from a verified domain I own.

**Step 4: Log the result**  
Make writes the message ID and timestamp back into the Google Sheet and sets the status to "sent." If the email bounces, Brevo sends a webhook back to Make, which updates the status to "bounced" so the script never retries it.

**Step 5: Handle replies**  
When someone replies, Brevo forwards the email to a Make webhook. Make parses the sender address, matches it to the row in Google Sheets, and sends me a Telegram alert with the lead’s name and a link to the thread. I reply manually from there. Automation handles the volume; I handle the conversation.

## The numbers

I run this on roughly 200 to 300 new records per week. Each GitHub Action run takes under a minute. At 300 emails per day through Brevo, I stay well inside the free limit. The Make.com operations usually land around 600 to 800 per month, leaving headroom for error retries. Total monthly cost: zero dollars.

## The honest limitation

The free tier of Make.com is the bottleneck. If a month spikes above 1,000 operations, the scenarios stop running until the next billing cycle. There is no automatic rollover, and there is no warning email that arrives before the halt. I have to check the operation count manually, or the system goes silent mid-month. For a low-volume system that is manageable; for anything scaling past a few hundred leads per week, the free
