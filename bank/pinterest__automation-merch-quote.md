# Automation merch quote

# Automating Merch Quotes: How I Cut Quote Time from Hours to Minutes

Before I automated the process, quoting merchandise for new clients ate most of my mornings. A single request meant opening three supplier portals, copying unit costs into a spreadsheet, adding decoration fees, and emailing a PDF. On busy days that was easily four hours of repetitive work.

Now I run the same flow in under five minutes.

## The bottleneck

The slow part was never the math. It was hunting for blanks, checking minimums, and re-entering the same client details. Every quote needed five pieces of data: product style, quantity, decoration method, shipping zone, and turnaround. I was retyping all five every time.

## What I automated

I built a simple pipeline that turns a form submission into a priced quote without me touching it.

1. **Intake form** — A short Google Form collects the five data points. Clients pick from dropdowns instead of typing free text, which keeps the inputs clean.
2. **Lookup sheet** — A Google Sheet holds my cost table: blank cost, print cost, embroidery cost, and shipping by zone. Each row is keyed by style number.
3. **Quote generator** — An Apps Script reads the form response, looks up costs, applies my markup, and writes a formatted quote into a Google Doc template.
4. **Delivery** — The script emails the PDF to the client and logs the quote in my CRM tab.

## Tools I used

- Google Forms + Sheets + Docs (free)
- Google Apps Script
