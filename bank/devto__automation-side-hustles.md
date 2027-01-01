# Automation side hustles

# Three Automation Side Hustles I Run Using Make and Airtable

I charge $500 to move data between two apps that should have been connected years ago. Most small business owners do not need an enterprise integration. They need a spreadsheet to stop being a database, an inbox to stop being a task list, and a form submission to trigger a welcome email without someone copying and pasting by hand. That gap is where the side hustle lives.

I run three repeatable automations on the side. None of them require custom software development. All of them use tools I can explain in one meeting.

## My stack

- **Make** (formerly Integromat) for workflow logic
- **Airtable** as the lightweight database
- **Gmail** and **Google Sheets** for inputs and logs
- **Slack** for internal notifications
- **Typeform** for client-facing intake forms

Total monthly tool cost for my own setup is under $60. Client work is billed as a flat setup fee plus a small monthly maintenance retainer.

## Hustle one: Lead intake and contract generation

A service business gets website inquiries through a Typeform. Previously, the owner opened the response, copied the details into a Google Doc contract, saved it as a PDF, and emailed it manually.

I built this flow:

1. Typeform submission lands in Make.
2. Make creates a record in Airtable with the client name, service, and date.
3. Make populates a Google Doc template with those fields.
4. Make converts the doc to PDF and emails it from the owner’s Gmail with a standard message.
5. Make posts a notification to a Slack channel so the owner knows the contract went out.

Setup fee: $800. Maintenance: $100 per month. Time to build: about six hours. Ongoing time: roughly one hour per month to fix field mapping when the client adds a new form question.

## Hustle two: Content repurposing for consultants

A consultant publishes one long-form article per week and wants it shared on LinkedIn and Twitter without spending an hour rewriting it each time.

Flow:

1. An RSS feed triggers when a new post goes live.
2. Make sends the article text to an AI summary tool to draft a short social post.
3. The draft lands in an Airtable base for human review.
4. Once approved, Make posts it to LinkedIn and Twitter.
5. The original URL and post status are logged in Google Sheets.

Setup fee: $600. Maintenance: $75 per month. Time to build: four hours. Ongoing time: thirty minutes per week to review drafts.

## Hustle three: Client onboarding for agencies

An agency onboards new clients through a Typeform. The owner manually created a Trello board, sent a welcome email, scheduled a kickoff call, and added the client to a billing spreadsheet.

Flow:

1. Typeform submission creates an Airtable record.
2. Make sends a templated welcome email from Gmail.
3. Make creates a Trello board from a template and adds the client contact.
4. Make adds a row to the billing spreadsheet.
5. Make sends a Slack message to the operations channel.

Setup fee: $1,200. Maintenance: $150 per month. Time to build: eight hours. Ongoing time: two hours per month.

## How I find the work

I do not advertise on freelance marketplaces. I look for businesses with ten to fifty employees that use at least five cloud apps and still ask employees to “check the sheet” before doing anything. I record a five-minute Loom showing their current manual process and one version where the data moves itself. I send it to the owner with a fixed price, not an hourly rate.

The
