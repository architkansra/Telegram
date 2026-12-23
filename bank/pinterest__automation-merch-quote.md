# Automation merch quote

# How I Automated My Merch Quote Process (And Cut 6 Hours a Week)

I sell print-on-demand merch alongside a few physical products, and for the first year I was doing the dumb thing: emailing 4-6 suppliers every time I needed a quote, waiting 2-3 days, then transcribing their numbers into a spreadsheet by hand. It ate about six hours a week, most of it copy-paste work that should never have been done by a human.

Here's the system I built to replace it.

## The Problem With Manual Merch Quotes

A "merch quote" is just a unit cost at a given quantity, plus setup fees, shipping, and lead time. The reason it's painful is that every supplier formats it differently. One sends a PDF. One sends a Shopify-style cart link. One replies to your email with "yeah around $4.20 each at 500, plus $60 setup." Good luck comparing those in a spreadsheet.

The fix wasn't a single tool. It was a small pipeline.

## The Pipeline I Actually Use

**Step 1: One intake form.** I built a Google Form with six fields: product type (tee, hoodie, mug, tote, sticker), quantity tier (50, 100, 250, 500, 1000), print method, ink colors, shipping zip, and needed-by date. Every quote request starts here, including ones from clients.

**Step 2: Form → sheet via Apps Script.** A 30-line Google Apps Script fires on form submit, writes a normalized row to a "Quote Requests" tab, and creates a unique request ID like `QR-2024...` (I just use sequential numbers, honestly). That ID follows the request through every step.

**Step 3: Supplier routing.** I keep a "Suppliers" tab with columns: supplier name, email, supported products, MOQ, typical turnaround, and a "preferred for" tag (cheapest, fastest, best for small runs). A second script filters suppliers by product type and quantity, then drafts one email per supplier using Gmail's API. I review and hit send manually. I do NOT auto-send — I learned that the hard way when a templated email went to the wrong supplier with the wrong quantity.

**Step 4: Reply parsing with a cheap AI call.** This is the part that saved the most time. When replies come in, I paste them into a small form that hits the Anthropic API with a strict prompt: "Extract unit price, setup fee, shipping, lead time in days, and MOQ. Return JSON only." It gets it right about 90% of the time. The 10% it gets wrong are almost always replies where the supplier quoted a range ("$3.80-$4.10 depending on final art") — those I handle by hand.

**Step 5: Comparison view.** A final sheet tab pulls all parsed quotes for a request ID into a table sorted by total landed cost. I added a "best value" column that flags the lowest total cost and a "fastest" column. Decision takes about two minutes instead of an afternoon.

## The Numbers

- Setup time: about 8 hours one weekend.
- Time per quote request now: ~4 minutes (mostly reviewing supplier drafts and pasting replies).
- Suppliers I can realistically quote in one batch: 6-8.
- API cost for parsing: roughly $0.02 per quote batch. Negligible.

## One Honest Trade-Off

The pipeline is only as good as your supplier list. If you have 3 suppliers, automation saves you almost nothing — just email them. The system starts paying off at 6+ suppliers and especially when you're quoting across different product categories. Also: the AI parsing fails gracefully but not silently. When it can't extract a number, it returns `null` and I get an email. That's fine for me, but if you're quoting for clients with tight deadlines, a silent parse failure will eventually bite you. Build in a manual review step on anything client-facing.

## If I Were Starting Over

I'd skip the Google Form and use a Notion database with a webhook — the form UX is clunky on mobile. I'd also add a "last quoted" column to the supplier tab so I know when pricing is stale. Beyond that, the boring version of this — one intake form, one sheet, one script — beats every fancy tool I tried. I tested three quote-management SaaS products in this space. All of them wanted me to move suppliers into their directory. None of my suppliers wanted to be in anyone's directory. That ended the trial.
