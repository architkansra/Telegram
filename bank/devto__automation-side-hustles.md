# Automation side hustles

# How I Run a Small Automation Side Hustle

I spend about six hours a week building and maintaining simple automations for small businesses. It brings in roughly $1,100 to $1,400 a month, depending on how many new setups I sell. I do not have a team, and I do not write much custom code. Most of what I sell is glue between tools the client already pays for.

Here is how the work actually looks.

## The services I sell

I focus on three repeatable automations:

1. **Lead intake to CRM.** A website form submission creates a record in Airtable, sends a Slack message to the owner, and adds a row to a Google Sheet for tracking.
2. **Invoice follow-up.** When a payment is marked late in a spreadsheet, the system drafts a polite email in Gmail and logs the send date so nothing goes out twice.
3. **Appointment confirmation.** A new calendar booking triggers a confirmation text via Twilio and adds the client to a welcome email sequence in MailerLite.

I charge $300 to $500 per setup, plus $40 to $80 per month for maintenance and monitoring. With four active clients, the recurring portion covers my tool subscriptions and leaves a few hundred dollars in profit.

## My stack

I keep the toolbox small so I am not juggling ten different platforms.

- **Make.com** for the workflow logic. I prefer it over Zapier because the visual builder makes it easier to show a client exactly where data moves.
- **Airtable** as a lightweight database when the client does not have a CRM.
- **Google Sheets** for clients who want to edit data themselves.
- **Gmail** and **Slack** for notifications.
- **Twilio** for SMS.
- **Stripe** webhooks for payment status checks.

## How I find clients

I do not run ads. I look for businesses that already use two or more cloud tools and still copy-paste data between them. My outreach is simple: I record a two-minute Loom video showing their current manual process and a side-by-side view of the automated version. I send the link with a short note and a fixed price for the build.

If they say yes, I ask for 50 percent upfront. I build the automation in a sandbox account, walk them through it on a call, then transfer ownership or add them as a collaborator so they can see the runs.

## One honest limitation

Automations break. A vendor changes an API, a client renames a column in their spreadsheet, or a payment webhook stops firing. I spend roughly five hours a month fixing broken workflows, and I include that in my maintenance fee. If you hate troubleshooting other people's processes, this side hustle will feel like a second job instead of passive income.

## What I would do first

Pick one repetitive task you have seen a small business do manually. Build it for free for one client to use as a case study. Record the before and after. Then charge the next client.
