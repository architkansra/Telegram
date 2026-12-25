# Automation side hustles

# How I Built a Repeatable Automation Side Hustle With Make and Google Sheets

The first automation I sold moved Typeform entries into a Google Sheet and sent a Slack notification. I charged $150 for it. It took me forty minutes to build.

Since then, I have sold similar setups to freelancers, boutique agencies, and local service businesses. The work is repeatable, the tools are inexpensive, and the barrier to entry is lower than most people expect.

## The Offer I Actually Sell

I do not sell "digital transformation." I sell one specific outcome: stop copying and pasting data between two apps.

Common examples:
- New website form submissions create rows in a Google Sheet and alert the owner in Slack.
- Paid Stripe invoices add clients to an Airtable base and trigger a welcome email.
- Completed Calendly bookings create a Notion page and add the lead to a CRM.

I charge a flat build fee between $150 and $500 depending on complexity, plus an optional $50 per month for monitoring and fixes. Most clients start with one workflow and add more after they see it run without intervention.

## My Stack

I keep the tool list short so I am not juggling ten subscriptions.

- **Make.com** (formerly Integromat): The automation engine. I use the core plan, which costs $19 per month and handles multiple client scenarios.
- **Google Sheets**: The database for most small builds. It is free, clients already know it, and it is easy to hand off.
- **Gmail and Slack**: For notifications and email steps.
- **Typeform or Tally**: For intake forms that feed the automations.
- **Loom**: For recording the handoff video so the client knows how to use it.

Total monthly overhead: roughly $30 to $50, depending on how many client scenarios I am running.

## My Build Process

Step 1: Record the manual task.  
I ask the client to show me exactly what they do. I watch them copy a lead from an email into a spreadsheet, or download a CSV and upload it somewhere else. I write down every click.

Step 2: Map the scenario in Make.  
I draw the workflow on paper first: trigger, action, filter, action. Then I build it in Make using their visual scenario editor. I always add a filter step so the automation does not run on test data or incomplete submissions.

Step 3: Test with dummy data.  
I run the scenario five times with fake entries. I check the execution history in Make to make sure no operations are wasted and no errors appear.

Step 4: Add error handling.  
I use Make's break and error-handling directives so a single bad email address does not stop the whole workflow.

Step 5: Handoff.  
I transfer ownership of the scenario to the client's Make account, or I keep it under mine and bill monthly. I record a two-minute Loom video showing them where to find the logs if something stops.

## The Numbers

My average build takes three to five hours. At a $300 fee, that is roughly $60 to $100 per hour before overhead. The monthly maintenance fee is mostly passive unless something breaks. I currently run eight active automations for five clients. My gross monthly income from this side hustle averages between $400 and $700, depending on how many new builds I take on.

## One Honest Limitation

The biggest trade-off is fragility. When an app changes its API or renames a field, the automation breaks. I have to log in, fix the mapping, and redeploy. That unplanned work eats into the hourly rate, and clients expect a fix quickly because their process has come to depend on
