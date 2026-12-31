# Automation side hustles

# How I Run Automation Side Hustles Without Quitting My Day Job

I sell small automations to local service businesses. My rule is simple: I only build workflows that move data between tools the client already pays for. I do not build custom software. I connect what already exists.

## What I Actually Automate

The repeatable work falls into three buckets:

1. **Lead intake.** A contact form submission creates a record in Airtable, pings the owner in Slack, and sends an SMS confirmation through Twilio.
2. **Appointment reminders.** Google Calendar events trigger Gmail drafts or text messages 24 hours before a booking.
3. **Invoice follow-up.** When a Stripe payment fails, the automation adds the customer to a Google Sheet and sends a reminder email three days later.

## Tools I Use

- **Make** (formerly Integromat) for the workflow logic
- **Airtable** as a lightweight database
- **Google Sheets** for client-facing dashboards they can edit
- **Gmail** and **Slack** for notifications
- **Twilio** for SMS
- **Stripe** for payment handling

My monthly tool bill is about $130 across all clients. I pass that cost through as a line item or bake it into the monthly retainer.

## A Concrete Example

A landscaping company wanted to stop copying form entries into a spreadsheet by hand. I built a Make scenario that watches their Typeform. When a submission arrives, it:

- Creates an Airtable record with the lead details
- Sends a Slack message to the owner’s phone
- Texts the lead via Twilio: “Thanks for requesting a quote. We’ll be in touch within one business day.”

I charged $500 to build it and $120 per month to keep it running. Build time was six hours spread across two days.

## Pricing and Capacity

I cap my side hustle at three active clients. Each automation takes 5 to 10 hours to build, test, and document. I charge:

- **Setup fee:** $400 to $800 per workflow
- **Maintenance:** $100 to $200 per month per client

Across three clients, I net roughly $1,200 per month after tool costs. That is with about eight to twelve hours of work per month once the systems are live.

## How I Find Clients

I look for businesses with visible contact forms, online booking pages, or manual spreadsheet work. My pitch is not a deck. It is a two-minute Loom video showing their current manual process and a side-by-side recording of the automated version. I send that with a short email and a proposal for one workflow.

I do not use cold calling. I do not run ads. I email owners directly and follow up once after five days.

## Getting Started

If you want to try this, here is the sequence I followed:

1. Pick one task you or someone you know does manually at least twice a week.
2. Record yourself doing it once, talking through each click.
3. Rebuild that same sequence in Make or Zapier using fake data.
4. Find one business that does the same task manually.
5. Send them the video and offer to build the automation for half the fee upfront.

## The Honest Limitation

The trade-off is maintenance. APIs break, spreadsheet columns get renamed, and login credentials expire. I spend roughly 20 percent of my monthly hours fixing broken flows instead of building new ones. If a client changes their software stack, the automation can stop working overnight, and I am the one they call at 9 p.m. to fix it.

I keep the business small on purpose. More clients means more broken connections to manage, and I do not want this side hustle
