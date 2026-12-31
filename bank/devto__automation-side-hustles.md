# Automation side hustles

# I Sell Small Automations to Local Businesses: My Side Hustle Setup

The first automation I sold cost me four hours to build and earned me $600. A local HVAC company was manually copying new service requests from a website contact form into a spreadsheet, then texting the on-call technician. I connected the form to their spreadsheet, added a Slack alert, and sent an auto-reply to the customer. That was the entire product.

I now run this as a side hustle alongside a full-time job. I build small integrations for businesses that already use software but have not connected it. The work is repetitive enough to systematize, specific enough that clients will pay, and small enough that I can finish most projects in a weekend.

## What I actually sell

I do not sell custom software. I sell "glue" between tools a business already pays for. Common stacks I work with:

- **Make.com** (formerly Integromat) as the workflow engine
- **Airtable** or **Google Sheets** as the database
- **Gmail** or **Outlook** for email triggers
- **Twilio** for SMS notifications
- **Typeform** or **Gravity Forms** for intake
- Occasionally a **Python script** on a $5-per-month DigitalOcean droplet for scraping or file manipulation

A typical project looks like this: a landscaping company receives job inquiries through a website form. Right now, someone checks the inbox, copies the address into a spreadsheet, and texts the crew lead. I replace that manual chain with a Make scenario that watches the form, adds a row to Airtable, sends an SMS through Twilio, and emails the customer a confirmation. Total build time is usually eight to twelve hours.

## Pricing and numbers

I charge two ways:

- **Build fee:** $500 to $1,200 depending on the number of steps and apps involved.
- **Maintenance fee:** $100 to $200 per month to monitor the automation, fix broken connections, and make small changes.

With three active clients, I bring in roughly $450 to $600 in recurring monthly revenue plus occasional build fees. That is enough to cover my tool subscriptions and a few car payments, without touching my primary salary.

I do not use Upwork or Fiverr. I find clients by searching for local businesses in specific niches—roofing, cleaning, property management—and checking whether they use a form tool and a spreadsheet. If they do, I send a short email pointing out the manual step I spotted on their website and offering a five-minute Loom video showing how it could run itself. That video usually does the selling.

## A typical build, step by step

1. **Record the manual process.** I ask the client to show me exactly what they do when a new lead arrives. I write down every click, copy-paste, and message.
2. **Map the tools.** I list every app in the chain and check if it has an API or a Make module. If an app does not integrate, I walk away or quote a custom script.
3. **Build in a test environment.** I create a duplicate Airtable base and a separate Make scenario so I do not break live data.
4. **Add error handling.** Every Make scenario gets a route for failures. If Twilio cannot send a text, the scenario logs the error to a Google Sheet and emails me instead of silently dying.
5. **Hand over with documentation.** I record a five-minute screen walkthrough and write a one-page guide explaining who to contact if something stops working.

## The honest limitation

This is not passive income. APIs change. A client will add a new required field to their contact form and forget to tell me. A spreadsheet column will get deleted, and the automation will throw an error at
