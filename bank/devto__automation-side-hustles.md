# Automation side hustles

# How I Run Automation Side Hustles Without Trading Hours for Dollars

I built my first automation side hustle because I was tired of manually copying data between a client’s Shopify store and their accounting spreadsheet. That single task took them four hours every week. I connected the two with a scenario that runs on its own, and they paid me $500 to set it up plus $120 a month to keep it running. I have not touched that client’s account in fourteen months.

Here is how I approach automation side work, the stack I use, and what I charge.

## What I actually sell

I do not sell “automation” as a vague concept. I sell the removal of a specific manual task. The most repeatable offers I have used are:

- **Lead intake:** A website form submission creates a record in Airtable, sends a Slack alert to the owner, and triggers a Gmail sequence to the lead.
- **Invoice follow-up:** A sheet of unpaid invoices checks dates daily and sends reminder emails when an item is seven days overdue.
- **Content cross-posting:** An RSS feed or Airtable base pushes updates to Twitter, LinkedIn, and a Telegram channel without manual copying.
- **Price monitoring:** A script checks competitor pages once per day and emails when a tracked product changes price.

Each of these solves a visible pain. Business owners understand “stop copying and pasting” much faster than they understand “API integration.”

## My stack and what it costs

I keep the toolbox small so I am not juggling ten platforms.

- **Make.com** (formerly Integromat): This is the engine for most of my client work. A basic scenario with three to four modules costs about $9 per month.
- **Airtable:** I use it as a lightweight database for clients who do not have a CRM. The free tier handles most small businesses.
- **Gmail and Google Sheets:** Free, reliable, and easy to hand off to a client who wants to tweak rows themselves.
- **Python with Selenium or Playwright:** I use this only when a website has no API and no integration exists. It adds complexity, so I treat it as a last resort.
- **Loom:** I record five-minute walkthroughs for clients instead of writing long manuals.

My total monthly software cost across all active automations stays under $40. I bill clients separately for setup and a monthly maintenance retainer.

## A concrete example

One client runs a local cleaning business. New booking requests arrived through a Typeform, and the owner manually typed each one into Google Calendar, then texted the cleaner.

I built a scenario that:

1. Watches the Typeform for new submissions.
2. Creates a Google Calendar event with the client name, address, and time.
3. Sends an SMS-style email to the cleaner’s phone gateway.
4. Adds the lead to an Airtable base for monthly invoicing.

I charged $400 for the build and $60 per month for maintenance. The scenario runs about 30 times per month. I spend roughly fifteen minutes per month checking the execution log. The client saves about five hours per week.

## How I find clients without job boards

I avoid general freelance marketplaces for this work. They are flooded with low-budget automation gigs that pay less than the setup is worth.

Instead, I look for service businesses with visible manual processes: property managers, cleaning companies, boutique agencies, and e-commerce shops selling on multiple platforms. My outreach is simple. I find a public form or a public spreadsheet they use, record a Loom video showing where a human is copying data from one place to another, and send it with a short note: “I can make this run by itself. Here is what it looks like.”

If they respond, I offer a paid audit for $
