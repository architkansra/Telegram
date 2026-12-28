# Automation side hustles

# I Run a Small Automation Side Hustle—Here's What Actually Pays

The first automation I sold was a two-step workflow that copied new form submissions into a spreadsheet and sent a confirmation email. I charged $250. It took me four hours to build and test. That was the moment I realized people will pay to stop doing the same manual task twice a day.

I run this as a side hustle, not a full agency. I keep the client list small—usually four to six active retainers at a time—and I only take on work that follows a repeatable pattern. Here is how it works, what I charge, and where it falls short.

## The services that actually sell

I do not sell "AI transformation" or "digital workflow optimization." I sell boring backend glue. The requests that pay consistently are:

- Lead intake: form submission to CRM, Slack alert, and auto-reply email.
- Invoice matching: payment processor webhook to accounting spreadsheet, with exception emails for mismatches.
- Content distribution: new blog post or RSS item to social scheduling tool and email newsletter draft.
- Appointment follow-up: calendar booking to client onboarding folder and reminder sequence.

Most of these are internal processes the client already does by hand. They know the steps. They just do not want to do them anymore.

## My stack

I stick to tools with public APIs and stable pricing models:

- **Make.com** (formerly Integromat) as the main orchestration layer. It handles branching logic, filters, and error handling without writing much custom code.
- **Google Sheets** as a lightweight database for small clients.
- **Airtable** when the client needs relational data and views.
- **Gmail API** and **Slack API** for notifications.
- **Stripe** webhooks for payment-related flows.
- **Typeform** or **Tally** for intake forms.
- **Python** with **Playwright** for the occasional scrape or browser-based task that has no API.

I avoid building on top of platforms that change their terms every quarter or charge unpredictable per-task fees. Predictable costs make it easier to quote a monthly retainer.

## A concrete example

One client runs a home cleaning business. New booking requests came through a website form. The owner manually copied the details into a spreadsheet, texted the cleaner, and emailed the customer.

I built this flow:

1. Form submission hits a webhook in Make.
2. Make creates a row in Google Sheets with customer name, address, date, and service type.
3. Make sends a Slack message to the owner’s channel with the job details.
4. Make sends a templated Gmail to the customer confirming the booking.
5. If the form is missing a phone number, Make routes the record to a "needs review" tab in the sheet and emails the owner.

Setup fee: $500. Monthly maintenance: $120. The owner said it saved them about six hours per week.

I quote setup as a flat project price and maintenance as a monthly retainer. My typical range is $300 to $800 for setup and $100 to $300 per month for upkeep, depending on how many operations run each month and how many apps are involved.

## How I price and scope

Before I quote anything, I ask for a screen recording of the client doing the task manually. I watch it, map the steps in a notebook, and count how many times per week they repeat it.

If a task takes 30 minutes and happens ten times a week, that is five hours of labor. At the client’s effective hourly rate, that is real money. I price the automation below the annual cost of that labor so the decision is easy.

I also set a hard boundary: I build the automation, document it, and hand over
