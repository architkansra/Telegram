# Automation side hustles

# How I Run an Automation Side Hustle

I built my first paid automation because I was tired of copying form submissions from Typeform into a client's Google Sheet by hand. The client paid me $350 to connect the two apps, and it took me about four hours to build and test. That was the moment I realized people will pay to remove repetitive work.

## What I actually sell

I do not sell "AI" or "digital transformation." I sell one thing: a workflow that used to require manual copying and pasting now runs without anyone touching it.

Common automations I build:

- New Typeform submission creates a row in Airtable, sends a Slack message to the team, and adds the lead to a Mailchimp audience.
- Shopify order creates an invoice in QuickBooks, then notifies the fulfillment team in Slack.
- Gmail attachment gets saved to a specific Google Drive folder, then logged in a spreadsheet.

The client rarely cares how it works. They care that a task they used to do at 9 p.m. now happens while they sleep.

## My stack

I stick to tools with public APIs and visual builders so I do not have to write custom code for every client.

- **Make** (formerly Integromat) for the workflow logic. It handles branching, filters, and error handling better than Zapier for complex scenarios.
- **Zapier** for simple two-app connections when speed matters more than flexibility.
- **Airtable** as a lightweight database when the client does not have one.
- **Google Sheets** when the client wants to see and edit the data themselves.
- **Gmail, Slack, Typeform, Webflow, Shopify, Stripe** as the apps being connected.

I keep a library of templates so I am not rebuilding the same logic from scratch every time.

## Pricing and numbers

I charge in two parts:

1. **Build fee:** $400 to $900, depending on how many apps are involved and how many decision points exist in the workflow.
2. **Maintenance retainer:** $100 to $250 per month. I monitor the automation, fix broken connections, and make small changes.

A typical client saves five to ten hours per week. At their hourly rate, the automation pays for itself in the first month.

## A typical project, step by step

1. **Discovery call.** I ask the client to show me exactly what they do, click by click. I record the screen.
2. **Process map.** I write down every trigger and action. If a human has to make a judgment call, that step stays manual unless the rules are clear.
3. **Build in Make.** I connect the apps, map the data fields, and add filters so bad data does not break the flow.
4. **Test with fake data.** I run ten test records through the scenario before turning it on for real.
5. **Handoff.** I give the client a short video showing how to check the run history and what to do if an error appears.
6. **Retainer.** I check the automation once a week for the first month, then monthly after that.

## The honest limitation

Automation is not set-and-forget. Apps change their APIs, clients add fields without telling me, and authentication tokens expire. I have spent Saturday mornings fixing a broken integration that I built six months ago, and I do not always bill for that time. If you hate troubleshooting other people's software at odd hours, this side hustle will frustrate you.

## How to start

Pick one repetitive task you or someone you know does every week. Map it out. Build it in Make using free-tier accounts. Charge a friend or former coworker a flat fee to set it up. Once you have three working examples, you have a portfolio.

Start
