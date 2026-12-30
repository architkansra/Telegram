# Automation side hustles

# How I Run a Small Automation Side Hustle Without Burning Out

I started this side hustle by charging $150 to connect a Typeform to a Google Sheet and send a Slack message. That first build took me three hours. I now charge between $300 and $900 per setup, plus a $50 to $150 monthly maintenance fee, and I cap my client list at twelve active accounts.

Here is how the business actually works, what I charge, and where it breaks down.

## What I sell

Most small businesses have one process that someone copies and pastes between two apps every morning. It is usually not exciting. Common examples:

- New website form submissions need to be added to a CRM, logged in a spreadsheet, and announced in a Slack channel.
- Invoices from a vendor inbox need to be renamed, uploaded to cloud storage, and entered into accounting software.
- E-commerce orders need to be checked against inventory, then the customer gets a shipping update and the warehouse gets a pick list.

I do not build custom software. I connect tools that already exist using no-code automation platforms. The value is not in the code; it is in knowing which tools to connect and how to handle the edge cases that break the flow.

## My stack

I keep the tool list short so I am not supporting five different ecosystems.

- **Make.com** for the bulk of multi-step workflows. It handles complex logic better than Zapier for my use cases, and the operations pricing fits smaller clients.
- **Zapier** only when a client already pays for it and needs a single two-app connection.
- **Airtable** as a lightweight database when the client needs more structure than a spreadsheet but less than a SQL database.
- **Google Sheets** for clients who want to see and edit the data themselves.
- **Gmail, Slack, QuickBooks Online, Stripe, and Typeform** as the most common triggers and destinations.

I rarely write custom code. If a workflow needs something Make cannot do, I use a small Python script hosted on a $5-per-month VPS, but I try to avoid that because it adds maintenance I do not want.

## Pricing and packaging

I sell in two parts: a setup fee and a retainer.

- **Setup fee:** $300 for a simple two-step workflow (for example, form submission to spreadsheet). $600 to $900 for a four- to six-step workflow with conditional logic, error handling, and a client handoff document.
- **Monthly retainer:** $50 to $150 depending on how many tasks run per month and how quickly I need to respond to breakages. This covers monitoring, fixing broken connections when an app updates its API, and minor tweaks.

I do not offer unlimited support. The retainer includes one workflow and up to two change requests per month. Anything beyond that is billed at $75 per hour.

## A typical build, step by step

1. **Discovery call.** I ask the client to record a five-minute Loom video showing me the manual process they want to automate. I watch it once and map the steps on paper.
2. **Data inventory.** I list every field that moves between apps. If the client says "customer name," I confirm exactly where it lives in the source app and where it must land in the destination app.
3. **Build in Make.** I create a scenario with dummy data. I test it with at least five variations, including missing fields and duplicate entries.
4. **Error handling.** I add a route that sends me an email if a module fails. I do not let failures go silent.
5. **Client handoff.** I record a five-minute screen recording showing them how to turn the scenario on and off, where to find the logs, and what
