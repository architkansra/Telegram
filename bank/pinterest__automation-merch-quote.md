# Automation merch quote

# How I Automated Merch Quote Requests and Cut Turnaround From 5 Days to 4 Hours

I run a small merch operation that fulfills custom print-on-demand orders for creators and brands. For the first two years, every order started the same way: I'd email three to five suppliers with quantity, garment type, print placement, and Pantone codes, then wait. Average turnaround was 4.5 days. Some suppliers replied in 2 hours, others took a full week. By the time I had comparable quotes, the client had often lost patience or the trend window had closed.

After watching that cycle repeat roughly 60 times, I built an automated quote intake system using tools I already paid for. Here's the exact setup.

## The Problem With Manual RFQs

Manual requests for quotes fail in three predictable ways:

1. **Incomplete spec sheets.** Half the time I forgot to include bleed dimensions or thread color, which triggered a back-and-forth email chain.
2. **Inconsistent supplier comparison.** One supplier quoted per-unit, another quoted total with setup fees buried in line 4. I'd spend 20 minutes normalizing spreadsheets.
3. **No audit trail.** When a client asked "why did you pick this vendor?" I had to dig through email threads.

## The Automated Workflow

I use a simple stack: Airtable as the database, Zapier as the glue, and a shared form as the client-facing entry point. Total monthly cost is $47 — $20 for Airtable Pro and $27 for Zapier Starter.

### Step 1: Standardized Intake Form

I built an Airtable form with 12 required fields:

- Product type (dropdown: tee, hoodie, hat, tote, mug)
- Quantity (number)
- Print method (screen print, DTG, embroidery, sublimation)
- Garment color(s)
- Print locations (front, back, sleeve, hem tag)
- Artwork dimensions in inches
- Pantone or hex color codes
- Deadline date
- Budget ceiling
- Shipping destination zip
- Contact email
- Notes

The form is public-facing. Clients fill it out once. No more "what size is your logo?" emails.

### Step 2: Automated Supplier Dispatch

When a form submission lands in Airtable, a Zapier workflow triggers with three actions:

1. **Filter check.** If quantity is under 24, route to DTG suppliers only. If over 500, route to wholesale screen printers. This prevents sending a 50-piece order to a factory with a 1,000-unit minimum.
2. **Email dispatch.** Zapier sends a formatted RFQ email to 4 predetermined suppliers based on the filter logic. The email pulls every field from Airtable into a clean template with the subject line: `RFQ #[record ID] – [product] x [quantity]`.
3. **Slack notification.** A message posts to my `#quotes` channel with a link to the Airtable record and a countdown based on the deadline.

### Step 3: Quote Normalization

This is where most people give up. Suppliers reply in whatever format they want. I handle this with a second Airtable table called "Quotes Received."

I created a Zapier email parser that watches my inbox for replies from the 4 supplier domains. When a reply arrives, Zapier extracts the sender address, subject line (which contains the RFQ number), and body text, then creates a new record in the Quotes table linked to the original request.

I manually enter the actual quoted price, lead time, and any notes into 3 fields. Takes about 90 seconds per quote. Not fully automated — and that's intentional. Prices come in messy formats (per-unit, tiered, with setup fees) and I've found human normalization is faster than building fragile parsing rules.

### Step 4: Comparison Dashboard

Airtable's interface designer gives me a Kanban view grouped by RFQ. Each card shows the original request, and clicking into it reveals all received quotes side by side. I added a formula field that calculates `effective unit cost` including setup fees and shipping, so comparison is apples-to-apples.

When I select a winning quote, a final Zap marks the record as "Awarded," emails the supplier a confirmation, and creates a production order record in a separate Airtable base.

## The Numbers After 6 Months

- Average quote turnaround dropped from 4.5 days to roughly 4 hours (most suppliers reply within an hour once they see a complete spec).
- I spend about 15 minutes per RFQ instead of 45.
- Error rate on spec sheets dropped to near zero — required fields enforce completeness.
- I've handled 94 RFQs through this system.

## One Honest Limitation

The system breaks down when a client's artwork isn't print-ready. The intake form collects dimensions and color codes, but it can't evaluate file quality. I still manually review every uploaded file for resolution, vector format, and color profile. About 30% of submissions require an artwork revision round before they can be quoted, and that step lives entirely outside the automation. If I were starting over, I'd add an automated file validation layer — but for now, that's the piece I handle by hand.

If you're processing more than 15 merch quotes a month and still doing it over email, this setup pays for itself within the first week. The real win isn't speed — it's that nothing falls through the cracks.
