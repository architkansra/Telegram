# Automation merch quote

# How I Automated Merch Quote Requests and Stopped Chasing Suppliers by Hand

Three years ago I was running a small merch line on the side. Every new product meant the same ritual: open a spreadsheet, email five suppliers, wait two days, copy their numbers into a comparison tab, realize I'd missed one, email again. The quotes themselves were fine. The process was eating about six hours a week for a side income that was supposed to be passive.

So I automated the quote stage. Not the design, not the ordering, just the quoting. That single change got me from six hours to roughly forty minutes a week, and most of that forty minutes is me actually looking at numbers instead of moving them between tabs.

Here's the exact setup.

## What I automated first

The biggest time sink wasn't the suppliers responding. It was me assembling the request in the first place. Every quote needed the same fields: product type, quantity tier, print location, number of colors, ship-to zip. I was typing these into supplier contact forms over and over.

So I built one intake form. A single Google Form with dropdowns for product type (tee, hoodie, mug, tote, cap), quantity tier (24, 48, 96, 144, 288), print method (screen print, DTG, embroidery, sublimation), and ship-to zip. The form writes to a Google Sheet. That sheet is the single source of truth for every quote I've ever run.

That alone cut the assembly time from about twenty minutes per request to under two.

## The routing layer

The sheet has a column called "suppliers to query." I keep a tab called Supplier Map with each vendor's contact email, their preferred quote format (some want a PDF spec, some want a plain email, one only takes a web form), and their typical turnaround in business days. A simple Zapier zap watches the main sheet for new rows and creates a Gmail draft for each supplier in the map, pre-filled with the product specs pulled from the intake row.

I used to think I needed a full API integration here. I didn't. Gmail drafts are enough because I still want to eyeball each message before sending. That's the one manual step I deliberately kept. Suppliers talk to each other in the same regional markets, and a slightly awkward auto-sent email can travel fast. The draft review takes me about thirty seconds per supplier.

## Parsing responses

This is where most people quit, because supplier quote emails are a mess. One sends a CSV attachment. One sends a PDF. One writes the price in the subject line and nothing else.

I built a second Google Sheet tab called Quote Log with columns: supplier, date received, unit price at each tier, setup fee, shipping, lead time, notes. When a reply comes in, I drop the numbers in by hand. I tried automating this with email parsing and it broke constantly on the PDFs. Manual entry of five to eight numbers per supplier takes about forty-five seconds. Across three to five suppliers per product that's under four minutes. That's the trade-off I accepted: I automate the boring assembly, I keep the messy human judgment step.

## The comparison view

The Quote Log feeds a pivot-style view: one row per product request, columns for each supplier's landed cost per unit at the 96-piece tier (my most common order size), sorted ascending. I also have a column for total landed cost including shipping, because a supplier who's cheaper per unit but charges forty dollars in freight loses to the one who's a dime more per piece with free shipping.

I set conditional formatting so anything within five percent of the lowest price highlights green. That stops me from agonizing over a two-dollar difference on a ninety-six-piece run, which is twenty-four dollars total, which is not worth my time.

## The reorder rule

Here's the part that actually saved money, not just time. I added a tab called History that logs every finalized order with supplier, product, quantity, unit price, and date. After about eight months of data I could see that two suppliers consistently beat everyone else on hoodies and one supplier was unbeatable on mugs but overpriced on tees. I now route by product type without re-quoting unless the order is unusually large or the spec is new.

That cut my quoting volume by about sixty percent. I only run a fresh quote cycle for new products, new print methods, or orders above two hundred units where the tier pricing might shift.

## Tools and cost

Google Forms, Google Sheets, Zapier on the starter plan, Gmail. Total monthly cost: about twenty dollars for Zapier. Everything else is free. Setup took one weekend, maybe ten hours total, most of which was building the Supplier Map and chasing down each vendor's preferred format.

## The honest limitation

This system works because I sell a small catalog of repeatable products. If you're running custom one-off jobs where every order has different specs, the intake form becomes a bottleneck instead of a helper, because you'll spend more time fighting the dropdowns than just emailing the supplier. I also wouldn't use this for anything where supplier relationships matter more than price, like a new product launch where you need a vendor who'll hold your hand through sampling. For that I still pick up the phone.

But for repeatable merch with known specs, automating the quote assembly and keeping the human judgment at the comparison stage is the right split. It's not fully automated and it shouldn't be. The automation's job is to make sure I'm comparing real numbers instead of hunting for them.
