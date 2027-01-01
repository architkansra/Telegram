# Automation side hustles

# How I Run an Automation Side Hustle

I sell small automations to solo business owners. Not full software products. Just connectors between tools they already use. The first one I sold cost me six hours and earned $250. It moved new Typeform entries into a Google Sheet, then pinged the owner in Slack. That was three years ago, and I still charge for variations of that same workflow.

## What I actually build

Most of my revenue comes from four repeatable patterns:

1. **Lead intake:** Form submission to CRM or spreadsheet, plus instant Slack or email notification.
2. **Invoice follow-up:** When a Stripe payment fails, automatically email the client and add a task to Trello.
3. **Content reposting:** When a new row appears in Airtable, post the text and image to Twitter, LinkedIn, and a Telegram channel.
4. **Inventory alerts:** When stock drops below a threshold in Google Sheets, email the supplier and log the request.

My stack is deliberately boring: Make (formerly Integromat), Zapier for simple two-step zaps, Airtable as a lightweight database, Google Sheets for client-facing logs, and Gmail or Slack for notifications. I rarely write custom code unless a client needs something the no-code tools cannot handle, such as parsing messy PDFs with Python.

## Pricing and scope

I charge flat fees for builds and monthly retainers for maintenance. A typical project breaks down like this:

- **Build fee:** $350 to $700, depending on the number of steps and apps involved.
- **Maintenance:** $60 to $150 per month to monitor error logs, update credentials, and fix broken connections when an API changes.
- **Rush fee:** 50 percent extra if the client needs it delivered in under 48 hours.

One client pays me $420 upfront plus $90 monthly for a workflow that takes new website contact form entries, checks them against a blocklist in Airtable, creates a contact in their CRM, and assigns a follow-up task to their virtual assistant. The entire automation runs on Make’s free tier plus a $9 Airtable plan. My monthly cost to host it is effectively zero.

## How I find work

I do not run ads. I message owners in niche communities where manual copy-pasting is obvious: Etsy seller forums, real estate Slack groups, and indie hacker Discord servers. I look for people complaining about spending hours moving data between two apps. I send a short message with a specific observation, not a generic pitch.

Example outreach: “I noticed you manually copy order details from your shop dashboard into a spreadsheet every morning. I built a tool that does that for a similar shop and saves them about five hours a week. Happy to show you a recording.”

I usually contact ten owners per week. One or two reply. One in four of those becomes a paying client. The conversion rate is low, but the lifetime value of a maintenance client makes the outreach worth it.

## A typical build process

1. **Record the manual process.** I ask the client to record a five-minute Loom video showing exactly what they do, click by click.
2. **Map the steps.** I list every trigger, action, and decision point in a spreadsheet before touching any tool.
3. **Build in Make first.** It handles complex logic and error routing better than Zapier for multi-step workflows, and the operation pricing is predictable.
4. **Document with screenshots.** I record a short walkthrough video for the client so they can hand it to an assistant if they hire one later.
5. **Set up monitoring.** I configure Make’s error notifications to email me if a scenario fails, so I catch issues before the client does.

## The honest limitation

Automation is not passive income.
