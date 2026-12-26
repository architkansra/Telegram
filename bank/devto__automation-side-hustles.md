# Automation side hustles

# How I Run an Automation Side Hustle Without Building Software

The first automation I sold cost me forty dollars and took three hours to build. A local marketing agency needed someone to manually copy lead details from a Typeform into a Google Sheet, then send a welcome email. I connected the two with Make, added a Gmail module, and handed them a link. They paid me $300. I have been doing this on the side ever since.

I do not build apps. I do not write production code for clients. I move data between tools that already exist, and I charge for the time it saves them.

## What I Actually Sell

Most small businesses run on spreadsheets, email, and memory. Someone copies a customer's name from a website form into an invoice tool, then copies that same name into a mailing list, then copies it again into a project board. That repetition is my product.

The workflows I build usually follow this shape:

- Trigger: a form submission, a new row in a spreadsheet, or an email with a specific subject
- Action: create a record in a database, send a notification, generate a document, or charge a card
- Condition: only do X if the client paid a deposit, or only notify the team if the lead budget is over $2,000

My pricing is flat-fee per setup plus an optional monthly retainer. Simple two-step automations start at $250. Multi-tool workflows with conditional logic and document generation run between $600 and $1,200. If the client wants me to monitor it and fix broken connections, that is $75 to $150 per month.

## My Stack

I keep the tool list short so I am not supporting ten different platforms at 10 p.m.

- **Make.com**: the orchestration layer. I prefer it over Zapier for side-hustle work because the operations pricing scales better when a workflow runs hundreds of times a month.
- **Airtable**: acts as the database for clients who outgrow Google Sheets but do not need SQL.
- **Google Sheets**: the default for simple clients who want to see their data in a grid.
- **Gmail and Slack**: notification and approval channels.
- **Stripe**: payment collection inside the workflow.
- **DocuSign**: contract generation when a deal moves to a certain stage.

I avoid custom Python scripts unless there is no other option. Maintaining a server for a side hustle defeats the purpose.

## A Workflow I Built Last Month

A freelance copywriter was onboarding clients by hand. Every time someone paid a deposit, she opened three browser tabs, typed the same details into three tools, and sent a welcome email from memory.

Here is the automation I built for her:

1. A Stripe payment triggers the scenario in Make.
2. Make looks up the client email in an Airtable base called "Clients."
3. If the client does not exist, Make creates a new record and generates a folder in Google Drive.
4. Make sends a Gmail welcome message with the client's contract link attached.
5. Make posts a message to a Slack channel so the copywriter knows work can begin.

Build time: four hours. Fee: $450. The copywriter told me she reclaims about five hours per month that she used to spend on admin.

## Finding the Work

I do not advertise on billboards. I look for businesses that are already paying for two or three SaaS tools and doing manual data entry between them.

My best sources have been:

- Upwork clients posting "Zapier expert" or "Make automation" jobs
- Small creative agencies that need client onboarding cleaned up
- Niche forums where service business owners complain about repeating the same tasks

When I reach out, I do not say
