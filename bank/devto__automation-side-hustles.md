# Automation side hustles

# How I Run a Small Automation Side Hustle

I built my first paid automation for a freelance bookkeeper who was copying invoice data from emails into a spreadsheet by hand. It took me four hours to build, and I charged $450. She saved roughly six hours a week, and I realized there was a market for small, boring workflows that save people from manual data entry. I do not run an agency. I build standalone automations and a few monthly retainers, usually working evenings and weekends.

## The stack I use

I keep the toolbox small so I am not maintaining ten different platforms. My standard stack is:

- **Make** for the workflow logic
- **Airtable** or **Google Sheets** as the database
- **Gmail** and **Slack** for notifications
- **Typeform** for client intake forms
- **Stripe** for payments when the automation needs to trigger an invoice

I avoid custom-coded scrapers unless the job strictly requires them. A browser automation script breaks more often than a native integration, and I do not want to spend my weekends fixing broken selectors.

## A real workflow example

One repeatable project I sell is a client-onboarding workflow. Here is exactly how it is put together:

1. A new client fills out a Typeform with their business details, website, and preferred contact method.
2. Make watches for new Typeform submissions.
3. Make creates a record in Airtable with the client name, status set to "Onboarding," and a unique client ID.
4. Make creates a folder in Google Drive named `[Client ID] - [Client Name]` and saves the onboarding documents there.
5. Make sends a welcome email from my Gmail account with the client’s login credentials attached.
6. Make posts a message to a Slack channel saying `New client: [Name] is ready to start.`

The whole build takes about six to eight hours, including testing and a 30-minute handover call with the client.

## Pricing and packaging

I price by the build, not by the hour. A simple two-app automation with one trigger and two actions starts at $300. A multi-step workflow with conditional logic, Airtable, and email usually lands between $600 and $900. I also offer a maintenance retainer at $100 per month, which covers fixing broken connections and adding one small change per month.

I scope every project in writing before I start. The scope lists the trigger app, the action apps, the exact data fields being moved, and what happens if a step fails. Without that document, clients ask for “just one more thing” until the project doubles in size.

## Where the work comes from

I do not advertise. Most of my clients come from three places:

- Former coworkers who know I tinker with software
- Niche forums where freelancers complain about manual admin work
- Referrals from one client to another in the same industry

I keep a simple spreadsheet of leads and follow up once every three weeks if they do not reply. That cadence has converted more leads than any cold email template I tried.

## The honest limitation

Automations break. A client renames a column in their Google Sheet, an API changes its authentication method, or a third-party service goes down, and the workflow stops. I spend roughly 20 percent of my side-hustle time fixing things I already built instead of building new ones. I price the retainer to cover that reality, but it still means the income is not fully passive.

If you want to start, pick one repetitive task you or someone you know does every week, map the steps on paper, and build the smallest version that works. Everything else is just refinement.
