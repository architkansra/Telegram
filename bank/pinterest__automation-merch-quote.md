# Automation merch quote

# How I Automated Merch Quotes and Stopped Chasing Suppliers

For two years I ran a small merch shop on the side. Custom t-shirts, hoodies, tote bags for local bands and small businesses. The work itself was fine. The quoting was not. Every order meant emailing three to five suppliers, waiting, comparing spreadsheets, and replying with numbers. A single quote cycle ate two hours, sometimes three if someone didn't answer the first email.

I now run the whole thing in about eight minutes. Here is the exact setup, what it cost, and the one trade-off I still live with.

## The Problem in Numbers

Average order size sat around $400 to $1,200. I was charging $25 to $60 for design and sourcing time bundled into the price. At two to three hours per quote, my effective hourly rate on sourcing was under minimum wage. Worse, I lost roughly one in four deals simply because my reply took longer than a competitor's. Speed was the entire bottleneck.

## The Stack I Built

Nothing fancy. Four tools, total monthly cost under $45.

**1. A Google Form intake (free).** Clients fill out item type, quantity, color, print method (DTG, screen print, embroidery), and shipping zip. I stopped taking quotes over DM. That alone cut back-and-forth by half.

**2. A Zapier automation ($19/month).** On form submit it fires three things: an email to my supplier list, a row in Airtable, and a Slack message to me. The email uses a template with the form fields dropped in. My suppliers get a structured request instead of my chaotic handwriting.

**3. Airtable ($10/month).** This is the brain. Columns: client name, item, quantity, supplier A quote, supplier B quote, supplier C quote, my markup, final quote sent, status. I built a formula column that calculates final price as (lowest supplier cost + shipping estimate) times 1.35. Markup is 35 percent because my niche tolerates it and I include design tweaks in that price.

**4. A quote PDF generator ($15/month, QuoteRoller-equivalent).** Pulls from Airtable via Zapier, sends a branded PDF to the client. They can accept or decline with a button. Accepted quotes trigger an invoice and move the row to "in production."

## The Supplier Side

I narrowed to three suppliers instead of five. One for DTG and blanks, one for screen print at volume (100+ units), one for embroidery. I negotiated net-15 terms with each by promising volume and paying on time for six months straight. Net-15 let me collect from clients before paying suppliers, which fixed my cash flow.

I asked each supplier for a simple price sheet in CSV. I loaded those into Airtable as lookup tables. When a quote comes in, I manually pick the supplier based on method and quantity, then enter their unit price. That part is still manual, and it takes about two minutes.

## The Honest Trade-Off

The limitation: the system assumes clients fill the form completely and accurately. Roughly 30 percent of submissions are missing the shipping zip or the print method. When that happens the automation still fires, the supplier email goes out half-baked, and I have to chase the client anyway. I tried adding required fields, but that killed conversion. So I accept the 30 percent and handle them manually. If you have a client base that hates forms, this setup will frustrate you. Mine tolerated it after I made the form mobile-friendly and cut it to seven questions.

## What Changed

Quote turnaround dropped from days to under an hour. Close rate went from roughly 60 percent to 78 percent. I raised prices 15 percent because the quote now looks professional and clients read polish as competence. Sourcing time per order is under ten minutes.

If you do this, start with the form and the Airtable table before touching Zapier. Get your data structure right first. Automating a messy process just makes the mess faster.
