# Automation side hustles

# How I Built an Automation Side Hustle Selling to Local Businesses

I started selling automations to small businesses after I got tired of manually copying website form submissions into a spreadsheet. The first one I sold was a lead-capture pipeline for a local HVAC company. They were losing inquiries because no one followed up on weekend submissions. I charged $800 to build it and $150 per month to keep it running. That single client paid for my entire automation stack for the year.

Here is how I did it, the exact tools I use, and where the model breaks down.

## The Offer That Actually Sells

Local business owners do not care about "workflow orchestration." They care about leads not falling through the cracks. I sell one specific outcome: when a potential customer submits a form on their website, the business owner gets a text message within one minute, and the lead is entered into a dashboard where it cannot be ignored.

The stack I use for this:

- **Make** (formerly Integromat) for the workflow logic
- **Airtable** as the lead database
- **Gmail** or **Outlook** for outreach
- **Hunter.io** or **Apollo.io** for finding contact information
- **Typeform** or **Gravity Forms** for the intake form
- **Twilio** for SMS notifications

Total monthly tool cost for me: about $90. I pass none of that directly to the client; it is baked into my pricing.

## A Concrete Build Example

I will walk through the exact automation I built for a dental office. It took me six hours the first time. Now I can deploy a version of it in about two hours.

**Step 1: Capture the lead**
The client’s website uses a contact form. When someone hits submit, the form sends a webhook to Make. I map the name, email, phone number, and message into Make variables.

**Step 2: Enrich the data**
If the lead provided an email but no phone number, I run it through Hunter.io to find a direct line. If they provided neither, I use Apollo.io to look up the business domain and pull the best available contact. I write the enriched data back into the Make scenario.

**Step 3: Store the lead**
I create a record in an Airtable base with fields for status (New, Contacted, Qualified, Lost), source, date of submission, and assigned owner. Airtable gives the client a visual kanban board they can open on their phone.

**Step 4: Notify the owner**
Make sends an SMS through Twilio to the business owner: “New lead: Jane Smith, jane@email.com, needs a cleaning next week. Open Airtable to respond.” I also post a message to a Slack channel if the team uses one.

**Step 5: Follow up automatically**
If the lead status in Airtable is still “New” after 24 hours, Make triggers a Gmail draft to the owner reminding them to follow up. After 72 hours with no status change, it sends a second reminder. This is the part clients pay for, because most small businesses lose leads to slow response times, not to a lack of leads.

## Pricing and Numbers

I charge two ways:

- **Setup fee:** $600 to $1,200, depending on complexity. A simple form-to-Airtable pipeline is on the low end. Adding SMS enrichment and multi-step follow-ups pushes it higher.
- **Maintenance:** $100 to $250 per month. This covers monitoring the Make scenarios, fixing broken API connections, and adjusting the follow-up logic as the client’s process changes.

I currently manage four active automations. That brings in roughly $1,400 in recurring maintenance plus occasional setup projects. It
