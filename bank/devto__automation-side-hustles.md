# Automation side hustles

# How I Run Automation Side Hustles Without Quitting My Day Job

I started charging for small automations after I built a script that moved form submissions from a client’s website into their accounting software. The first job paid $150 and took me three hours. That was the proof I needed.

Since then, I have sold repeatable automation work to small e-commerce stores, real estate teams, and solo consultants. None of it required venture capital, a full-time team, or quitting my primary job. Here is how the work actually functions.

## What I build

Most clients do not want a custom software product. They want a boring data-movement problem solved so they can stop copying and pasting between two websites.

The automations I sell most often fall into these categories:

- **Lead routing**: When someone submits a contact form, create a row in a spreadsheet, send a Slack message to the sales owner, and log a task in a CRM.
- **Invoice parsing**: Watch a Gmail inbox for PDF attachments, extract line items, and push them into QuickBooks or Xero.
- **Content cross-posting**: Take an RSS feed or Airtable record and publish variations to LinkedIn, X, and a blog without manual rewriting.
- **Order sync**: Pull new Shopify orders into Google Sheets, flag high-value ones, and notify a fulfillment team via SMS.
- **Abandoned cart recovery**: Query a store API for incomplete checkouts and trigger personalized email sequences through a transactional provider.

## My stack

I keep the toolbox small. Changing tools every quarter kills profitability.

- **Make.com** or **Zapier** for glue logic between SaaS apps.
- **Airtable** as a lightweight database when the client does not have one.
- **Google Apps Script** for sheet-based workflows that live inside a client’s existing Drive.
- **Python** with **FastAPI** and **PostgreSQL** when the logic is too complex for no-code builders.
- **AWS Lambda** or **Google Cloud Functions** for scheduled scripts that run without a server.
- **Stripe API**, **Gmail API**, and **Shopify Admin API** for the actual data endpoints.

I rarely build mobile apps or front-end dashboards. The client usually already has an interface. My job is the invisible pipe between interfaces.

## How I price it

I use two models depending on the client’s risk tolerance.

**Flat project fee**: $200 to $2,000. Simple form-to-spreadsheet automations land at the low end. Multi-app syncs with error handling and documentation land at the high end. I quote after a discovery call, not by the hour.

**Monthly maintenance**: $50 to $300 per automation. This covers API token refreshes, broken connections, and minor logic tweaks. About one-third of my clients sign up for this; the rest pay once and only call me when something breaks.

If a client insists on hourly, I charge $75 to $125 per hour with a two-hour minimum. I prefer flat fees because I get faster as I reuse patterns, and hourly pricing penalizes efficiency.

## Where clients come from

I do not run ads. My pipeline comes from four sources:

1. **Niche job boards**: I search for posts mentioning Zapier, Make, Airtable, or API integration. Many are from small businesses that know they need help but do not know how to describe it.
2. **Direct outreach**: I look at Shopify stores or real estate agency websites, find a manual process on their contact page, and send a short Loom video showing a 30-second automation that fixes it.
3. **Referrals**: One happy client usually knows three other owners with the same spreadsheet problem.
4. **Previous employers**: Former coworkers sometimes have side projects that need backend glue. I treat these
