# Automation side hustles

# How I Run a One-Person Automation Side Hustle

My first paying automation client was a residential cleaning service. They were copying customer inquiries from a Typeform into a Google Sheet, then manually emailing welcome packets. I connected the form to Airtable, triggered a templated email through Gmail, and posted a Slack notification to their team channel. They paid me $450 for the build and $60 a month to keep it running. That single job paid for my entire software stack for the year.

I now run this side hustle on weekends and evenings while keeping a full-time job. Here is how it actually works.

## What I sell

I do not sell "digital transformation." I sell small, specific automations that remove one repetitive task from a small business owner's week. The builds that actually sell are:

- New website form submissions added to a CRM and routed to the right salesperson
- Invoice reminders that trigger three days before a due date and again on the due date
- Social media cross-posting from one source to three destinations with platform-specific formatting
- Lead enrichment that pulls company details from a domain and appends them to a spreadsheet
- Appointment confirmations that read a calendar, check a client database, and send a customized text message

Most of my builds take between two and six hours. I price them as flat projects, not hourly work, because clients pay for the outcome, not my typing speed.

## The stack I actually use

I keep my toolbox small. Switching tools costs more time than it saves.

**Make.com** is my main automation engine. I prefer it over Zapier for multi-step workflows because the visual scenario builder makes it easier to show a client exactly how data moves. I use Zapier only when a client already pays for it and refuses to switch.

**Airtable** acts as the lightweight database for almost everything. It handles client records, inventory, job tracking, and content calendars without requiring me to spin up PostgreSQL.

**Google Apps Script** fills the gaps where Make or Zapier do not have a native integration. I have written scripts that read Gmail attachments, parse them, and write rows to Google Sheets.

**Slack and Gmail** are the notification layer. Most clients want alerts where they already work, not a new dashboard they have to check.

## How I find clients

I do not run ads. I do not post on TikTok. I use three timeless channels:

1. **Local cold email.** I find businesses with visible manual processes—outdated contact forms, no online booking, spreadsheets taped to office walls—and send a short email pointing out one specific friction point. I include a Loom video showing a 30-second fix. One in ten emails gets a reply.
2. **Niche referrals.** After the cleaning service, I picked up two more cleaning companies through word of mouth. Specializing in one industry means I can reuse 80 percent of the same automation logic.
3. **Freelance marketplaces.** Upwork and Fiverr bring in one-off builds, but I use them only to fill gaps between retainer clients. The platform fees eat too much margin for long-term work.

## A real example: invoice reminder flow

This is a build I have repeated for three different service businesses.

1. Client adds a new invoice to Airtable with fields for client email, amount, due date, and status.
2. Make watches the Airtable base for new records.
3. At creation, Make schedules two delayed actions: one three days before the due date, one on the due date.
4. On each trigger, Make pulls the invoice details and sends a Gmail from the client's address using a template.
5. If the status field changes to "Paid," Make cancels any pending reminders and logs the payment in a separate table
