# Automation side hustles

# How I Turned Other People's Repetitive Tasks Into a Side Hustle

I didn't start selling automations. I started by automating my own annoying work — moving CSV exports between a CRM and a spreadsheet, forwarding form submissions, renaming files. Once I realized how much time I was saving, the obvious next step was charging other people for the same fix.

This is the playbook I use to sell automation as a side hustle: what I offer, the stack, how I find clients, what I charge, and the part that still bites me.

## What I Actually Sell

Most clients don't want "automation." They want a specific pain to disappear. So I sell outcomes, not tools:

- "New leads from your website form land in your CRM, get a welcome email, and notify you in Slack — all without copy-paste."
- "Every Monday, a summary of last week's invoices and overdue payments lands in your inbox as a spreadsheet."
- "When a customer cancels, a task is created for the account manager and the billing record is updated."

I scope each project as a single workflow with a clear trigger, a clear output, and a written definition of done. If a client can't describe the trigger and the output in one sentence, I won't build it yet.

## The Stack

I keep the stack boring on purpose. Boring is maintainable.

- **Make.com** (formerly Integromat) for visual workflows. Cheaper per operation than Zapier and easier to debug with its execution history.
- **Zapier** when the client already pays for it and wants to own the account.
- **n8n** (self-hosted) for clients with strict data-residency requirements or high volume.
- **Airtable** as a lightweight database when a client has no real backend.
- **Google Sheets** when Airtable is overkill and the team already lives there.
- **Playwright + Python** for the gaps — sites with no API, legacy portals, anything that requires clicking through a UI.
- **Webhooks and a small VPS** for anything that needs to run on a schedule or receive inbound data.

I avoid chaining more than three tools in one flow. Every hop is a failure point I have to support later.

## Finding Clients

I don't cold-pitch "automation services." I pitch a specific fix to a specific person.

1. I find small businesses with obvious manual processes: real estate agents, bookkeepers, e-commerce shops, agencies, clinics.
2. I look for public signals — job posts asking for "data entry," "admin support," or "CRM management" are basically automation RFPs.
3. I send a short message: one observation about their process, one example of what I'd automate, and an offer to build a proof-of-concept on a single workflow for a fixed price.
4. I run a 30-minute audit call where I map their current process step by step and ask "what happens if this step fails?"

Most deals come from the audit. Once someone watches me trace their process on a whiteboard and spot the failure points, the build sells itself.

## Pricing

I stopped charging hourly early on. Hourly punishes me for getting faster.

- **Single workflow build:** $400–$1,200 depending on number of steps and whether custom code is involved.
- **Audit + first workflow (bundle):** $600–$900. Good entry offer.
- **Retainer for monitoring and small changes:** $50–$200/month per active workflow.
- **Playwright scraping/automation scripts:** $800–$2,500, priced higher because they break more often.

I always quote a fixed price after the audit, with a written scope and a clause that changes to the trigger or output are a new project. That clause has saved me more hours than any tool.

## A Real Example: Lead Routing for a Small Agency

A 12-person marketing agency was copying leads from a Typeform into HubSpot, then posting a Slack message to the account manager. It took one person about 45 minutes a day and leads sometimes sat for hours.

The build:

1. Typeform submission fires a webhook to Make.
2. Make normalizes the fields (phone formatting, name casing) and creates a HubSpot contact with the right owner based on a routing rule stored in a Google Sheet.
3. Make posts a Slack message to the assigned owner's channel with a link to the contact.
4. Make writes a row to a "leads log" sheet with timestamp and owner.
5. If HubSpot returns an error, Make retries twice, then sends me an email with the payload so I can fix it manually.

Total build time: about 6 hours including testing. The client paid $750 plus a $75/month retainer. The person who used to do the copying got those 45 minutes back every day, and the agency stopped losing leads that sat in an inbox overnight.

## The Honest Limitation

Automations rot
