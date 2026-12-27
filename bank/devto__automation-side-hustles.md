# Automation side hustles

# I Sell Small Automations to Local Businesses as a Side Hustle

I spend about five hours a week building small automations for local service businesses. It started when I helped a friend's landscaping company stop copying form entries into a calendar by hand. Now I do it for pay.

## The offer

I sell one repeatable automation: lead intake to scheduling. When a potential customer submits a contact form, the system creates a calendar event, sends a confirmation email, and pings the business owner in Slack. That is the entire product. I do not build custom apps or dashboards. I connect tools the client already pays for so they stop doing manual data entry.

## The stack

- **Form:** Tally or Typeform
- **Automation:** Make (formerly Integromat)
- **Calendar:** Google Calendar
- **Email:** Gmail
- **Notifications:** Slack

Total monthly tool cost for a basic setup is usually under $30, most of which the client pays directly.

## How I build it

1. **Map the manual process.** I watch the owner handle a lead from form submission to booked appointment. I write down every copy-paste step.
2. **Build the form.** I create a Tally form that captures name, email, phone, service type, and preferred date.
3. **Connect Make.** I create a scenario that triggers on form submission. The first module creates a Google Calendar event. The second sends a Gmail confirmation to the lead. The third sends a Slack message to the owner with the lead details.
4. **Add a delay and reminder.** I add a Make module that sends a reminder email twenty-four hours before the appointment.
5. **Hand over and document.** I record a five-minute Loom video showing how to edit the scenario and where to find logs if something stops.

## Pricing and finding clients

I charge $250 to build the automation and $50 per month for maintenance and monitoring. I find clients in local Facebook groups and by emailing service businesses whose contact forms look like they are not connected to anything. One client usually pays for two to three months of the side hustle in a single setup fee.

## The honest limitation

It is not passive income. APIs change, clients edit their forms and break the connection, and occasionally a webhook stops firing on a Friday evening. You are selling reliability, so you have to be available to fix it, even if you only planned to work on weekends.

If you can map a repetitive office task and connect three tools with Make, you have a service worth selling. Start with one business, document the build, and repeat the same scenario for the next client.
