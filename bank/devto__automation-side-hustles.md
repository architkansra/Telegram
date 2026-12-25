# Automation side hustles

# I Sell Small Automations to Local Businesses

The first automation I sold was a two-step workflow that copied new website form submissions into a Google Sheet and sent a Slack alert to the owner. I charged $450 for the build and $90 per month to keep it running. It took me about five hours to set up, test, and hand over. That single client paid for my first month of tool subscriptions, and the logic I built for them became a template I reused for the next four clients.

I run this as a side hustle. I do not build custom software, and I do not hire developers. I connect tools that small businesses already pay for so their owners stop doing manual data entry between them.

## What I actually sell

Most small businesses have at least one process that looks like this: an employee opens an email, copies a customer's name and phone number, pastes it into a spreadsheet, then sends a follow-up text or email by hand. I find that process and replace it with an automation.

Common builds I have delivered:

- New Typeform submission creates a row in Airtable, adds a tag in Mailchimp, and sends a confirmation text through Twilio.
- Calendly booking creates a Google Calendar event, creates a folder in Google Drive, and notifies the team in Slack.
- Stripe payment failure adds the customer to a Google Sheet and triggers a Gmail reminder sequence.
- New lead in Facebook Lead Ads gets added to a CRM and assigned to a salesperson via round-robin logic.

I do not promise artificial intelligence or machine learning. I promise that when event A happens in Tool B, event C happens in Tool D without anyone touching it.

## Tools I use

I keep my stack small so I do not spend more time learning software than building for clients.

- **Make.com** or **Zapier** for the workflow logic. I prefer Make for multi-step scenarios because the visual builder makes it easier to show a client exactly where data moves.
- **Airtable** or **Google Sheets** as lightweight databases when the client needs something more structured than an email inbox.
- **Gmail** and **Google Calendar** for triggers and notifications.
- **Typeform** or **Jotform** for client intake forms.
- **Twilio** for SMS when texting is part of the flow.
- **Loom** for handover videos. I record myself walking the client through the scenario so they can see how to fix a broken connection themselves.

My monthly tool cost stays under $100 across all client accounts because most of these platforms charge per operation or per seat, and small businesses do not generate high volume.

## How I price and scope a build

I separate the setup fee from the maintenance fee.

Setup fee: $300 to $800, depending on how many apps are involved and whether I need to write custom JavaScript inside Make. A simple two-app zap falls at the bottom; a four-app scenario with conditional logic falls at the top.

Maintenance fee: $50 to $150 per month. This covers monitoring, fixing broken connections when a client changes a password, and minor adjustments. I bill this on the first of the month. If I have ten maintenance clients at $90 each, that is $900 recurring before I build anything new.

I scope strictly. One automation, one trigger, one outcome. If the client wants three different workflows, that is three separate projects. Scope creep turns a five-hour build into a twenty-hour support nightmare.

## A concrete build example

Here is the exact process I followed for a local landscaping company that wanted to stop manually entering leads.

1. **Interview.** I asked the owner to show me exactly what happens when a new customer fills out their contact form. He opened his email, copied the name and address,
