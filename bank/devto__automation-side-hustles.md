# Automation side hustles

# How I Turned Workflow Automation Into a Steady Side Income

I'm a developer by day. A few evenings a week I build automations for small businesses that have outgrown spreadsheets but can't afford an engineer. It's not glamorous work. It pays reliably. Here's the actual playbook, including the part that almost made me quit.

## What the work actually looks like

Most clients have the same problem in different costumes: data lives in one tool, decisions get made in another, and a human is copying things between them by hand. A real estate agent pasting lead emails into a CRM. A bookkeeper exporting CSVs from Stripe into a spreadsheet every Friday. An agency founder manually pinging Slack when a new deal closes.

The job is to delete that human. Not by writing a full app — by wiring together tools that already exist. The deliverable is a working flow, a short Loom walkthrough, and a one-page doc explaining what breaks and how to fix it.

## The stack I actually use

I keep this deliberately boring. Fancy tools impress other developers; boring tools keep clients happy because they can hire anyone to maintain them later.

- **Make** (formerly Integromat) for most builds. Visual, cheap at low volume, handles branching and error routes well.
- **Zapier** when the client already pays for it and wants everything in one place. I charge a premium for Zapier builds because task costs add up fast.
- **n8n** self-hosted for clients with data-privacy concerns or high volume. More setup, more control.
- **Airtable** as the lightweight database of choice. Clients love the spreadsheet feel.
- **Google Sheets** when Airtable would be overkill or when accounting already lives there.
- **Slack, Gmail, Stripe, Calendly, Typeform, Notion** as the usual endpoints.

I stopped building custom backends for this work. A Node service behind a webhook sounds impressive and earns nothing extra. Clients pay for outcomes, not elegance.

## How I find clients

Cold outreach, not content. I tried writing threads and posting demos for a while. Zero clients. What worked: a list of 200 small businesses in one niche (I picked independent real estate brokerages), a short message, and a Loom showing one specific thing I noticed about their process.

The message was roughly: "I noticed your contact form goes to email and someone on your team probably copies it into the CRM by hand. I automate that kind of thing. Here's a 40-second video of what it would look like. Worth a 15-minute chat?"

Numbers from a typical week: about 30 messages sent, 4-6 replies, 1-2 calls, roughly one paid project every two to three weeks. That ratio held steady once I stopped tweaking the message and just sent more.

I also picked up two clients from Upwork early on, both underpriced, both useful for testimonials. I don't chase Upwork now; the margins are too thin.

## Pricing

- Simple single-trigger flow (form → CRM → Slack): $300-500
- Multi-step with branching, error handling, and a dashboard: $800-1,500
- Monthly retainer for monitoring, small changes, and a guaranteed response time: $100-400/month

The retainer is where this becomes a real side income instead of a series of one-off invoices. I aim for 6-10 retainer clients. Below that, income is lumpy. Above that, maintenance eats the evenings.

I quote fixed prices, never hourly. Clients hate hourly for automation because they can't predict the bill, and I hate hourly because efficient work punishes me.

## A real build, step by step

A property management company had maintenance requests arriving by email, text, and a web form. Someone read each one, typed the details into a spreadsheet, and texted the on-call contractor. Three to four hours a day.

The build:

1. One intake form (Typeform) replaces all three channels. Every request enters the same shape.
2. Make watches the form. On submission it creates a row in Airtable with status "New", tags the unit number, and attaches photos.
3. A router checks the request type. Emergency keywords (water, fire, no heat) ping a different Slack
