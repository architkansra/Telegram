# Automation merch quote

# Automating Merch Quotes: How I Built a Quote Pipeline That Saves Me 6 Hours a Week

I run a small merch side business selling designs on POD platforms, and the part that drained me most wasn't design—it was chasing quotes. Every new SKU meant emails to three or four suppliers, waiting, comparing, and re-asking the same questions. I automated the quote-gathering step, and it cut roughly six hours a week down to about forty minutes of review.

## The Problem in Concrete Terms

For a single hoodie variant—say, a heavyweight fleece pullover in four sizes and two colors—I'd send quote requests to four suppliers. Each reply came back in different formats: one in PDF, one in spreadsheet, one buried in an email thread. Comparing landed cost per unit meant manual math every time. Across a catalog refresh of around fifteen SKUs, that was a full day of admin.

## What I Built

I use a simple stack: Google Forms as the intake, Zapier as the router, and Airtable as the comparison database. Suppliers don't need to change anything on their end.

**Step 1: Standardized intake form.** I built one Google Form that I send to every supplier. Fields: product type, material, color, sizes, quantity tiers (50 / 100 / 250 / 500), decoration method (DTG, screen print, embroidery), shipping destination ZIP, and turnaround needed. Every supplier gets the same form. No more back-and-forth clarifying questions.

**Step 2: Zapier parses replies into Airtable.** When a supplier emails a quote back, a Zapier trigger watches a dedicated Gmail label ("Merch Quotes"). It pulls the attached PDF or spreadsheet, extracts line items using a parser, and drops them into an Airtable base with columns for supplier, SKU, unit cost, setup fee, shipping, and turnaround days. I had to tweak the parser twice because two suppliers format quantities as "50+" instead of "50."

**Step 3: Airtable formula calculates landed cost.** A single formula column does: `(unit_cost * quantity) + setup_fee + shipping) / quantity`. I sort by that column descending. The cheapest supplier per quantity tier surfaces automatically.

**Step 4: Auto-email to myself.** A second Zap sends me a digest every time three or more quotes for the same SKU land in Airtable. That's my trigger to review and place the order.

## The Numbers

Before: ~6 hours/week across quote requests, follow-ups, and comparison spreadsheets.
After: ~40 minutes/week reviewing the digest and placing orders.
Setup time: one weekend, maybe ten hours total including testing.
Monthly tool cost: Zapier ($19.99) + Airtable ($20) = about $40/month. That pays for itself if I place even two orders a month.

## One Honest Trade-off

This works well for standard blanks from established suppliers. It breaks down with custom dye-sub, all-over print, or anything where the supplier needs to see the actual artwork before quoting. For those, I still do manual email. I tried automating that path with a file-upload field and it just created a backlog of unparseable replies. So the rule I follow: automate the repeatable 80%, keep the weird 20% manual.

## If You're Starting From Scratch

Start with just the Google Form and Airtable—skip Zapier for the first two weeks. Have suppliers fill the form directly if they'll cooperate, or paste their email replies into a shared sheet yourself. You'll learn which fields actually matter before paying for automation. For me, "decoration method" turned out to be the field that eliminated 90% of clarifying emails, so that's the one I'd make required first.
