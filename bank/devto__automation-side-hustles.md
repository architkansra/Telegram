# Automation side hustles

# I Build Tiny Automations for Local Businesses as a Side Hustle

The first automation I sold was a four-step workflow that moved new website inquiries into a spreadsheet and sent a confirmation email. I charged $200. It took me six hours to build and test. That single project proved people will pay to remove repetitive manual work from their day.

I do not build enterprise systems. I build small, bounded automations for service businesses: landscapers, cleaning companies, photographers, and boutique agencies. These are the businesses that still copy-paste leads from a contact form into a Google Sheet, or manually text clients to confirm appointments.

## The services I actually sell

Most of my side hustle revenue comes from three repeatable packages:

1. **Lead intake to CRM.** A website form submission creates a row in Airtable or Google Sheets, adds a contact to the CRM, and sends an email to the business owner.
2. **Appointment reminders.** A booking triggers a calendar event, and two hours before the appointment the client receives an SMS or email reminder.
3. **Invoice follow-up.** When a payment is marked overdue in a spreadsheet, the system sends a polite email to the client and notifies the owner in Slack.

Each package has a setup fee and an optional monthly maintenance fee.

## My stack

I keep the toolset small so I do not spend my weekends learning new platforms.

- **Make** (formerly Integromat) for the workflow logic. It handles complex branching better than Zapier for my use cases, and the free tier covers testing.
- **Zapier** for simple one-to-one connections when a client already pays for it and does not want to switch.
- **Airtable** as a lightweight database when the client needs to view and filter records.
- **Google Sheets** when the client already lives in spreadsheets and wants to edit data manually.
- **Gmail** and **Slack** for notifications.
- **Typeform** or **Tally** for intake forms that feed into the automation.

I avoid writing custom code unless a client needs something the no-code tools cannot do. When I do code, it is usually a short Python script running on a $5-per-month VPS to parse an email attachment.

## How I find clients

I do not run ads. I look for businesses with visible contact forms and slow response times. My outreach is a short email or direct message that references a specific gap I saw on their site, not a generic pitch.

Example message structure:

> I filled out the contact form on your site and did not get an automated confirmation. I build small automations that send instant replies and log the lead into a spreadsheet so nothing gets missed. I did one for a local cleaning service last month. Happy to show you a five-minute video of how it works.

One in ten messages gets a reply. One in three replies turns into a paid project.

## A real project walkthrough

A landscaping business wanted to stop losing inquiries from their website. I built this flow:

1. Website contact form submission via webhook to Make.
2. Make creates a record in Airtable with the lead details.
3. Make sends an email to the lead confirming receipt and listing service areas.
4. Make sends a Slack message to the owner with the lead name and phone number.
5. If the lead is not marked as contacted in Airtable within 24 hours, Make sends the owner a reminder.

Build time: 8 hours.  
Setup fee: $450.  
Monthly maintenance: $60 to monitor the webhook and fix broken connections.

The client paid because they were losing leads to competitors who replied faster. The automation did not make them more skilled at landscaping; it just made them faster at replying.

## Pricing

I charge setup fees between $200 and $80
