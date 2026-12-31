# Automation side hustles

# How I Run Automation Side Hustles Without Writing Code

I built my first automation side hustle because I was tired of watching a freelance designer manually copy lead details from a form into a spreadsheet, then send a welcome email by hand. The process took her twenty minutes per client. I set it up so the form submission triggered the spreadsheet row and the email automatically. She paid me four hundred dollars to build it, plus one hundred fifty dollars a month to keep it running. That was the template I still use.

Here is how I approach these projects, the tools I rely on, and the one trade-off I accept.

## The business model

I do not sell software. I sell the removal of a repetitive task. My clients are usually solo operators or small agencies who lose hours each week to copying data between apps, sending follow-up reminders, or formatting invoices. I charge a one-time setup fee and a monthly maintenance retainer. The setup fee covers discovery, building, and testing. The retainer covers monitoring and fixing breaks when an API changes or a password expires.

## A concrete example

One of my steady clients runs a property-management side business. Their old workflow looked like this:

1. New tenant inquiry arrives through a website contact form.
2. They copy the name, email, move-in date, and pet policy answer into a Google Sheet.
3. They manually email a rental application PDF.
4. They add a calendar reminder to follow up in three days.

I replaced that with a four-step scenario:

1. **Trigger**: New entry in the website form.
2. **Action**: Create a row in a Google Sheet with the form data.
3. **Action**: Send the rental application PDF from a shared Gmail account.
4. **Action**: Create a calendar event three days out with the lead's contact info.

The client pays three hundred dollars upfront and ninety dollars per month. The automation saves them roughly six hours per week. At their billing rate, that is worth far more than what they pay me, which is why they keep the retainer active.

## The stack I use

I keep the tool list small so I do not spend my weekends learning new platforms.

- **Make**: The core automation engine. I use it for multi-step scenarios with filters and error handling. The core plan costs nine dollars per month and handles most of my client volume.
- **Zapier**: I use it only when a client already has an existing Zapier account or when I need a specific integration that Make does not support. It costs more, usually around thirty dollars per month for the starter tier, so I treat it as a secondary option.
- **Airtable**: For clients who need a lightweight database with views and attachments. The free tier works for many small side hustles.
- **Google Sheets**: The default for simple row-based tracking. It is free and every client already knows how to open it.
- **Gmail / Outlook**: For sending the automated emails. I use templates with dynamic fields pulled from the trigger app.

## How I find and price work

I look for businesses that already use two or more cloud apps and still move information between them by hand. Local service businesses, creative freelancers, and niche e-commerce shops are good targets. I do not cold-email. I usually start with a screen recording showing their manual process and a thirty-second Loom-style clip of what the automated version looks like. That visual proof does more selling than any proposal.

Pricing follows a simple rule: setup fee equals two to three times the monthly value of the time saved. If the automation saves five hours per week and the client bills at one hundred dollars per hour, the monthly value is two thousand dollars. A six hundred dollar setup fee and a two hundred dollar monthly retainer is an easy yes for them.

## The honest limitation

Automation side hustles create dependency. The client stops knowing how
