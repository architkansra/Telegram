# Automation side hustles

# How I Run Small Automation Side Hustles Without Quitting My Job

I sell small automations to local service businesses. Not AI agents or complex SaaS platforms. Just scripts and no-code workflows that move data from one place to another so a human does not have to copy-paste it manually.

Here is how I pick clients, what I charge, and the stack I use.

## The offer

I look for businesses that already use two digital tools but do not connect them. Common examples:

- A lead form on a website and a Google Sheet where someone manually types in new inquiries.
- An appointment booking tool and an invoicing app where the owner copies payment details by hand.
- An e-commerce platform and a shipping spreadsheet.

My deliverable is usually a single workflow: when X happens in Tool A, create or update Y in Tool B. I charge a flat setup fee between $250 and $600 per workflow, plus $50 to $150 per month for maintenance if the client wants me to monitor it.

## The stack I actually use

I do not build custom software for these clients. I use tools that already exist and charge the client for the time I spend configuring them.

- **Make** or **Zapier** for connecting apps without code. Make is cheaper for high-volume workflows; Zapier is faster to set up for simple two-app integrations.
- **Airtable** or **Google Sheets** as the lightweight database layer.
- **Gumroad** or **Stripe Payment Links** to collect setup fees and monthly retainers.
- **Loom** to record walkthrough videos so clients can see how the automation works without scheduling a call.

## A concrete example

A mobile car-detailing business was taking bookings through Typeform. The owner copied every new submission into Google Calendar, then copied the same customer details into an invoice template in Google Docs.

I built a three-step Make scenario:

1. New Typeform entry triggers the scenario.
2. Make creates a Google Calendar event with the customer name, address, and service type.
3. Make creates a draft invoice in Google Docs using a pre-built template and emails it to the client.

Setup took about four hours. I charged $400 upfront. The owner saves roughly five hours per week on data entry, and I charge $75 per month to make sure the connection does not break.

## One honest limitation

If the client changes their tools—switching from Typeform to a custom booking site, for example—the automation usually breaks and needs rebuilding. I do not sell these as set-it-and-forever-forget-it solutions. I sell them as workflows that need occasional maintenance, and I price the monthly fee accordingly.

## How I find the first client

I do not run ads. I search for local businesses that advertise online, fill out their contact forms, and watch how long it takes to get a reply. If the process looks manual, I send a short email pointing out the exact gap I see and offering a five-minute Loom demo of what a fix could look like. Most say no. One yes is usually enough to cover a month of tool subscriptions.

Start small. Pick one repetitive task, connect two tools, and charge for the time it saves.
