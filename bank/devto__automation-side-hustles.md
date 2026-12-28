# Automation side hustles

# Selling Small Automations as a Side Hustle

I started building paid automations for small businesses after I automated my own invoicing and realized other owners had the same problem. The first client paid me $350 to connect their website contact form to a Google Sheet, send a Slack alert, and generate a PDF invoice. It took me four hours to build and test. I have repeated that pattern with four more clients since then.

## The Offer That Sells

I do not sell "automation" as a vague concept. I sell one specific outcome: manual data entry disappears. The easiest entry point is moving information between two tools a business already uses.

Common examples I have built:

* Typeform lead intake into Airtable, then a Slack message to the sales owner
* Gmail attachments saved to Google Drive, then logged in a spreadsheet
* New Shopify orders added to a Google Sheet, then a text message sent to the fulfillment team

Each project follows the same shape: trigger, action, notification, and record. I charge a flat setup fee plus a small monthly maintenance retainer. My current pricing is $300 to $600 for setup and $50 per month for upkeep, depending on how many steps are involved.

## My Stack

I keep the tool list short so I do not spend time learning new platforms for every client.

* **Make** (formerly Integromat) for multi-step workflows with conditional logic
* **Zapier** for simple two-app connections when the client already has an account
* **Airtable** as a lightweight database when the client needs more structure than a spreadsheet
* **Google Sheets** when the client wants something they can open and edit themselves
* **PDF.co** or **Documint** for generating invoices and contracts from form data

I rarely write custom code. If I need something the no-code tools cannot handle, I use a short Python script with Selenium, but that is the exception.

## A Typical Build

Here is the exact workflow I use for a lead-intake automation:

1. **Discovery call.** I ask the client to show me exactly what they do when a new lead arrives. I write down every click, copy-paste, and notification.
2. **Map the flow.** I draw the steps on paper: form submission -> spreadsheet row -> Slack message -> email confirmation.
3. **Build in Make.** I connect the trigger module (webhook or form app), add the spreadsheet module, then add the notification module. I test with dummy data.
4. **Client handoff.** I record a five-minute Loom video showing how to turn it off and who to contact if it breaks.
5. **Maintenance.** I check the execution history once a week. If a module errors out, I fix it within one business day as part of the retainer.

One recent build had six modules and took three hours. The client pays $75 per month so I monitor it and fix broken connections when their form provider changes an API field.

## Honest Limitation

The biggest downside is that I am responsible for other people's processes. If a client changes their intake form, switches email providers, or adds a new approval step, the automation breaks. Those repairs are often unpaid because they fall outside the original scope, and they can eat up an evening that I planned for client work or rest. I mitigate this by writing very tight contracts that define exactly which apps and fields are covered, but breakage still happens.

## Getting Started

Pick one repetitive task you or someone you know does every week. Build it for free first. Document the time saved. Then offer the same thing to a local business for a flat fee. You do not need a certification, a large following, or a technical degree. You need one working example and the willingness to show it to someone who
