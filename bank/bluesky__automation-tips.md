# Automation tips

# Automation Tips That Actually Run Without Me

I run three automated income streams that collect payments while I sleep. None of them required a developer, but each one took me one weekend to build and debug.

Here is the exact stack I use:

1. Lead capture. I use a simple landing page connected to Make.com. When someone enters their email, Make adds them to a Google Sheet and triggers a five-email sequence in ConvertKit. The sequence spaces messages two days apart. I set this once and it runs continuously.

2. Delivery. When Stripe processes a purchase, a webhook sends the customer’s email to Gumroad, which delivers the PDF or video link automatically. I never touch individual orders.

3. Social posting. I write one long-form piece per week, paste it into Airtable, and a Make scenario slices it into five short posts. Those posts queue into Buffer and go out over the next seven days without me logging in.

The numbers: across these streams, I spend about 45 minutes per week on maintenance, and roughly 60 percent of revenue comes from links I did not personally send that day.

One honest limitation: if an API changes or a webhook breaks, income stops until I fix it. Automation removes daily labor, not the need for occasional maintenance.
