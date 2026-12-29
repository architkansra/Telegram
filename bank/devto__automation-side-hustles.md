# Automation side hustles

# The Boring Automation Side Hustle That Quietly Pays My Rent

Most side hustle advice points you toward content creation, dropshipping, or some flavor of audience-building. I tried several of those. They ate months. The thing that actually stuck was selling small automations to small businesses — and the reason it stuck is that nobody in those businesses wants to learn how to do it themselves.

Here is what I do, what I charge, and how I find the work.

## What I Actually Sell

I do not sell "AI." I do not sell "digital transformation." I sell one specific outcome: a spreadsheet or form stops being touched by a human.

Examples from the last year:

- A real estate agent had a form on her site that emailed her leads. She manually copied each one into a Google Sheet, then into her CRM. I built a Make scenario that catches the form submission, enriches the phone number with a lookup, writes the row, and creates the CRM contact. Took me 90 minutes. I charged $400.
- A local HVAC company's office manager printed invoices from QuickBooks, scanned them, and emailed them to a bookkeeper. I connected QuickBooks to Gmail with a filter and naming convention. Two hours. $350.
- A tutoring center had tutors logging hours in a shared Google Sheet. The owner reconciled it against a master schedule every Friday. I wrote a small Python script with the gspread and pandas libraries that flags mismatches and emails a report. Half a day. $600.

Notice the pattern. None of these are impressive engineering. They are plumbing. That is the point — the buyer does not care about the elegance, they care that Friday afternoons are free again.

## The Tool Stack I Standardized On

I deliberately keep the stack small. Every new tool is a new thing I have to support at 11 PM when a client's automation breaks.

- **Make (formerly Integromat)** for visual workflows. Easier to hand off than Zapier, and the pricing is kinder on multi-step scenarios.
- **n8n** self-hosted on a $5/month VPS when a client has data I should not be sending through third-party servers, or when they want to avoid per-task pricing.
- **Python with pandas, requests, gspread** for anything with logic that visual builders handle poorly.
- **Airtable** as a lightweight database when a client outgrows Google Sheets but is not ready for a real backend.
- **Google Sheets** as the universal interface. Every small business already has one. I meet them there.

I avoid building custom frontends. If a client needs a UI, I point them at Softr or Glide on top of Airtable. That decision alone probably saved me 200 hours last year.

## How I Price

I stopped charging hourly after the first three projects. Hourly punishes me for being fast, and it makes the client nervous.

My current structure:

- **Fixed scope, fixed price.** I write a one-page scope: inputs, outputs, edge cases I will handle, edge cases I will not. $300 to $1,200 depending on complexity.
- **Monthly retainer for maintenance.** $75 to $150/month. This covers API key rotations, broken scenarios when a SaaS changes its schema, and small tweaks. About 60% of clients take it. This is where the predictable income lives.
- **No hourly work.** I quote a minimum of $250 even for trivial tasks because the sales and onboarding overhead is the same regardless.

Rough numbers: 4 to 6 new builds per month plus retainers has been landing me in the $2,500 to $4,000 range monthly, working evenings and one weekend day. Your market and your niche will move that number, but the shape of the math holds.

## How I Find Clients

I do not cold email. I do not run ads. I do two things.

**1. I hang out where small business owners complain.** Facebook groups for specific industries — real estate agents, independent gym owners, tutoring center operators. I read for two weeks before posting anything. When someone says "is there a way to automate X," I reply with a specific, free, partial answer. Not a pitch. Just the answer. About one in ten of those replies turns into a DM, and about half of those DMs turn into a paid project.

**2. I ask for referrals with a concrete script.** After a successful delivery, I send: "If you know another [industry] owner who spends Fridays doing [task I just automated], I'd be happy to do a free 20-minute audit call with them. No obligation." That line has generated more work than anything else I have tried.

## The Honest Limitation

Here is the part most automation content skips. The liability is real and unevenly distributed.

When I break a client's manual process, they stop knowing how it works. Six months later, when an API changes and the scenario fails silently, their business is affected before they notice. I have had a client's lead routing break for nine days before anyone flagged it, because the leads were just... not arriving, and nobody checked.

I now build three things into every project:

1. A failure notification that emails both of us when a run errors.
2. A monthly "health check" email listing run counts and any skipped records.
3. Documentation written for a non-technical person, stored in their Google Drive, not just mine.

Even with that, I keep the retainer cheap enough that clients feel comfortable keeping me on. The retainer is not really maintenance revenue. It is insurance against the day something breaks and they have no idea who to call.

## If You Want to Start

Do not buy a course. Do this instead:

1. Pick one industry you already understand. Real estate, fitness, tutoring, bookkeeping, e-commerce. The domain knowledge matters more than the tooling.
2. Find three people in that industry and ask what repetitive task eats their week. Listen for the phrase "I just do it manually."
3. Build the automation for one of them for free, in exchange for a testimonial and a referral.
4. Use that project as your case study. Price the next one at $300.

The first build will be clunky. Mine was embarrassing. But the client will not care, because their Friday is free, and that is the whole product.

The automation is not the value. The returned time is.
