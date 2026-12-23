# Automation side hustles

# How I Built an Automation Side Hustle Charging $500 per Workflow

I sell small, boring automations to small businesses. Nothing flashy. A lead form that lands in a CRM, a Slack ping when a high-value order ships, an invoice reminder that actually sends. I charge between $300 and $800 per workflow, and a good month is around fifteen of them. Here is exactly how I got there, what I use, and where it breaks.

## What I Actually Sell

I do not sell "AI." I sell fewer clicks.

Most of my clients are plumbers, boutique agencies, and online stores with three to twenty employees. They have Zapier or Make accounts they never finished setting up, and they have one person doing data entry by hand. My job is to find the single repeated task that wastes that person's afternoon and remove it.

Typical deliverables:

- New Shopify order → tagged in HubSpot + Slack message to fulfillment channel
- Webflow form submission → Google Sheet row + Calendly invite + confirmation email
- Stripe payment → Xero invoice + PDF emailed to client
- Missed call → SMS follow-up with a booking link

Each one takes me two to six hours. I quote flat fees, not hourly, because clients hate hourly for things that "should be simple."

## The Stack

I keep the tooling deliberately boring so I can debug at 11 PM.

- **Make (formerly Integromat)** for anything with branching logic or more than five steps. Visual, and the error handling is better than Zapier's for complex paths.
- **Zapier** when the client already pays for it and the workflow is linear. I will not ask a client to migrate tools for a $400 job.
- **n8n** (self-hosted on a $6 DigitalOcean droplet) for clients who care about data residency or who want to own the workflow outright. I export the JSON and hand it over.
- **Google Sheets** as the "database" for anything under 5,000 rows. I know. It works. I add a column called `_last_updated` and treat it like a table.
- **Airtable** when the client needs a UI their team can actually edit.
- **Calendly, Stripe, HubSpot, Xero, Slack** — the usual suspects.

I keep a personal library of about forty workflow templates exported as JSON. When a client describes their problem, I usually start from one of those and modify it. That is where the margin comes from.

## Finding Clients

I do not run ads. I do three things.

1. **I post teardowns.** Short posts showing a real workflow with the trigger, the steps, and the time saved. No client names. Something like "This client was copying 40 Shopify orders into Xero by hand every week. Forty-five minutes of Make later, it runs itself." People who have that exact problem DM me.

2. **I hang out where operators complain.** Small business Facebook groups, agency owner Discords, ecommerce forums. I search for "manual," "copy paste," "every time," "forgot to." When someone describes a broken process, I reply with a two-sentence description of how I would fix it and a link to book fifteen minutes. Conversion on those conversations is high because I am responding to a specific pain, not pitching.

3. **Referrals from accountants and bookkeepers.** This one took me a year to figure out. Bookkeepers see every broken process a business has because they reconcile the mess. I offer them 15% of any project that comes from their referral. I have three bookkeepers who send me work steadily.

Cold outreach barely works for me. The problem is that the person who feels the pain is rarely the person with the budget, and explaining an automation in an email does not land the same as watching someone fix your exact spreadsheet.

## Pricing and Scope

I learned this the hard way: always scope a discovery call before quoting.

My process:

- Fifteen-minute call. I ask them to share their screen and walk me through the task as they do it today. I count the steps and the number of systems involved.
- I quote a flat fee based on systems touched: one system to one system is $300, two to three systems is $500, four or more is $800 plus.
- I include thirty days of fixes for free. After that, support is $75 per month or $150 per incident.
- I do not include "optimization" or "strategy." If they want me to rethink their whole process, that is a separate engagement I price at $1,500 and up.

I turn down about a third of inquiries. If the task takes a human five minutes a week, I tell them it is not worth automating and suggest a template or a checklist. Clients respect that, and several of them come back later with a bigger problem.

## A Real Example, Start to Finish

A client had a Typeform that collected project inquiries. Each submission needed to: create a HubSpot contact, create a deal in a specific pipeline stage, drop a row in a Google Sheet the project manager used, and send a personalized email from the founder's Gmail with a Calendly link.

Steps I took:

1. Trigger: Typeform "New Entry."
2. Filter: only proceed if the "budget" field was not "under $5k." Anything under that went to a nurture sequence instead.
3. Action: HubSpot "Create or Update Contact" using email as the unique key.
4. Action: HubSpot "Create Deal" linked to that contact, stage "New Inquiry."
5. Action: Google Sheets "Add Row" with six mapped columns.
6. Action: Gmail "Send Email" using a template I wrote with the founder, with the Calendly link injected.
7. Error handler: on failure of any step, append to a "failures" sheet and send me a Slack DM.

I tested with five real submissions, including one with a weird unicode character in the name that broke the sheet mapping. Fixed that. Handed over a one-page doc with screenshots. Total time:
