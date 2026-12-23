# Automation merch quote

# How I Automated Merch Quote Requests (And Cut My Turnaround Time in Half)

I sell custom merchandise for events and small brands. For years, getting a production quote meant emailing three or four suppliers, waiting two to four days, then comparing PDFs with different line-item formats. Every quote request ate 30 to 45 minutes of my time, and I was doing five or six a week.

I fixed it by turning the whole thing into a one-form process that auto-generates a request packet and routes it to my supplier panel.

## The Setup

I use a simple Airtable form as the intake. Fields: item type (tee, hoodie, tote, mug, cap), quantity, print method (screen, DTG, embroidery, sublimation), number of colors, print locations (front, back, sleeve), ship-to zip, and deadline days. That's it. No free-text guessing.

Behind the form, an Airtable automation triggers on new submissions. It does three things:

1. **Calculates estimated cost bands.** I built a lookup table with my suppliers' published pricing tiers. The automation pulls unit price by item + quantity bracket and multiplies by quantity. It outputs a low/high range, not a single number, because supplier pricing varies.

2. **Generates a quote request PDF.** Using a template in DocuMerge (connected to Airtable), it fills in all specs, attaches a reference image if uploaded, and produces a clean one-page spec sheet. This is what goes to suppliers.

3. **Emails the packet to my panel.** I keep a supplier table with columns for categories they handle, MOQ, lead time, and email. The automation filters suppliers whose categories match the item type and sends the PDF to each, with a reply-by date set to 48 hours out.

## The Time Math

Before: 30-45 minutes per quote request, mostly copying specs between emails and chasing suppliers.

After: 6 minutes to fill the form (mostly because I still review specs before submitting), then zero follow-up until replies come in. Replies land in a shared inbox; I log them in Airtable with a one-click "add quote" button.

Total time per quote request dropped from ~38 minutes to ~12 minutes including logging. Across five requests a week, that's roughly 2.2 hours saved.

## The Supplier Side

Suppliers actually responded faster to the standardized packet than to my old emails. My guess: the spec sheet removes back-and-forth clarifying questions. I added a "questions?" line in the email template inviting them to call, and almost nobody does. Most just send price and lead time.

I keep three suppliers per category minimum so I always have comparison pricing. When one is slow, the others cover.

## The Honest Limitation

This system works great for repeat item types with standard specs. It breaks down for custom cut-and-sew or anything needing physical samples, because the form can't capture fabric weight, fit notes, or trim details well. For those, I still do manual quoting and usually add 3-5 days to my timeline. I also have to update the pricing lookup table every time a supplier revises their rate card, which is quarterly work I do not enjoy.

## If You're Starting From Scratch

Start with just the form and the email routing. Skip the cost calculator until you have 20+ submissions to calibrate against. The calculator is nice but it's the part that drifts out of date. The form and the standardized spec sheet are where 80% of the time savings live.
