# Automation side hustles

# I Built 5 Automation Side Hustles. Here's What Actually Paid.

Two years ago I was spending Saturday afternoons clicking the same buttons my clients clicked all week. Copying rows from a form into a spreadsheet. Renaming files. Sending the same follow-up email. I figured out I could sell that repetition instead of donating it to my evenings.

This is the playbook I wish I'd had before I spent three months learning the wrong tools.

## The Model

Most automation side hustles are the same shape: a small business has a process that is boring, error-prone, and happens weekly. You build a system that runs it. You charge a setup fee plus a monthly maintenance retainer. The retainer is where the money is, because the setup is one-time and the retainer is recurring.

My numbers: setup fees range from $300 to $2,500. Retainers from $50 to $400/month. My best client has paid me $150/month for 14 months for a workflow that takes me about 20 minutes a quarter to maintain.

## Hustle 1: Lead Routing for Service Businesses

**The pain:** A plumber or roofer gets form submissions. Someone has to read them, decide who handles it, and email the right person. Half the time nobody replies within an hour, and the lead goes cold.

**The build:** Form (Typeform or the site's contact form) → Make (formerly Integromat) → parse the zip code and service type → route to the right technician's inbox via Gmail → log everything in Airtable → send an auto-reply to the customer with expected response time.

**Tools:** Make.com, Airtable, Gmail, Typeform.
**Setup fee:** $800–$1,500.
**Retainer:** $100–$200/month for monitoring and tweaks.

The tricky part is the zip code routing. I keep a lookup table in Airtable with each tech's service area. When the business adds a service area, I update the table, not the workflow.

## Hustle 2: Invoice and Receipt Filing

**The pain:** A freelancer or small shop gets PDFs emailed in. They sit in an inbox. At tax time someone spends a weekend sorting them.

**The build:** Gmail filter catches emails with attachments from known vendors → Make downloads the PDF → OCR via a service like Veryfi or Google's Document AI → rename file as `YYYY-MM-DD_Vendor_Amount.pdf` → upload to a Google Drive folder structure by month and category → add a row to a Google Sheet with vendor, amount, date, category.

**Tools:** Make, Google Drive, Google Sheets, Veryfi.
**Setup fee:** $500–$1,000.
**Retainer:** $50–$100/month.

Honest limitation: OCR is not perfect. Veryfi handles about 90% of my documents cleanly. The other 10% need a human glance, so I always build a "review" folder and a weekly digest email flagging low-confidence extractions. Pretending it's 100% accurate is how you lose a client.

## Hustle 3: Social Content Repurposing

**The pain:** A consultant writes one long newsletter a week. It dies in the inbox. They want it broken into LinkedIn posts, a tweet thread, and a short video script.

**The build:** New newsletter in their email tool → Make pulls the content → OpenAI API summarizes into 3 LinkedIn posts, a 6-tweet thread, and a 60-second script → drafts saved to Notion for approval → once approved, scheduled via Buffer.

**Tools:** Make, OpenAI API, Notion, Buffer.
**Setup fee:** $600–$1,200.
**Retainer:** $150–$300/month (content volume varies).

Trade-off: AI-generated drafts need editing. I'm explicit with clients that this saves them 80% of the time, not 100%. The approval step in Notion is non-negotiable. Anyone who skips it ends up publishing something embarrassing.

## Hustle 4: Client Onboarding Sequences

**The pain:** A coach signs a new client, then manually sends a welcome email, a contract, an intake form link, a calendar link for the kickoff, and a Slack channel invite. Takes 30 minutes per client and gets forgotten.

**The build:** Stripe payment succeeds → Make triggers → contract via DocuSign (or PandaDoc) → intake form via Typeform → calendar booking via Calendly → Slack channel created and client invited → welcome email sequence via their email tool.

**Tools:** Stripe, Make, DocuSign, Typeform, Calendly, Slack.
**Setup fee:** $1,000–$2,500.
**Retainer:** $100–$200/month.

This is the highest-value build because it touches six systems. The retainer is mostly "the client added a new package tier, can you add a branch."

## Hustle 5: E-commerce Inventory Alerts

**The pain:** A small shop sells on Shopify and restocks from a supplier. They manually check stock levels and place purchase orders. Things go out of stock.

**The build:** Shopify webhook on order placed → Make checks current inventory against a threshold in Google Sheets → if below threshold, draft a purchase order email to the supplier and a Slack alert to the owner → log everything.

**Tools:** Shopify, Make, Google Sheets, Gmail, Slack.
**Setup fee:** $700–$1,500.
**Retainer:** $75–$150/month.

## How I Find Clients

Three channels, in order of what worked:

1. **My own network first.** I messaged 20 people I already knew who ran small businesses. Three became clients within two weeks.
2. **Local service businesses.** Plumbers, cleaners, roofers, landscapers. They have money, boring processes, and no IT person. I walk in or call, ask "what's the most annoying admin task you do every week," and listen.
3. **Upwork, but only for the first two.** I bid on "Zapier" and "Make.com" jobs to build a portfolio and get reviews. Rates were lower, but two of those clients moved to retainers.

What did not work: cold email to random SaaS companies. They either have an ops team or they ignore you.

## The Tech Stack I'd Recommend Starting With

Don't learn five tools. Learn two and get good.

- **Make.com** over Zapier.
