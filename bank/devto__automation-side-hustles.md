# Automation side hustles

# Building Repeatable Automation Side Hustles for Small Businesses

I spend about five hours a week maintaining automations I built for three small businesses. Each one started as a single manual task someone was doing by hand: copying form submissions into a spreadsheet, emailing PDF invoices, or moving leads from a website contact form into a CRM.

The side hustle is simple. I find a repetitive digital workflow, rebuild it with no-code tools, and charge a one-time build fee plus a small monthly maintenance retainer. It is not passive income, but it is repeatable, and the barrier to entry is lower than most people expect.

## The stack I use

I keep the toolbox small so I do not spend more time learning software than building solutions.

- **Make.com** (formerly Integromat) for the workflow logic
- **Airtable** as a lightweight database when a spreadsheet is not enough
- **Google Sheets** for simple row-based tracking
- **Gmail** and **Slack** for notifications and outgoing messages
- **Tally** or **Typeform** for client intake forms

Everything connects through webhooks or native modules. I do not write custom code unless a client needs something the visual builder cannot handle, which happens less often than I expected.

## A real workflow example

One client was a local cleaning service. New booking requests arrived through a website form. The owner was manually copying each submission into a Google Sheet, checking availability against a shared calendar, and emailing a confirmation with a payment link.

I built a five-step automation:

1. New Tally submission triggers the scenario.
2. Make searches the Airtable base for open time slots on the requested date.
3. If a slot exists, Make creates a record in Airtable and sends a Gmail confirmation with a Stripe payment link.
4. If no slot exists, Make sends a polite waitlist email instead.
5. A summary post goes to a private Slack channel so the team sees the new job without checking email.

The owner said it saved them roughly four hours per week during peak season. I charged $700 to build it and $75 per month to monitor the scenario and fix breaks.

## How I price these projects

I use two numbers: a build fee and a maintenance fee.

- Build fee: $500 to $1,200 depending on how many apps are involved and whether I need to clean up the client's existing data first.
- Maintenance fee: $50 to $150 per month. This covers checking scenario logs, fixing broken connections when an app updates its API, and making small logic tweaks.

Most of my clients pay the maintenance fee because they do not want to log into Make and debug an error scenario themselves. That recurring piece is what turns a one-off project into a side hustle.

## Finding the first client

I started by looking at businesses I already interacted with—my gym, a local bookkeeper, a friend's landscaping company. I asked one question: what do you copy and paste between two different apps every day?

When they named a task, I recorded a three-minute Loom video showing the manual process and a second video showing how an automation could handle it. I sent both videos with a short email. I did not use a sales deck or a proposal template. The video was the proposal.

After the first client paid, I asked for an introduction to one other business owner. That referral chain has produced every client since.

## The honest limitation

Automations break. A vendor changes an API endpoint, a client renames a column in their spreadsheet, or an email provider flags a template as spam. When that happens, the scenario stops running and I get an alert. I cannot set it and forget it forever. The maintenance retainer exists because someone has to watch the logs, and that someone is usually me.
