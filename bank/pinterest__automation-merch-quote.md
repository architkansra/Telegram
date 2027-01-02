# Automation merch quote

# How I Automate My Merch Quote Workflow Without Losing the Human Touch

I get asked a lot about how I handle quote requests for custom merch designs on Pinterest-driven projects. The truth is, I was doing everything manually for the first several months — copy-pasting into email templates, hunting down mockup files, manually adjusting print dimensions — and I was burning 20–30 minutes per quote. That's unsustainable when you're running multiple design pipelines.

Here's the exact system I built to automate the quoting process while keeping the output feeling personal enough that clients actually respond.

## What "Merch Quote" Means in My Workflow

When I say quote, I mean the package a potential buyer receives before committing to a custom merch order. It includes:

- A preview mockup (flat lay or lifestyle composite)
- Itemized pricing (garment, print, shipping, setup)
- Turnaround estimate
- A short design rationale paragraph explaining the concept

This package is what converts a Pinterest click into a paying customer. If it looks generic or robotic, they bounce.

## My Automation Stack (5 Tools, Under $40/Month Total)

**1. Trello (Free)** — Intake board. Every quote request lands as a card with client info, product type, and design brief. I use a simple form linked from my landing page that pushes directly into the board via Trello's Power-Up automations.

**2. Canva Pro ($13/mo)** — Where all my mockup templates live. I created branded templates for each product category (t-shirts, tote bags, hoodies, stickers) with locked layers for placement guides.

**3. Printful or Printify** — Connected to my mockup workflow. When I finalize a design, I generate a product mockup through their API or bulk download feature. This gives me realistic photos without manual photoshopping.

**4. PandaDoc (Free tier)** — The quote document itself. I built a template with merge fields that pull client name, product details, and pricing automatically from a Google Sheet.

**5. Google Sheets + Zapier ($20/mo for 750 tasks)** — The connective tissue. When a Trello card moves to "Quote Ready" status, Zapier triggers PandaDoc to generate the document and emails it to the client.

## The Step-by-Step Flow

1. Client submits a request through my form (product type, quantity, design concept description).
2. Card appears on Trello board. I review, pick or create a design direction, and upload a rough concept to the card.
3. I open my Canva template for that product category, drop in the design, and swap the mockup through Printful's generator.
4. I write a 2–3 sentence design rationale directly into the Trello card's description field.
5. I tag the card "Quote Ready." Zapier fires.
6. PandaDoc pulls the client's info from my Google Sheet (which syncs from Trello), generates the PDF with mockup attached, and sends it via email.
7. Total time on my end: roughly 8–12 minutes per quote once the design concept is decided.

## The Trade-Off I Accept

The automation handles delivery and formatting, but I still hand-write the design rationale paragraph for every quote. I tested fully templated rationales using ChatGPT, and conversion rates dropped noticeably — clients could tell the language was flat. So I write those myself. It's the one part I refuse to automate because it's where my personality shows up, and that's what makes them choose me over a bulk marketplace listing.

Another limitation: if a client requests something unusual (embroidery, specialty fabrics, unusual quantities), the Zapier flow breaks and I have to jump into manual mode. I've accepted that roughly 1 in 5 quotes will need manual intervention. Building edge-case logic for every scenario wasn't worth the time investment.

## What I'd Do Differently

If I started over, I'd build the Google Sheet pricing calculator earlier. I winged pricing for the first two months and had to retroactively fix formulas when I realized my sticker margins were off by 40%. Now I have a master sheet with cost-per-unit, shipping zones, and a markup multiplier that feeds directly into PandaDoc merge fields. It takes 15 minutes to maintain and saves me from pricing errors that eat profit.

The whole system pays for itself after roughly 3 quotes per month compared to the hours I used to spend on manual formatting and copy-paste work. For anyone running a Pinterest-driven merch business, the setup is about a full working day to configure. After that, it runs quietly in the background.
