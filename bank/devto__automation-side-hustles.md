# Automation side hustles

# How I Run an Automation Side Hustle Without Quitting My Day Job

I do not build enterprise software. I build small, boring automations that save people five to ten hours a week, and I charge between four hundred and nine hundred dollars per setup. The work lives in the gaps between my full-time job, usually evenings and weekends.

Here is how it actually works.

## What I sell

Most of my revenue comes from three repeatable patterns:

1. **Lead capture to CRM.** A website form submission gets parsed, enriched, and dropped into Airtable or HubSpot with a task assigned to the salesperson. I charge a flat six hundred dollars for this.
2. **Invoice processing.** Email attachments get pulled from Gmail, sent through a PDF parser, and logged into Google Sheets with a notification in Slack. This usually runs eight hundred dollars.
3. **Appointment reminders.** A scheduling tool triggers a sequence of SMS and email reminders twenty-four hours and two hours before a meeting. I charge four hundred dollars for the first version and seventy-five dollars per hour for maintenance.

## My stack

I keep the toolbox small so I do not spend weekends learning new platforms.

- **Make.com** for the core workflow logic. It handles multi-step branching better than Zapier for complex pricing.
- **Airtable** as a lightweight database when the client does not have a CRM.
- **Google Sheets** when the client wants to edit data themselves.
- **Python with BeautifulSoup and Selenium** for scraping public directories when no API exists.
- **Gmail and Google Workspace** triggers for inbox monitoring.

I rarely write custom backend code. If a task requires more than two hours of Python, I tell the client it is outside my side-hustle scope.

## How I find clients

I do not run ads. I look for local service businesses—property managers, cleaning companies, boutique accounting firms—that still move data by copying and pasting between email and spreadsheets.

My outreach is a short email with a Loom video showing their exact manual process and a thirty-second screen recording of how the automation would handle it. I price by the outcome, not by the hour. A client does not care if the build takes me four hours or fourteen hours; they care that they no longer spend Friday afternoons reconciling invoices.

## A build I repeat

Here is the step-by-step for a standard lead-capture automation:

1. Connect the website form to Make via webhook.
2. Use a router to check if the email already exists in Airtable.
3. If new, create a record and tag the lead source.
4. Send a Slack message to the owner with the lead name and phone number.
5. Send an auto-reply email to the lead confirming receipt.
6. Add a seven-day follow-up task to the owner’s Google Calendar.

I test every automation with dummy data for at least five cycles before handing it over. I record a five-minute Loom video explaining where to find logs if something breaks, and I include fourteen days of email support in the flat fee.

## The honest limitation

Automation is not set-and-forget. APIs change, authentication tokens expire, and clients add new fields to their forms without telling me. I spend roughly twenty percent of my billable time fixing broken connections instead of building new ones. I now charge a monthly retainer for active clients so I am not doing unplanned repair work at midnight.

## Why this works as a side hustle

The barrier to entry is low because you are selling time saved, not software architecture. You do not need a computer science degree. You need to spot a repetitive manual task, map the steps, and connect two tools the client already pays for.

Start with one automation for a business you already know. Charge a flat fee. Document the build. Use that case study to get the next
