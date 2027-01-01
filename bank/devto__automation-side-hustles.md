# Automation side hustles

# How I Run a Small Automation Side Hustle Alongside a Full-Time Job

I build small automations for local service businesses and solo operators. Nothing enterprise-grade. No custom machine learning models. Just moving data from one place to another so a human does not have to copy-paste it manually three times a day.

Here is how it works, what I charge, and where it breaks down.

## The services I actually sell

Most of my revenue comes from three repeatable packages:

**Lead intake to calendar.** A potential customer fills out a website form. The automation creates a calendar event, sends a confirmation text, and adds the lead to a spreadsheet. If the lead does not reply within two days, it sends a follow-up email.

**Invoice chasing.** When a job is marked complete in a spreadsheet, the system generates a PDF invoice, emails it to the client, and logs the payment status. If the invoice is unpaid after seven days, it sends a reminder.

**Order fulfillment for small shops.** A store receives an online order. The automation pulls the shipping address, creates a label in a shipping tool, and emails the customer a tracking number.

I do not build mobile apps. I do not redesign websites. I connect tools that already exist.

## My stack and what it costs

I use the same stack for almost every client:

- **Make** (scenario builder, $9/month base plan)
- **Airtable** (database and client-facing view, free tier works for most small clients)
- **Typeform or Tally** (intake forms, free or low-cost plans)
- **Google Calendar and Gmail** (scheduling and notifications)
- **Twilio** (SMS reminders, pay-as-you-go, usually under $5/month per client)
- **Stripe** (payment links and invoicing)

Total monthly tooling cost per client is usually under $20. I bill the client separately or absorb it into a retainer.

## A real build example

One client runs a small HVAC business. Before we worked together, the office manager took phone calls, wrote details in a notebook, then typed them into a spreadsheet and Google Calendar by hand.

The automation I built:

1. Website visitor submits a Typeform request.
2. Make receives the submission and checks Airtable to see if the customer already exists.
3. If new, Make creates an Airtable record and a Google Calendar event for the next available Tuesday or Thursday.
4. Twilio sends the customer a text: "Your HVAC estimate is scheduled for Tuesday at 10 AM. Reply CANCEL to reschedule."
5. After the technician marks the job complete in Airtable, Make generates a Stripe invoice and emails it.

I charged $900 for the setup and $120 per month for monitoring and minor changes. Build time was about 14 hours spread across two weeks.

## How I find work

I do not run ads. I send cold emails to local businesses—plumbers, cleaning companies, photographers, wedding planners. I look for websites with contact forms and ask if they are still entering leads by hand.

Out of roughly 50 emails, I usually get two replies and one discovery call. From there, about half turn into paying projects.

I also take the occasional Upwork listing for "Zapier expert" or "Make automation," but I treat those as filler, not the main pipeline. Direct outreach pays better because there is no marketplace fee and no bidding war.

## Numbers I track

- Average setup fee: $600 to $1,200
- Average monthly retainer: $100 to $200
- Time to first $1,000 in side income: about six weeks
- Typical build time: 10 to 20 hours per project
- Effective
