# Automation side hustles

# How I Sell Small Automations as a Side Service

I build small automations for local businesses and charge a flat setup fee plus a monthly maintenance retainer. It is not passive income, but it is repeatable work that fits around a full-time job.

Here is how I structure it, what I charge, and where it breaks down.

## The service I sell

Most small businesses have repetitive data movement they do by hand. A common example is handling website inquiries.

Without automation, the flow looks like this:
1. Customer submits a contact form.
2. Owner checks the form platform.
3. Owner copies the name and email into a spreadsheet.
4. Owner sends a Gmail reply thanking the customer.
5. Owner adds a task to a to-do list to follow up in three days.

I replace steps 2 through 5 with a scenario that runs automatically. The customer gets an immediate reply, the lead lands in a spreadsheet, and the owner gets a Slack notification. The business owner stops doing copy-paste work, and I get paid to keep the connection running.

## My stack

I use the same four tools for almost every client:

- **Make** (formerly Integromat) as the workflow engine
- **Google Sheets** as the lightweight database
- **Gmail** for outbound email
- **Slack** for internal alerts

For the intake form, I use **Tally** or **Typeform** depending on what the client already has. If they need a simple customer list, I use **Airtable** instead of Sheets. I avoid building custom software because I want to be able to hand the scenario to the client or another freelancer if I ever stop maintaining it.

## Pricing numbers

I charge two fees:

- Setup fee: $350 per automation
- Maintenance retainer: $50 per month

The setup covers discovery, building, testing, and one round of revisions. The retainer covers monitoring, fixing broken connections when an API changes, and minor adjustments like adding a new spreadsheet column.

If I build four automations in a month, that is $1,400 upfront plus $200 recurring. The recurring portion grows over time, while the setup work stays front-loaded.

## How I find clients

I do not run ads. I search for local service businesses—contractors, cleaning companies, tutoring centers, boutiques—that have a website contact form but no obvious CRM. I send a short email pointing out the manual step I noticed and offering a five-minute Loom video showing what the automated version looks like.

Here is the core of my outreach:

> I filled out your contact form and noticed you probably copy those submissions into a spreadsheet by hand. I built a quick example that sends the lead straight to Google Sheets and Gmails the customer automatically. Here is a two-minute video of it running. If you want, I can set it up for your account.

I attach the video link. Most replies ask for pricing. I send the $350 plus $50 structure and schedule a call to map the fields.

## Build walkthrough: new form lead to spreadsheet and email

This is the exact sequence I use for a basic lead capture:

1. Create a Google Sheet with columns: Timestamp, Name, Email, Message, Status.
2. In Make, add a Tally module: Watch new submissions.
3. Add a Google Sheets module: Add a row. Map Name, Email, and Message from the Tally output to the sheet columns.
4. Add a Gmail module: Send an email. Use the submitter's email address, a subject line like "Thanks for reaching out," and a body that references their message.
5. Add a Slack module: Post a message to a private channel with the lead details.
6. Turn the scenario on and test it with a fake
