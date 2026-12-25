# Automation merch quote

# Automating Merch Quotes: How I Cut Quote Time From 45 Minutes to 90 Seconds

I run a small custom-merch shop that does roughly 80 to 120 quotes per week for t-shirts, mugs, tote bags, and embroidered caps. For the first two years, every quote was hand-built in a spreadsheet: pull the blank cost, add decoration cost, add setup, add margin, format it, email it. Average time per quote was 45 minutes because customers always came back with "what if we do 50 instead of 100?" and I'd rebuild it.

I now generate quotes in about 90 seconds. Here is exactly what I automated, what I kept manual, and the one trade-off I still live with.

## The Problem Was Not Math

The math was easy. The problem was inconsistency. On a busy Monday I'd forget to add the $18 screen-print setup fee. On a Friday afternoon I'd round margin down to "close the deal." Quotes varied by 5-8% depending on my mood and memory, and I had no paper trail when a customer questioned a number three months later.

## The Stack I Use

I'm not a developer. I use three tools:

- **Google Sheets** as the master price database. One row per blank item, columns for base cost, decoration method, tiered pricing (1-24, 25-49, 50-99, 100+), setup fees, and minimum quantities.
- **Make.com** (formerly Integromat) as the glue. It watches a form submission, queries the sheet, calculates, and generates the quote.
- **PandaDoc** for the final document. It auto-fills a template with line items, terms, and a signature block.

Total cost: about $45 per month for Make plus PandaDoc. The sheet is free.

## The Quote Flow Step by Step

1. Customer fills a short form on my site: item type, quantity, decoration (screen print, embroidery, DTG), colors, and ship-to zip.
2. Make triggers. It looks up the blank cost from the sheet using a product ID.
3. It calculates decoration cost based on method and quantity tier. Screen print is $2.10 per unit at 1-24, dropping to $1.40 at 100+. Embroidery is $3.80 flat plus a $45 digitizing fee waived above 50 pieces.
4. It adds shipping using a flat-rate table by zip zone and weight bracket.
5. It applies my margin rule: cost times 1.85, then rounds up to the nearest $0.25.
6. It writes the result into PandaDoc, which emails the customer a branded PDF with a 14-day validity window.
7. Make logs the quote number, date, customer, and final price into a "Quote Log" tab so I have a searchable record.

## What I Kept Manual

Three things I refused to automate:

- **Discounts.** Any price below the formula requires my personal approval. I can override in the sheet, but the system flags it in the log.
- **Complex art.** If a design has more than 6 colors or needs separations, the quote goes to a human. The form routes those to me automatically.
- **First-time customers with rush requests.** Anything under 7 business days goes through me so I can check supplier stock before promising.

## The Honest Trade-Off

Automation made me faster but it made me rigid. A customer who wants "something creative" no longer gets a tailored conversation from me at the quote stage. They get a number. I've lost a few deals because a human competitor walked them through options while I sent a PDF. I now compensate by calling every quote recipient within 24 hours of sending. The call, not the quote, is where I win the business.

## Numbers After 14 Months

- Average quote time: 90 seconds (down from 45 minutes)
- Quote-to-order conversion: 31% (up from 22%)
- Pricing errors: zero since launch
- Monthly software cost: $45
- Time recovered per week: roughly 9 hours

## If I Were Starting Over

I would build the price sheet first and run it manually for two weeks before connecting Make. I made the mistake of automating a broken pricing structure and had to rebuild the entire flow twice. Get the math right on paper. Then wire it up.

---

*Evergreen reference: automation-merch-quote-v1*
