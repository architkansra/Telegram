# Automation side hustles

# How I Built an Automation Side Hustle for Small Businesses

I started selling automation setups to small businesses after I built one for my own consulting work and realized most owners were doing the same repetitive data entry by hand. The pattern was always the same: a lead came in through a website form, someone copied it into a spreadsheet, sent a follow-up email, and added a task to a project board. That manual handoff took fifteen minutes per lead and happened ten times a week. I charged $450 to replace that workflow with a scenario that runs in the background.

Here is how I structure the work, what I charge, and where the friction actually lives.

## The offer I sell

I do not sell "automation" as a vague concept. I sell one specific outcome: information moves from point A to point B without a human touching it twice. My most common package covers three steps:

1. Capture: a form submission, email, or spreadsheet row enters the system.
2. Transform: the data is cleaned, split, or enriched (for example, separating a full name into first and last fields, or looking up a time zone from a ZIP code).
3. Deliver: the result lands in a CRM, a project board, a Slack channel, or an email inbox.

I have delivered this exact architecture for a property management company routing maintenance requests, an e-commerce shop syncing orders to a fulfillment spreadsheet, and a marketing agency moving new clients from a sales pipeline into an onboarding folder.

## My actual stack

I keep the toolset small because clients do not want to learn a new operating system. They want their current tools to talk to each other.

- **Make.com** for multi-step logic. It handles branching, filters, and error handling better than simpler tools when a workflow has more than three steps.
- **Zapier** for simple two-app connections when the client already has a paid plan and wants something they can tweak themselves.
- **Airtable** as a lightweight database when the client needs to view, filter, and update records manually.
- **Google Sheets** when the client already lives in spreadsheets and just needs rows appended automatically.
- **Gmail** and **Slack** for notifications and outbound messages.
- **Typeform** or **Tally** for intake forms that feed the automation.

I do not build custom code unless the client specifically requests it. Maintenance is lower when I stick to no-code platforms with public APIs and visual editors.

## A concrete example

A landscaping business wanted to stop copying new website inquiries into a shared Google Sheet, then messaging the crew lead in Slack, then emailing the customer a welcome packet. The owner was doing this for every lead, usually after hours.

I built a scenario that:

1. Watches a Typeform submission.
2. Creates a row in a Google Sheet with the lead details.
3. Sends a Slack message to the crew lead channel with the job address and service type.
4. Sends the customer a templated email from a shared Gmail alias.
5. Adds a task to a Trello board if the service type is "installation" rather than "maintenance."

I charged $600 for the build and testing. The client pays a separate fee if they want me to monitor it and fix breakages. That engagement took me about six hours across two days.

## Pricing

I price by the project, not by the hour. Hourly pricing penalizes me for getting faster at something. My typical range:

- Simple two-app sync: $250–$400
- Multi-step workflow with conditions and error handling: $500–$900
- Full intake-to-delivery system with database and notifications: $1,000–$1,800

I also offer a maintenance option at
