# Zero-cost automation

# Zero-Cost Automation: My Setup for Running Workflows Without Paid Tools

I built my first zero-cost automation because I refused to pay a monthly fee just to move data between two apps. The workflow took one afternoon to assemble, and it now runs without me touching it.

Here is the stack I use, the exact workflow I run, and the trade-off I accept to keep it free.

## The tools I rely on

I only use tools with a genuine free tier or an open-source license I can self-host. My current stack is:

- **n8n** (self-hosted): A visual workflow builder. Running it on an old laptop or a Raspberry Pi means no seat fees and no cloud subscription.
- **GitHub Actions**: Scheduled jobs that execute scripts on a timer. The free tier covers more than enough minutes for personal automation.
- **Google Apps Script**: Free execution time inside a Google account. Useful for triggers tied to Sheets, Forms, and Gmail.
- **Telegram Bot API**: Free to send and receive messages. I use it for alerts instead of paying for SMS or push notification services.

## One workflow I actually run

I capture leads from a website form, log them, and notify myself without opening the form dashboard.

**Step 1: Connect the form to a sheet**  
A Google Form writes every submission into a linked Google Sheet. The sheet has columns for timestamp, name, email, and message.

**Step 2: Trigger on new row**  
I wrote a Google Apps Script bound to that sheet. It uses an installable trigger that fires `onFormSubmit`. The script grabs the latest row and packages it as a JSON payload.

**Step 3: Send a Telegram alert**  
The script sends a POST request to my Telegram bot with the submission details. My phone buzzes, and I can decide whether to reply immediately or later.

**Step 4: Draft the follow-up email**  
The same script creates a Gmail draft using a template. It inserts the lead's name and email, then leaves the draft in my Gmail Drafts folder. I review drafts once a day instead of watching the form in real time.

## Numbers behind the setup

- Setup time: roughly 90 minutes the first time, including bot creation and script debugging.
- Monthly executions: about 400 across all my free-tier automations.
- Direct cost: $0.
- Time saved: approximately 4 hours per week of manual checking and copying.

## The honest limitation

Free tiers have rate limits and no guaranteed uptime. If my self-hosted n8n instance goes down or my GitHub Actions minutes run out, the workflow stops until I fix it. There is no support ticket to open. I trade convenience and reliability for the absence of a monthly bill.

## How to start without spending money

Pick one repetitive task you do manually at least once a week. Map the inputs and outputs. Choose a free tool that connects those two points. Build the smallest possible version first, test it with dummy data, and only then connect it to live traffic. Automation does not have to be complex to be useful, and it does not have to cost anything to start.
