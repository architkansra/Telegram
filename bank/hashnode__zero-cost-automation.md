# Zero-cost automation

# Zero-Cost Automation for Online Earning Workflows

I run my online earning automations on zero software spend. Not a trial. Not a “free for 14 days” offer. Just permanent free tiers that stay free as long as you stay inside their limits.

Here is the stack I use and the exact workflow that connects them.

## The tools

- **Make.com** – 1,000 operations per month on the free plan. Enough for a small lead capture and follow-up system.
- **Google Sheets** – acts as the database and ledger. Free.
- **Telegram** – I built a bot that sends me a message whenever a conversion happens. Free.
- **MailerLite** – free up to 1,000 subscribers and 12,000 emails per month. Free.
- **Carrd** – free one-page site for the landing page. Free.
- **GitHub Actions** – 2,000 minutes per month for scheduled scripts. Free for light use.

That is the entire stack. No paid CRM, no paid funnel builder, no paid automation platform.

## The workflow

A visitor lands on a one-page site, enters an email address to receive a free resource, and then gets a short email sequence that ends with a paid offer.

Here is how the pieces connect:

1. **Capture.** The Carrd page has a simple form that posts to a Make.com webhook.
2. **Store.** Make.com receives the webhook and appends a row to a Google Sheet with the email, timestamp, and source.
3. **Welcome.** Make.com adds the email to a MailerLite audience and triggers the first email immediately.
4. **Follow-up.** Two days later, Make.com checks the sheet for new rows and sends the second email. Four days later, it sends the third email with the offer link.
5. **Alert.** If someone clicks the offer link and reaches a thank-you page, another webhook fires and my Telegram bot sends me a message: “New conversion: [email].”

I check the Google Sheet once a day to see the list grow. I do not log into multiple dashboards.

## Step-by-step setup

**Step 1: Build the capture point.**  
Create a Carrd page with one headline, one paragraph, and an email form. Set the form action to a Make.com webhook URL. Test it by entering your own email and confirming a row appears in Google Sheets.

**Step 2: Connect the webhook.**  
In Make.com, create a scenario with a Webhook module as the trigger. Connect it to a Google Sheets module that adds a row. Map the email field from the webhook to the sheet column. Turn the scenario on.

**Step 3: Build the sequence.**  
Add a MailerLite module to the same scenario or a second scenario. Use the “Add subscriber” action. Then add a delay module—two days—and a “Send email” action. Repeat for the third email at day four with your offer link.

**Step 4: Add the alert.**  
Create a Telegram bot through BotFather. Copy the API token. In Make.com, add a Telegram module that sends a message to your chat ID when the thank-you page webhook fires.

**Step 5: Schedule maintenance.**  
Set a GitHub Action to run once a day that exports the Google Sheet to CSV and emails it to you as a backup. This takes five minutes to configure and costs nothing.

## Honest limitation

Free tiers have hard ceilings. Once you pass 1,000 subscribers, 12,000 emails per month, or 1,000 Make.com operations, you must upgrade or prune your list. Zero-cost automation also means you trade time for money: you
