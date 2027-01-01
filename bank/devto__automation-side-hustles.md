# Automation side hustles

# I Sell Lead-Enrichment Automations to Local Service Businesses

The first automation I sold was for a residential painting company. They were manually copying contact form submissions from their website into a spreadsheet, then searching each email address on LinkedIn to guess the homeowner's budget. It took them about twenty minutes per lead. I built a system that does the same work in under thirty seconds, and they pay me a monthly fee to keep it running.

Here is the exact stack I use and how I price it.

## The offer

I sell "lead enrichment" to local service businesses: painters, HVAC companies, cleaners, and landscapers. When a potential customer fills out a contact form, the automation looks up the email domain, pulls company details, and drops everything into a spreadsheet the business owner already uses. The owner sees who submitted the form, what kind of company they work for, and whether they are likely to be a large or small job—without opening a new tab.

## The tools

- **Tally** or **Typeform** for the website contact form
- **Make** (formerly Integromat) as the automation engine
- **Hunter.io** for domain and company enrichment
- **Google Sheets** as the database
- **Gmail** for instant notification to the business owner

All of these have free tiers that work for low-volume lead flow. I only upgrade when a client outgrows the limits.

## How I build it

1. I create a Tally form with fields for name, email, phone, service type, and message.
2. I connect Tally to Make using the webhook module so every submission triggers a scenario.
3. I add the Hunter.io "Domain Search" module using the email address from the form. It returns the company name, industry, size, and estimated revenue.
4. I add a Google Sheets module that appends a new row with the lead details and the enrichment data.
5. I add a Gmail module that sends the business owner a one-line alert: "New lead from [email] at [company]."
6. I test it with five fake submissions, then hand over a screen recording showing exactly where the data lands.

A build takes me four to six hours, including debugging.

## Pricing

I charge $350 as a one-time setup fee and $75 per month for maintenance. The maintenance covers Make operations, handling API changes, and fixing broken connections if the client edits their form. At that price, one new job per month usually pays for the service for a residential contractor.

## How I get clients

I do not cold-email a generic list. I find a business with a public contact form, record a two-minute Loom video showing their form and what happens after someone submits it, then send the video with a short note explaining what is missing. I offer to build a free demo using one of their past submissions so they can see the output before paying.

## The limitation

The enrichment only works when the lead uses a business email address. If a homeowner submits the form from a Gmail or Yahoo account, Hunter.io returns almost nothing, and the spreadsheet row stays mostly empty. For B2C businesses with mostly personal email leads, the value is lower, and I tell clients that upfront instead of overselling it.

Automation side hustles work best when you sell the outcome—fewer hours spent copying data—not the tool itself. The tools change, but businesses will always pay to stop doing manual data entry.
