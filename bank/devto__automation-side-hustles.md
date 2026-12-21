# Automation side hustles

# How I Built an Automation Side Hustle Using Make and Airtable

I charged $450 to connect a Typeform to a Google Sheet and send Slack alerts. The setup took me ninety minutes. That was my first automation client, and it taught me that small businesses will pay to remove repetitive manual work even when the technical solution is simple.

Here is how I run this side hustle, the exact stack I use, and the one trade-off I did not expect.

## What I actually sell

I do not sell "digital transformation." I sell one specific outcome: a manual task that now runs without a person clicking buttons.

The tasks I automate most often are:

- New website form submissions logged into a spreadsheet and messaged to a team channel
- Appointment confirmations copied from email into a calendar and CRM
- Invoice data pulled from PDF attachments and entered into accounting software
- Social media captions scheduled from a single Airtable base

Each of these is a discrete workflow. I scope it, build it, hand it over, and charge a flat setup fee plus a small monthly maintenance retainer.

## My stack

I keep the toolbox small so I do not spend more time learning software than building automations.

- **Make** (formerly Integromat): The core automation platform. I use it because the visual scenario builder lets me see exactly where data stops moving.
- **Airtable**: Acts as the lightweight database for client records, leads, and inventory.
- **Google Sheets**: For clients who already live in spreadsheets and want to stay there.
- **Gmail and Slack**: The most common triggers and destinations for notifications.
- **Typeform and Tally**: For intake forms that kick off the automation.

I do not build custom code unless a client needs something the no-code tools cannot handle. That keeps my hourly effective rate high.

## A real example

A local property manager was copying new rental inquiries from a web form into a Google Sheet, then emailing the landlord, then posting a note in a Slack channel. They were doing this three to five times a day.

I built a Make scenario that:

1. Watches the Typeform for new submissions
2. Adds a row to a Google Sheet
3. Sends an email to the landlord using a Gmail template
4. Posts a message to a private Slack channel

The build took about two hours. I charged $500 for setup and $75 per month to monitor the connection and fix breaks. They signed because they were losing about five hours a week to the manual process. At their internal labor rate, the automation paid for itself in the first month.

## How I get clients

I do not run ads. I use two repeatable channels.

**1. The audit offer**
I message owners of businesses in a niche I know—property management, e-commerce, creative agencies—and offer a free 20-minute "manual work audit." I ask them to show me one task they repeat daily. If I can map it to a Make scenario in under ten minutes, I quote a setup fee.

**2. The Loom proof**
Before I send a proposal, I record a three-minute Loom video showing their current manual task and what the automated version looks like. I send the video with a fixed price. Most clients close after seeing the demo because they can visualize the time saved.

## Pricing structure

My standard model is:

- **Setup fee:** $300 to $800 depending on the number of steps and apps involved
- **Monthly maintenance:** $50 to $150 per workflow for monitoring and minor fixes

I do not charge hourly for the build. I charge for the outcome. If I can finish a scenario in two hours and charge $500, my effective rate is $250 per hour. If it takes
