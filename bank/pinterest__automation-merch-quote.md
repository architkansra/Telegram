# Automation merch quote

# How I Automated Merch Quotes So I Stop Chasing Suppliers

I run a small merch operation, and for a long time the slowest part of every order was getting quotes. I'd email three or four suppliers, wait two days, get three different PDFs formatted three different ways, and then spend an hour normalizing them in a spreadsheet. Quotes on a $400 hoodie run shouldn't take longer than the design.

So I built a small automation that turns a single form submission into a normalized quote comparison. It's not fancy. It's a Google Form feeding a Google Sheet, with a Zapier trigger that emails a templated RFQ to my supplier list and a small Apps Script that parses replies. Total build time was an afternoon. It saves me roughly four hours per sourcing round.

## The Workflow

**Step 1 — One intake form, one source of truth.** I made a Google Form with seven fields: product type, quantity, fabric/color, decoration method (embroidery, screen print, DTG, sublimation), ship-to ZIP, needed-by date, and notes. Every quote request starts here. No more "hey did you send that hoodie spec?" Slack messages. The form writes to a sheet called `RFQ Log`, one row per submission, with a unique ID like `RFQ-042`.

**Step 2 — Auto-dispatch to suppliers.** A Zapier zap fires on new row. It sends my RFQ template to a fixed list of four suppliers via email, CCing me. The template is a plain-text table with the same seven fields plus a "reply with unit price, setup fee, freight, and lead time" instruction. Plain text matters — my suppliers' inboxes are full of HTML quote forms they ignore. I got better response rates the moment I switched to text.

**Step 3 — Parsing replies.** This is the part that needed code. Supplier replies land in a dedicated Gmail label `quotes-in`. An Apps Script runs every two hours, reads unread threads in that label, and uses regex to extract four numbers: unit price, setup fee, freight, and lead time in days. It writes them to a `Quotes` sheet keyed by `RFQ ID` (which suppliers are now trained to include in the subject line; I put it right in the template).

**Step 4 — Comparison view.** A second sheet, `Compare`, uses `QUERY` and `VLOOKUP` to pull all quotes for a given RFQ ID side by side, sorted by total landed cost (unit × qty + setup + freight). I added a column for `effective unit cost` because a low unit price with a $150 setup fee loses to a slightly higher unit price with no setup at small quantities. That column alone changed which supplier I picked on about a third of orders.

## The Numbers

On a typical hoodie order of 24 units, the spread between my cheapest and most expensive supplier is usually $3–$5 per unit landed. On a 200-unit run that's a thousand dollars. Before automation I was picking based on whoever replied first. Now I pick based on the `Compare` sheet, and I have the data to push back: "your freight is $40 above the next quote — can we split-ship?"

Response rate from suppliers went from "maybe two of four in three days" to "three of four within 24 hours" after I standardized the template. Familiarity lowers friction. They know exactly what I want and where to type it.

## The Honest Limitation

The regex parser breaks about once a month. A supplier decides to format their reply as a prose paragraph instead of the table, or they quote in a currency other than USD, or they bury the freight inside a line like "all-in including delivery." When that happens the row comes back half-populated and I fill it in manually — about ten minutes. I could build a smarter parser with an LLM call, and I've tested it, but the accuracy gain didn't justify adding a paid API step to a workflow that's already saving me four hours. The parser fails loudly (empty cells are obvious), so I catch errors fast. A silent failure would be the real problem.

## If You Want to Build This

Start smaller than I did. Skip the parsing step entirely at first — just automate the intake form and the templated email dispatch. That alone removes the "did I send this RFQ?" problem. Add parsing only after you've watched a month of real supplier replies and know their actual formatting habits. Otherwise you'll write regex for formats nobody uses.

Tools: Google Forms, Google Sheets, Zapier (free tier handles my volume, ~15 RFQs/month), Apps Script (free), Gmail. Total monthly cost: $0. The thing that actually took the longest wasn't the tech — it was writing the RFQ template suppliers would actually reply to in a parseable way. Spend an hour on that template before touching any automation.
