# Automation side hustles

# How I Run Automation Side Hustles Without Quitting My Day Job

I charge between $400 and $900 to build a single automation for small businesses. I do this on evenings and weekends while working a full-time job. Over the last few years, I have delivered roughly forty of these projects, mostly for service businesses, e-commerce shops, and solo consultants.

Here is how I structure the work, which tools I use, and where the model breaks down.

## The Services I Sell

I do not sell "digital transformation." I sell one narrow outcome: a repetitive manual task stops happening by hand.

The three automations I build most often are:

- **Lead intake to CRM.** A website contact form submission creates a record in Airtable, sends a Slack message to the owner, and adds the lead to a Google Sheet for tracking.
- **E-commerce order sync.** New orders from a store are pushed into an accounting spreadsheet and trigger a shipping notification email.
- **Invoice parsing.** PDF invoices emailed to a shared inbox are parsed for vendor name, amount, and due date, then logged into a payment tracker.

Each build takes me between four and ten hours, depending on how messy the client's current process is.

## My Tool Stack

I keep the stack small so I do not spend my side-hustle time learning new platforms.

- **Make.com** for visual workflow automation. I use it for most client work because the error handling is visible and the free tier is enough to prototype.
- **Airtable** as a lightweight database when the client does not have a CRM.
- **Google Sheets** when the client wants something they can edit themselves.
- **Gmail API** via a small Python script for inbox parsing when no native integration exists.
- **Stripe** for collecting deposits and final payments.
- **Typeform** for client intake forms so I gather requirements before a call.

I avoid custom-coded backends unless the task truly requires it. Maintenance kills side hustles faster than scope creep.

## How I Find Clients

I do not run ads. I rely on three channels that work regardless of the platform algorithm:

1. **Local business directories.** I look for businesses with websites that clearly have manual contact forms or basic online booking but no visible backend automation.
2. **Accountants and bookkeepers.** They see clients struggling with data entry and refer me when they need a bridge between two systems.
3. **Direct outreach to operations managers.** I send a short message pointing out one specific manual task I noticed on their website and offer to fix it for a fixed price.

My outreach message follows a template: identify the manual task, explain the automation in one sentence, and list a flat price. I do not offer free audits.

## Pricing Model

I charge a flat build fee plus an optional monthly maintenance fee.

- **Build fee:** $500 to $900 per automation, paid 50% upfront and 50% on delivery.
- **Maintenance:** $50 per month to monitor workflow runs and fix broken connections.

Most clients pay the build fee and skip maintenance. That is fine. The maintenance revenue is what covers the time I spend fixing things when an API changes.

## One Honest Limitation

Automations break. When a vendor changes a webhook format or updates their authentication flow, the workflow stops. I spend roughly 20 percent of my side-hustle time repairing existing integrations instead of building new ones. If you are not comfortable troubleshooting API errors at 9 p.m., this model will frustrate you.

## How to Start

1. Pick one repetitive task you or someone you know does manually at least twice a week.
2. Record every click and copy-paste in a document. If it takes more than fifteen minutes and follows clear rules, it is a candidate
