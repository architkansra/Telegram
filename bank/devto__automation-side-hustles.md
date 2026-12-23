# Automation side hustles

# Building Automation Side Hustles That Actually Pay the Bills

I've built three automation side hustles over the past five years. Two failed quietly. One pays my mortgage. The difference wasn't the tech stack—it was understanding which problems people will actually pay to solve.

## The One That Works: Invoice Processing for Agencies

My winning hustle processes invoices for creative agencies. They get 50-200 PDFs monthly from contractors, each with different formats. Someone manually types line items into QuickBooks. I charge $2,000/month to automate it.

**The stack:**
- Python + pdfplumber for extraction
- Regex patterns trained on 3,000+ sample invoices
- Zapier webhook → QuickBooks API
- Google Sheets as the review queue (human-in-the-loop for exceptions)

**Reality check:** The first 40 invoices took 6 hours to configure. The next 3,000 took 20 minutes total. But I still spend 3 hours/month handling edge cases—handwritten notes, scanned receipts taped to pages, contractors who rename "hourly rate" to "day rate" inconsistently.

## The Two That Failed

**1. Real estate listing syndication.** Built a tool to push listings from MLS to Zillow, Trulia, Realtor.com automatically. Problem: MLS feeds require broker licenses and $500/month access fees. Agents won't pay $100/month for a tool that saves 15 minutes when they're already paying $500 for the data source.

**2. Etsy order → shipping label automation.** Seemed perfect—Etsy API, ShipStation API, done. Problem: Etsy sellers are price-sensitive. $29/month was "too expensive" for people making $300/month profit. Also, Etsy's API rate limits are brutal during holiday rushes.

## How I Find Buyers Now

I don't market "automation." I market **"I eliminate 15 hours of manual data entry per month for $2,000."**

My outreach template:
> "Hi [Name], I noticed your team processes ~100 contractor invoices monthly. I built a system that extracts line items from PDFs and pushes them to QuickBooks with 98% accuracy. Your bookkeeper reviews exceptions in a Google Sheet. Interested in a 2-week pilot?"

Three agencies said yes. Two converted to annual contracts.

## The Honest Trade-off

**You become the exception handler.** When the regex fails on a weird invoice format at 11 PM on a Sunday, the client texts you. Not the developer you might hire later—you. The first year, I averaged 4 "urgent" texts per month. Now it's 1-2. But it never hits zero.

If you want passive income, build a course. If you want recurring revenue that scales with your reputation, build automation—but accept that you're selling reliability, not code.

## Starting Point If You're New

1. **Shadow a bookkeeper or ops person for 4 hours.** Watch what they copy-paste. That's your product.
2. **Build the ugliest version that works.** My first version was a Jupyter notebook + manual CSV upload. The client didn't care.
3. **Charge monthly, not per-project.** Recurring revenue lets you invest in better tooling. Per-project makes you a consultant.
4. **Document every edge case.** That document becomes your moat—new competitors can't replicate 47 weird invoice formats.

The agencies don't pay for Python scripts. They pay for not hiring a part-time bookkeeper at $3,500/month. That math never changes.
