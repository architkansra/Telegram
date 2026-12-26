# Automation side hustles

# How I Built an Automation Side Hustle Selling Client Onboarding Systems

I started selling automation setups after I spent three hours manually copying client information from a form into an invoice, a contract, and a welcome email. That afternoon, I decided to build a system that does it in thirty seconds. Six months later, I was selling that same system to other freelancers and small agencies.

Here is exactly how I built it, what I charge, and where it falls short.

## The Service I Sell

I build automated client onboarding systems for service businesses. When a new client signs a proposal or fills out an intake form, the automation handles the boring administrative work: creating a project folder, drafting a contract, sending an invoice, adding the client to a CRM, and notifying the team in Slack.

The stack I use:

- **Make.com** (formerly Integromat) as the workflow engine
- **Airtable** as the client database
- **Google Forms** or **Tally** for intake
- **Google Docs** for contract and welcome letter templates
- **Gmail** for outgoing email
- **Stripe** for invoicing
- **Slack** for internal notifications

## The Workflow I Built

The scenario runs like this:

1. **Trigger:** A new row is added to Airtable when someone submits the intake form.
2. **Action 1:** Make looks up the client’s service tier in Airtable to determine the contract template and invoice amount.
3. **Action 2:** It creates a Google Doc from the correct contract template, fills in the client name and project details, and saves it as a PDF in a client-specific folder on Google Drive.
4. **Action 3:** It generates a Stripe invoice for the deposit amount and emails the PDF contract plus the payment link to the client.
5. **Action 4:** It posts a message in a private Slack channel with the client’s name, project type, and a link to the Drive folder.
6. **Action 5:** It moves the Airtable record to "Onboarding" status so the team knows work can begin.

The entire chain takes under sixty seconds. The client receives a professional experience, and the business owner never has to copy-paste client details again.

## How I Price It

I charge a flat build fee plus a small recurring maintenance fee.

- **Initial build:** $750 to $1,200, depending on how many apps are connected and how many conditional branches the workflow needs.
- **Maintenance:** $100 recurring per client per month. This covers monitoring the scenario, fixing broken connections, and updating templates when the client changes their services.

Most of my clients pay back the build fee within the first two projects they onboard, because they save five to eight hours of administrative work per client.

## How I Find Clients

I do not run ads. I post screenshots of my workflows on LinkedIn and Twitter with a short breakdown of how much time they save. I also offer a free audit: I record a five-minute video showing a business exactly where their onboarding leaks time, then I send them a quote to fix it.

One audit turned into a $1,100 build and a $100 recurring agreement. That client referred me to two other agency owners, which is how most of my work arrives now.

## The Honest Limitation

These systems are fragile. A client renames a Slack channel, deletes a column in Airtable, or changes a field in their intake form, and the automation breaks. I spend roughly one day every two weeks repairing broken scenarios instead of building new ones. If you hate debugging API errors at midnight, this side hustle will frustrate you.

## Getting Started

If you want to try this, pick one repetitive process you already do for clients.
