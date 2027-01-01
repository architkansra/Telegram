# Automation side hustles

# Automation Side Hustles: Selling Workflows That Run Without You

I build small automations for local service businesses and sell them as side projects. The first one I sold was a lead-capture workflow for a residential cleaning company. It took me six hours to build, and I charged $600. It still runs without me touching it.

Here is how I do it, what I charge, and where it breaks.

## What I actually sell

I do not sell "AI" or vague digital transformation. I sell specific workflows that move data from one place to another so a business owner stops doing it by hand.

Common deliverables:
- New website form submission creates a row in a spreadsheet, sends a Slack message to the owner, and emails the customer an invoice.
- Completed job in a scheduling app triggers a review request email and adds the client to a monthly newsletter list.
- Supplier price list uploaded to Google Drive updates a product catalog and flags items with price changes above 10 percent.

Each one is a standalone system. I build it once, hand it over, and the client pays a monthly fee to keep it running.

## My stack and what it costs

I use the same tools for almost every project:

- **Make.com** ($9/month for the core plan) to connect apps and run the logic.
- **Airtable** ($20/month) as the lightweight database when a spreadsheet is not enough.
- **Google Sheets** (free) for simple client-facing dashboards.
- **Gmail** and **Slack** for notifications.
- **Stripe** for payment links when the workflow includes invoicing.

Total monthly tooling cost for a basic client setup is usually under $50. I absorb that into my retainer or pass it through at cost.

## A concrete example

A landscaping client wanted to stop copying leads from their website contact form into a spreadsheet and texting them manually.

The workflow I built:

1. Website form submission hits a webhook in Make.
2. Make creates a record in Airtable with the lead name, address, service type, and date.
3. Make sends a Slack message to the owner with the lead details and a link to the Airtable record.
4. Make sends an automated Gmail reply to the customer with a booking calendar link.
5. If the lead is not marked as contacted in Airtable within 24 hours, Make sends a reminder email to the owner.

Build time: four hours. Setup fee: $550. Monthly maintenance: $90.

## How I price it

I use two models depending on the client:

**Project build:** $400 to $1,200 based on complexity. This covers setup, testing, and a one-week handover period.

**Monthly retainer:** $75 to $200 per month. This covers monitoring, fixing broken connections, and minor changes like adding a new field or email template.

Most of my side income comes from the retainers. Five clients at $100 per month is $500 recurring, which covers my time to check the dashboards once a week.

## Finding clients

I look for businesses that still handle intake by email or paper. My usual targets are cleaning services, landscaping, HVAC, pet grooming, and local boutiques.

My outreach is simple: I find their website, fill out their contact form, and see how long it takes to get a response. If it takes more than a day, or if the reply looks manual and disorganized, I send a short email pointing out the gap and offering a demo video of a lead-capture workflow built for their exact form.

I do not run ads. I rely on cold email, referrals, and one case study I can show in a screen recording.

## The honest limitation

Automation is not passive
