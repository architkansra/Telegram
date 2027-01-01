# Automation side hustles

# I Sell Small-Business Automation Workflows as a Side Hustle

I started selling automation setups to local service businesses after I built one for my own invoicing problem. The first client paid me $400 to connect their website intake form to their calendar and email system. I have since repeated that pattern with about a dozen clients, and the work runs on evenings and weekends.

## What I actually sell

Most small businesses do not need a custom software project. They need one repetitive task removed from their day. I sell fixed-scope workflows that move data between tools they already use. Common examples:

- New website form submission creates a Google Sheet row, adds the lead to a CRM, and sends a confirmation email.
- Completed Stripe payment triggers an invoice PDF and a thank-you message.
- Calendar booking creates a client folder in Google Drive and notifies the team in Slack.

I charge a one-time setup fee between $250 and $600 depending on complexity, plus a $40 to $80 monthly maintenance fee if they want me to monitor the workflow and fix breaks.

## The stack I use

I keep the toolbox small so I do not spend my side-hustle time learning new platforms.

- **Make** (formerly Integromat) for the workflow logic. It handles multi-step scenarios better than simpler tools, and the free tier is enough to build and test.
- **Google Sheets** as a lightweight database for client records.
- **Gmail** and **Microsoft Outlook** for email triggers and sends.
- **Airtable** when a client needs a visible pipeline instead of a spreadsheet.
- **Twilio** for SMS appointment reminders.
- **Hunter.io** or **Apollo.io** for email enrichment when I sell lead-generation automations.

I do not write custom code unless a client has an API that no no-code tool supports. That has happened twice in two years.

## A real workflow example

One client runs a residential cleaning business. Their old process was: customer submits a form, owner manually checks email, copies details into a spreadsheet, then texts the cleaner. I replaced it with this Make scenario:

1. Watch a Google Form for new responses.
2. Parse the address and service type.
3. Create a row in a Google Sheet named "Jobs."
4. Send a templated Gmail to the customer with a booking link.
5. Send an SMS to the assigned cleaner via Twilio with the job address and time.

Build time: about four hours. Setup fee: $350. Monthly maintenance: $50. The owner said it saved them roughly six hours per week.

## How I get clients

I do not run ads. I reach out to businesses that already use digital tools but clearly do manual data entry. My first message references a specific inefficiency I spotted on their website or in a review, then offers a 15-minute audit.

I keep the audit short. I show them one broken manual step, draw the automation on a whiteboard or shared screen, and quote a fixed price. If they say no, I ask if I can send a one-page summary anyway. About one in four summaries turns into a paid project within a month.

## The honest limitation

Automation side hustles are not passive income. APIs change, authentication tokens expire, and clients edit their spreadsheets in ways that break triggers. I spend roughly two hours per month fixing broken workflows across my client base. If you hate troubleshooting at 10 p.m. because a client’s Zap stopped running, this is not the right side hustle.

## How to start

Pick one repetitive task you or someone you know does manually. Build the automation for free using Make and Google Sheets. Record a five-minute video showing it working. Send that video to three business owners who do that same task. Charge a setup fee only
