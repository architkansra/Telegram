# Automation side hustles

# I Sell Small Automations as a Side Hustle

The first automation I sold was a two-step workflow that cost $350 and took six hours to build. A boutique marketing agency was manually copying new LinkedIn leads into a Google Sheet, then emailing each lead a welcome PDF. I connected their intake form to the sheet, added a Gmail trigger to send the PDF, and handed it over. They paid the setup fee once, then $60 a month for maintenance.

I have done this repeatedly since then. These are not complex software products. They are small, boring automations that solve one repetitive task for a business that does not have a developer on staff.

## What I build

I focus on workflows with three parts: a trigger, an action, and a destination. Here are three types I sell regularly.

**Lead enrichment for service businesses**
A local cleaning company wanted new website inquiries routed to the right crew based on zip code. I set up a form submission to hit a Google Sheet, used a lookup table to match zip codes to crew leaders, and sent an email to the assigned person. Setup fee: $450. Monthly upkeep: $40.

**Content reposting for creators**
A writer publishes one blog post per week and wants it shared to LinkedIn and Twitter without manual copying. I connected their RSS feed to a scheduling tool that strips the first paragraph, adds a link, and queues the post. Setup fee: $300. Monthly upkeep: $35.

**Invoice delivery for freelancers**
A designer tracks billable hours in Airtable. When a project is marked complete, the automation generates a PDF invoice, emails it to the client, and logs the sent date back in Airtable. Setup fee: $400. Monthly upkeep: $50.

## The stack I use

I do not write custom code for most of these. My standard toolkit costs about $30 per month total, and I bill the client for their own subscriptions separately.

- **Make.com** or **Zapier**: the glue between apps. Make is cheaper for high-volume workflows; Zapier is easier to explain to non-technical clients.
- **Airtable**: acts as the lightweight database when a spreadsheet is not enough.
- **Google Sheets**: the default destination for simple data collection.
- **Typeform** or **Tally**: client-facing forms that feed the automation.
- **Gmail** or **SendGrid**: email delivery.
- **PDFMonkey** or **Documint**: document generation when invoices or contracts are involved.

If a client needs something these tools cannot handle, I use a small Python script hosted on a $5-per-month VPS, but I try to avoid that because it increases my maintenance burden.

## How I price it

I charge a flat setup fee plus a monthly retainer.

- Setup fee: $250 to $600, depending on the number of steps and apps involved.
- Monthly retainer: $30 to $80, covering monitoring, fixing broken connections, and minor tweaks.

Most clients accept the retainer because they know what happens when an API changes and their lead flow stops. I usually cap my side-hustle load at three active clients so the maintenance work stays under five hours a month.

## Finding clients

I do not run ads. I look for businesses that already use several SaaS tools but have no one to connect them. My best sources have been:

- Local Facebook groups for small business owners.
- Referrals from accountants and bookkeepers who see clients doing manual data entry.
- Cold emails to agencies that post job listings for virtual assistants doing copy-paste work.

When I reach out, I lead with a specific observation, not a pitch. Example: "I noticed your contact form sends leads to a spreadsheet
