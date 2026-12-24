# Automation side hustles

# Automating Repetitive Work as a Side Hustle

I sell small automations to solo operators and small teams. Not enterprise workflows or self-running AI agents. Just the kind of repetitive manual work that eats up afternoons: copying form entries into a spreadsheet, emailing invoices, posting the same update to three platforms, moving data between a CRM and an accounting tool.

My first automation was for my own consulting business. I was manually downloading invoices from Stripe, uploading them to a folder, and emailing clients reminders when payments were late. It took about forty minutes every Monday. I connected Stripe to Google Sheets with Make, added a filter for unpaid invoices older than seven days, and triggered a templated Gmail reminder. The Monday task dropped to two minutes.

That was the moment I realized people will pay to remove boring work they already know how to do.

## What Sells

The best automation side hustles share three traits:

1. The process is already manual and rule-based.
2. The client can describe it step by step.
3. The fix saves at least one hour per week.

Common examples I have built or seen others sell:

- **Lead capture to CRM**: Typeform or Tally submission creates a record in Airtable, adds a tag in MailerLite, and sends a Slack message to the owner.
- **Invoice generation**: A Google Sheets row marked "Ready" pulls client details and line items into a Google Doc template, converts it to PDF via PDF.co, and emails it through Gmail.
- **Content cross-posting**: An RSS feed or Airtable record creates a Twitter thread, a LinkedIn post, and a Meta caption with different formatting for each platform.
- **Appointment follow-up**: Calendly booking creates a Google Calendar event, adds the attendee to a HubSpot deal, and sends a post-meeting survey three days later.

## Pricing Model

I charge a flat build fee plus a monthly maintenance fee.

- Build fee: $300 to $800, depending on the number of apps and conditional steps.
- Maintenance: $50 to $150 per month to monitor runs, fix broken connections, and update credentials.

Most small automations take four to eight hours to build once you have templates. At a $500 build fee, that works out to $62 to $125 per hour before maintenance. The real leverage is the recurring revenue. If you maintain ten automations at $75 each, that is $750 per month for work that mostly runs itself.

## Tools I Use

- **Make** for complex, multi-step workflows with filters and routers. Cheaper than Zapier at higher task volumes.
- **Zapier** for simple two-app connections when the client already uses it and wants something they can edit themselves.
- **Airtable** as a lightweight database when the process needs more structure than a spreadsheet.
- **Google Sheets** when the client wants to see and edit the data directly.
- **Gmail** and **Google Workspace** for email triggers and document generation.
- **Stripe** for payment triggers and invoice data.

I do not recommend building custom code unless the task genuinely requires it. No-code tools are faster to hand off, and clients can usually tweak a Make scenario without calling you.

## How to Start

Pick one manual task you or someone you know does every week. Record a Loom video while doing it, then write down every click, copy-paste, and decision point.

Build the automation in Make using free-tier accounts for your own test data. Run it five times with fake information to catch edge cases. What happens if a field is blank? What if the email address is invalid? Handle those paths before showing it to a client.

Sell the outcome, not the tool. Say "I
