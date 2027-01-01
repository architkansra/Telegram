# Automation side hustles

# Selling Small Automations to Local Service Businesses

I started by automating one task for a local window-cleaning business: when a customer filled out a Typeform, the system added a row to Google Sheets, sent a confirmation email through Gmail, and posted a message to a Slack channel the owner checked every morning. I charged $350 for the setup and $50 per month for maintenance. That single client covered my Zapier Professional plan and left enough profit to register a second domain.

Here is how I built the side hustle, tool by tool.

## The Offer

I did not sell "automation." I sold a specific outcome: no more manual data entry after a new lead comes in. Local service businesses—window cleaners, carpet installers, HVAC technicians—usually collect leads through a website form or a text message, then someone copies that information into a spreadsheet or a calendar by hand. That copying takes 10 to 15 minutes per lead. If a business gets 20 leads a week, that is five hours of admin work every month.

I positioned the fix as: lead arrives, spreadsheet updates, owner gets notified, customer gets a confirmation. No manual typing.

## The Stack

I used three tools repeatedly across different clients:

- **Typeform** for the intake form. It looks clean on mobile and sends structured data to the next step.
- **Zapier** for the glue. A free account handles simple one-step flows; the Professional plan is necessary once you need multi-step Zaps or filters.
- **Google Sheets** as the lightweight database. It is free, easy to share with clients, and requires zero SQL knowledge.

Later I added **Make** for scenarios that needed conditional branching without paying for premium Zapier tasks, and **Airtable** when a client outgrew the row limits of a single spreadsheet.

## A Typical Build

1. **Interview the client.** I ask them to show me exactly what they do after a new customer contacts them. I watch them type into a spreadsheet or open a calendar app. I write down every manual step.
2. **Map the flow.** I draw three boxes: trigger, action, notification. For example, new Typeform submission → create Google Sheets row → send Gmail template → post Slack message.
3. **Build in a sandbox.** I create a test Typeform, connect it to a dummy spreadsheet, and run the Zap five times with fake data. I check that timestamps, email addresses, and phone numbers land in the correct columns.
4. **Handoff.** I transfer ownership of the Zapier account or add the client as an admin. I record a three-minute Loom video showing where to find the logs if a lead stops appearing.
5. **Charge.** Setup fees range from $250 to $600 depending on complexity. Maintenance runs $40 to $80 per month, which covers monitoring and minor edits.

## Pricing Reality

My first three clients paid under $300 total because I underestimated the time spent debugging email formatting and spreadsheet permissions. After that, I raised setup fees to $400 minimum and required a two-month maintenance commitment upfront. Recurring revenue is the only reason the side hustle survives slow months; one-time setup fees create feast-or-famine cash flow.

## The Trade-Off

The honest limitation is client dependency. If a business changes its website, switches to a different CRM, or stops checking Slack, the automation breaks and the client cancels. You are not selling software you own; you are selling a bridge between tools the client controls. When the client changes a tool, your income can disappear overnight without warning.

If you start this, pick one narrow niche, build the same automation three times, and only then expand to new tools. Repetition is what turns a custom project into
