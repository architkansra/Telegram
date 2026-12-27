# Automation side hustles

# I Sell Small Automations to Local Businesses: My Side Hustle Setup

I bill between $800 and $1,400 a month from automation side projects while keeping a full-time job. I do not build enterprise platforms or AI agents. I sell small, boring workflow automations to local service businesses: cleaning companies, electricians, landscaping crews, and boutique agencies.

Here is exactly how the side hustle is structured, what I charge, and the one trade-off that keeps me from scaling it further.

## What I actually sell

Most small business owners do not need "digital transformation." They need one specific manual task to stop eating their time. I sell fixes for three repeatable pain points:

- **Lead intake:** A website form submission goes into a spreadsheet, triggers a text message to the owner, and creates a calendar event.
- **Invoice routing:** A vendor email with an attachment gets saved to cloud storage, logged in a tracking sheet, and flagged in Slack for payment.
- **Client onboarding:** A signed contract triggers a welcome email, a folder structure in cloud storage, and a task in a project board.

Each build takes between four and ten hours. I charge a flat setup fee of $200 to $500 per automation, plus a monthly maintenance fee of $75 to $150 depending on how many runs the workflow executes.

## The stack I use

I keep the toolset small so I do not spend my evenings learning new software.

- **Make.com** for the workflow logic. It handles the triggers, filters, and API connections better than anything else I have tried for this price point.
- **Airtable** as the lightweight database. Clients can edit records without breaking the automation.
- **Gmail and Google Workspace** for email triggers and attachments.
- **Slack** for internal notifications.
- **Twilio** when SMS is required.
- **Google Sheets** for clients who refuse Airtable and want something they already understand.

I do not write custom code unless a client needs something the no-code tools cannot handle. In those cases, I use a small Python script hosted on Pipedream, but that is the exception, not the rule.

## How I find clients

I do not run ads. I do not post on TikTok. I get clients through three channels:

1. **Local Facebook groups and Nextdoor.** I search for people complaining about manual data entry or missed leads. I reply with a short, specific observation about their process and offer a 15-minute call.
2. **Referrals from accountants and bookkeepers.** They see the messy spreadsheets their clients use and are happy to hand off the automation piece to someone else.
3. **Upwork.** I search for "Zapier," "Make," and "Airtable" jobs with budgets under $1,000. I treat these as portfolio pieces, not long-term income.

When I talk to a prospect, I do not lead with features. I ask what task they do every Monday morning that they hate. If it involves moving information between two apps, I can probably automate it.

## A typical build, step by step

Here is a real example of a workflow I built for a residential cleaning company:

1. **Trigger:** New submission on their website contact form.
2. **Action:** Create a record in Airtable with the client name, address, service type, and preferred date.
3. **Condition:** If the preferred date is within 48 hours, flag the record as "urgent."
4. **Action:** Send an email to the owner with the client details and a link to the Airtable record.
5. **Action:** Send an SMS to the client confirming receipt and giving a booking window.
6. **Action:** Add a task to the team's Trello board with the job address and
