# Automation side hustles

# How I Run a Small Automation Side Hustle

I started building small automations for local businesses after I got tired of manually copying data between spreadsheets. I do not run an agency. I have one laptop, a few paid tool accounts, and a handful of repeat clients who pay me to keep their data moving without human intervention.

## The work I actually take on

Most of my revenue comes from four repeatable patterns:

- **Form to CRM:** Website contact forms create records in a customer relationship manager and send a Slack alert to the owner.
- **Invoice extraction:** PDF invoices from vendors get parsed, matched to purchase orders, and pushed into accounting software.
- **Inventory sync:** Product stock levels flow between an online store and a central database so overselling does not happen.
- **Weekly reports:** Data from advertising platforms and website analytics assemble into a single email digest every Monday morning.

I avoid custom mobile app work and anything that requires handling sensitive healthcare or financial compliance unless the client already has the legal framework in place.

## My stack

- **Make:** My primary automation platform. I use it for multi-step scenarios with filters, routers, and error handling.
- **Zapier:** Reserved for simple one-to-one connections that a client might want to edit themselves later.
- **Airtable:** Acts as a lightweight database and sometimes as a client-facing portal where they can view logs.
- **Python with BeautifulSoup:** Used when I need to scrape public websites that have no API.
- **Gmail API and Microsoft Graph:** For parsing inbound emails and attachments.
- **Stripe:** For invoicing clients and collecting monthly maintenance fees.

## Pricing structure

I charge two ways:

- **Build fee:** $300 to $800 per automation, depending on the number of steps and whether custom code is required.
- **Maintenance:** $50 to $150 per month per active workflow. This covers monitoring, fixing broken connections, and minor adjustments.
- **Emergency fix:** $75 per hour if something breaks during business hours and the client needs it restored quickly.

A typical client starts with one build and one maintenance plan. If the automation saves them five hours a week, the math usually works for both of us.

## A concrete build example

A small e-commerce store needed orders from their website to reach their fulfillment center and their accounting software without manual entry.

1. The store sends order data to a webhook.
2. A Make scenario receives the JSON payload.
3. The scenario creates a row in Airtable with customer and item details.
4. It sends an email to the fulfillment center with the shipping address and SKUs.
5. It creates an invoice in QuickBooks using the order total.
6. It posts a summary message to a Slack channel.

Build time: about six hours.  
Build fee: $600.  
Monthly maintenance: $75.

## How I find clients

I look for businesses using at least three disconnected tools. Accountants and bookkeepers are good referral sources because they see the manual data entry their clients are doing. I also send short, specific emails to shops that list multiple software logos on their website. I keep the first conversation free and scoped to one problem.

## The honest limitation

Automation is not passive
