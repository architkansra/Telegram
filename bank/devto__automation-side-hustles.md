# Automation side hustles

# Automation Side Hustles: What I Actually Build and Charge For

I sell small business automations on the side. Not courses, not an agency with employees. Just me, a laptop, and a handful of connected tools. Most clients pay me once to build the workflow and a smaller monthly fee to keep it running.

## The services that actually pay

I stick to repeatable, boring problems. The money is in the mundane.

- **Lead enrichment:** A new row appears in a Google Sheet, the automation finds a contact email, adds the lead to a CRM, and pings Slack.
- **Invoice parsing:** A PDF arrives in Gmail, the text gets extracted, line items are pushed to accounting software, and the client gets a confirmation email.
- **Content repurposing:** An RSS feed updates, a summary is generated, and the post goes to LinkedIn and X.
- **Abandoned cart recovery:** A checkout is started but not completed, and after twenty-four hours the customer gets a personalized email with a discount code.

Each of these solves a task someone was doing manually for an hour a week. That hour is what they pay to get back.

## My stack

I do not code everything from scratch. I glue existing tools together.

- **Make.com** or **Zapier** for the workflow logic
- **Airtable** or **Google Sheets** as the lightweight database
- **Gmail** and **SendGrid** for email triggers and delivery
- **Puppeteer** or **Playwright** when I need to scrape a website that has no API
- **Stripe** for invoicing clients

For a typical lead-enrichment build, the flow looks like this:

1. Watch a Google Sheet for new rows.
2. Send the domain name to an email-finder API.
3. Create a record in Airtable if an email is found.
4. Send a Slack message to the sales channel.

I can build that in an afternoon.

## Pricing

I charge a flat build fee plus a monthly maintenance retainer.

- Simple two-step automation: $300 to $600 build, $40 to $80 per month
- Multi-app workflow with scraping: $800 to $1,500 build, $100 to $200 per month
- Custom Python script hosted on a VPS: $1,000+, $100+ per month

The monthly fee covers API cost overruns, broken connections when a third-party changes its interface, and minor tweaks. Without it, I spend my weekends fixing things for free.

## How I find clients

I do not advertise on broad freelance marketplaces anymore. The race to the bottom there is real. Instead, I pick one niche—say, independent insurance agents or landscaping companies—and message twenty owners a week with a specific observation.

Example message: "I noticed your contact form submits to a spreadsheet, but nobody gets alerted when a new lead comes in. I built a version of that for another agent last month. It takes fifteen minutes to set up."

One client out of twenty usually replies. One out of five replies usually hires me.

## A real build I did last month

A client manually copied event registrations from Typeform into Mailchimp, then tagged people based on which event they chose. It took them forty-five minutes every Monday.

I replaced that with:

- Typeform webhook triggers Make.com
- Make.com looks up the event name in an Airtable base
- Make.com adds the subscriber to the correct Mailchimp audience with the correct tag
- Make.com sends a Slack notification to the client

Build time: three hours. Fee: $550. Retainer: $60 per month.

## The honest limitation

This is
