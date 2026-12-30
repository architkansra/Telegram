# Automation side hustles

# Selling Small Automations as a Side Hustle

I sold my first automation for $350. It took me four hours to build and two hours to record a handoff video. The client was a boutique marketing agency that manually copied form submissions from their website into a spreadsheet, then emailed each new lead a welcome PDF. I connected their form tool to Google Sheets and Gmail through Make.com. The moment a submission arrived, a row appeared in the sheet and an email fired automatically. They never copied and pasted another lead.

That project set the template for everything that followed. I do not build custom software. I sell small workflow automations to businesses that already pay for software but still move data by hand.

## The offer I actually sell

My side hustle is narrow: I find a repetitive manual task, build the automation, charge a setup fee, and charge a monthly monitoring fee.

The setup fee ranges from $250 to $600 depending on complexity. The monthly fee is usually $50 to $150. I am not selling a product. I am selling the removal of a chore, plus the promise that if the workflow breaks, I will fix it.

A typical engagement looks like this:

1. Discovery call (30 minutes). I ask what they copy-paste between tools, where they type the same email twice, and which spreadsheet they dread opening.
2. Loom recording of their current process. I watch them do the task once so I can map the steps.
3. Build in Make.com. I use their existing accounts whenever possible so they do not have to buy new software.
4. Handoff video. I record a five-minute screen share showing how the automation works and where to find the logs if something stops.
5. One month of monitoring included. After that, the monthly retainer begins.

## The stack I use

I keep the toolbox small. Learning a new platform for every client kills profitability.

- **Make.com** for workflow logic. It handles webhooks, routers, and error handling better than Zapier for multi-step business processes, and the operations pricing scales predictably.
- **Google Sheets** as the client-facing database. Non-technical clients can edit it without breaking the automation, as long as I lock the header row.
- **Airtable** when a client needs attachments, linked records, or a simple client portal.
- **Gmail** and **Slack** for notifications. Most automations end with an email or a message.
- **Hunter.io** for email enrichment when the workflow involves outreach.

I avoid building anything that requires custom code unless the client pays for a separate development phase. My goal is to finish most builds in under eight hours so my effective hourly rate stays above $60.

## Pricing and numbers

Here is a real example from my own work:

A client ran a property management business. Every new tenant application arrived as an email attachment. They downloaded the PDF, renamed it, uploaded it to Drive, and entered the tenant details into a spreadsheet. That was about 20 minutes per application.

I built a Make scenario that watched their Gmail inbox for attachments, saved the PDF to Drive, extracted the text, added a row to Google Sheets, and sent a confirmation email to the applicant. The build took six hours. I charged $400 upfront and $75 per month for monitoring and minor tweaks.

At that rate, one client covers my tool subscriptions. Three clients make it a real side income. I currently run automations for four clients, which brings in roughly $1,200 per month in retainers plus occasional setup fees. I spend about five hours a month on maintenance and maybe one new build every six weeks.

## How I find work without cold calling

I do not run ads. I do not post on TikTok. I get clients from
