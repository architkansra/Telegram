# Automation side hustles

# I Sell Small Business Automations for $500 to $2,000 Each

The first automation I sold cost me ninety minutes to build and earned me four hundred dollars. A local landscaping company needed its website contact form to do more than send an email that might get buried. I connected the form to a Google Sheet, sent a Slack notification to the owner, and triggered an automatic Gmail reply to the customer. They paid me upfront, and I have been doing variations of that same work ever since.

Here is how I run the side hustle, what I charge, and where it breaks down.

## What I actually build

I do not build enterprise workflows. I build small, repetitive fixes for service businesses: landscapers, cleaning companies, tutoring centers, and boutique marketing agencies. The most common requests fall into three patterns.

First, lead capture. A website form or Facebook Lead Ad goes into Airtable or Google Sheets, then a Slack message hits the owner's phone, and an auto-responder email goes to the lead. I usually add a second step that creates a calendar event if the lead fills out a phone number.

Second, invoice chasing. When a row in a Google Sheet is marked "unpaid" and the date is past due, the system sends a polite Gmail reminder to the client and CCs the business owner. If the invoice stays unpaid after seven days, it sends a firmer second notice.

Third, appointment confirmation. A booking comes in through Calendly or Typeform, the system logs it in Airtable, sends a confirmation SMS via Twilio, and emails a PDF intake form to the client.

## My stack

I keep the tool list short. More tools mean more things to break.

- **Make.com** (formerly Integromat) for the heavy lifting. It handles multi-step logic better than Zapier for my use cases, and the free tier is enough to test ideas before a client pays.
- **Zapier** only when a client already pays for it and refuses to switch.
- **Airtable** as a lightweight database when the client needs to view and edit records.
- **Google Sheets** when the client already lives in spreadsheets and wants to see the data there.
- **Gmail** and **Slack** for notifications.
- **Twilio** for SMS, though I only use it if the client specifically wants text messages. Email is free and usually enough.

I do not write custom Python or Node.js scripts for client work unless there is no other option. Maintaining custom code for someone else's business is a good way to turn a side hustle into a second full-time job.

## A concrete example

A cleaning company came to me because they were losing leads. Their website form emailed the owner, but the owner checked email once a day, and by then the leads had called someone else.

Here is the exact flow I built:

1. Website form submission via Make webhook.
2. Create record in Airtable with name, email, service type, and timestamp.
3. Send Slack message to a private channel: "New lead: [name] wants [service]."
4. Send Gmail auto-reply: "Thanks for reaching out. We usually respond within four business hours. Here is our price sheet."
5. If the Airtable record is not marked "contacted" within twenty-four hours, send a second Slack reminder to the owner.

I charged eight hundred dollars to build it and one hundred dollars per month to monitor it and fix anything that breaks. The client paid because they said they recovered the cost in one new job.

## Pricing and packaging

I sell two things: a build fee and a maintenance fee.

- Simple one-app-to-one-app automation: $500 flat build, $50 per month maintenance.
- Multi-step workflow with conditions
