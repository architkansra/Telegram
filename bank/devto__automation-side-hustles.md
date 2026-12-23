# Automation side hustles

# How I Run a Small Automation Side Hustle

I started building small automations for local businesses after I got tired of manually copying data between spreadsheets. I don't run an agency. I take one client at a time, usually for a few hundred dollars per project, and I build the thing that stops them from doing the same copy-paste loop every morning.

## What I sell

The offer is simple: I connect two tools so information stops moving by hand. Common examples are form submissions going into a CRM, invoices flowing into accounting software, or lead sheets triggering email sequences. I don't build custom software. I glue existing apps together.

## My stack

I use Make.com for most workflows because it handles complex logic cheaper than Zapier. For databases I use Airtable or Google Sheets. Email goes through Gmail or Outlook. When a client uses a tool with no API, I write a small Python script with BeautifulSoup to scrape what I need and push it into Make via webhook.

My monthly tool bill runs about $40 to $90 depending on how many operations the scenarios use. That comes out of project revenue before I pay myself.

## How I find work

I stopped using freelance marketplaces. Instead, I look for businesses where I can see manual data entry happening—property managers, small e-commerce shops, independent consultants. I record a three-minute Loom video showing their current manual process, then a second recording of the same process running automatically. I send that with a short note: "I built this for your exact setup. It takes ten minutes a week instead of ten hours."

## The build process

1. **Audit.** I watch the client work for 30 minutes and find the copy-paste loop. I write down every app they touch and every manual step.
2. **Prototype.** I build the scenario in Make with dummy data. This usually takes two to four hours. If it takes longer, the scope is too big for a side project.
3. **Quote.** I charge a flat fee between $300 and $800 based on the number of apps and steps. I also offer optional monthly monitoring for $50 to $150 if they want me to watch for broken connections.
4. **Handoff.** I jump on a screen share, run the automation live with their data, document the scenario, and transfer admin access.

## A real example

A property management company was manually entering maintenance requests from a website form into a Google Sheet, then emailing vendors one by one. I built a Make scenario: form submission creates an Airtable record, sends a Slack alert to the owner, and emails the assigned vendor. Total build time was about six hours. I charged $600 setup plus $75 per month for error monitoring and scenario tweaks.

## The money

I average two to three projects per month. Net income lands around $1,200 to $1,800 after subscriptions. It won't replace a salary, but it covers my hosting and then some.

## The honest limitation

Automations break when a vendor changes their API or when a client adds a new field without telling me. I spend roughly one hour per month fixing broken scenarios for existing clients, and that unpaid maintenance eats into the hourly rate I originally quoted.
