# Automation side hustles

# Automation Side Hustles: A Repeatable Service Model

I started selling small automations after I built one for my own consulting business. It took me four hours to set up and saved me six hours a month. A client saw it and paid me $800 to build the same thing for their sales team. That was the first side hustle. I have sold about a dozen similar micro-automations. Most take under a day to build and sell for between $400 and $1,200.

The secret is not selling automation. It is selling a boring business outcome: fewer missed leads, faster invoicing, or less manual data entry. Clients do not care about webhooks. They care that something happens without them remembering to do it.

## The stack I actually use

I keep the toolbox small. Every automation I sell runs on this combination:

- **Make.com** for the workflow logic. The free tier handles 1,000 operations per month, which is enough for most small business automations.
- **Google Sheets** as the lightweight database. It is easy for clients to edit and free to start.
- **Gmail** for outgoing messages. I draft emails rather than sending them automatically so a human can review before anything goes out.
- **Airtable** when a client needs a relational database instead of a flat sheet.
- **Slack** for internal notifications.
- **PDF.co** or similar for generating invoices and contracts from template data.

Total monthly tool cost for a simple setup usually stays under $30. I pass that cost to the client as a line item or absorb it into the setup fee.

## Three templates I sell repeatedly

### 1. New lead enrichment

A service business gets website form submissions but never has time to research the companies before calling.

**The setup:**
1. Form submissions land in a Google Sheet.
2. Make.com watches the sheet for new rows.
3. The scenario takes the email domain, looks up company size and industry, and writes the data back into adjacent columns.
4. A Slack message pings the sales channel with the enriched lead.
5. The salesperson calls the lead within the hour instead of researching first.

**What I charge:** $500 flat setup, $100 per month for monitoring and fixes.

### 2. Overdue invoice follow-up

A freelancer or agency forgets to chase unpaid invoices until they are 60 days late.

**The setup:**
1. A Google Sheet tracks invoice number, client email, amount due, and date sent.
2. Make.com runs once per day and flags anything unpaid after 14 days.
3. The automation drafts a polite follow-up email in Gmail with the invoice attached.
4. The owner reviews the draft and hits send.
5. The sheet logs the follow-up date so the same client does not get emailed twice in one week.

**What I charge:** $700 flat setup, $75 per month for maintenance.

### 3. Content repurposing

A consultant writes one long-form article per week and wants it turned into a newsletter, three LinkedIn posts, and a Twitter thread without manual copy-pasting.

**The setup:**
1. The article is published to a CMS or dropped into a Google Doc.
2. Make.com watches for new documents.
3. The scenario sends the text to an AI writing API with a prompt for each format.
4. Outputs are saved as drafts in a separate Google Sheet for review.
5. The owner copies and pastes into social platforms.

**What I charge:** $900 flat setup, $150 per month.

## Finding the first client

I do not find clients on automation marketplaces. I find them where the problem is visible: local service businesses, real estate teams, and solo consultants who
