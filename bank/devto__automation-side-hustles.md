# Automation side hustles

# I Built Three Automation Side Hustles — Here's What Actually Paid

I didn't start these as a grand business plan. I started because I kept doing the same boring task twice a week: copying form submissions into a spreadsheet, then sending the same follow-up email. After automating that for myself, I realized other people were paying for exactly that kind of relief.

Here are the three automation side hustles that brought in real money, what I charged, and where I wasted time.

## 1. Lead Intake Cleanup for Small Service Businesses

This was the easiest to sell because the pain is visible. A plumber, consultant, or photographer gets inquiries from a website form, Instagram DMs, and email. Half go missing. The ones that arrive get copied into a spreadsheet by hand.

**My deliverable:** one form, one spreadsheet, one notification system, one follow-up email.

**Tool stack:**

- Typeform for intake
- Zapier for routing
- Airtable for the pipeline
- Gmail for the auto-reply
- Slack for internal alerts

**Setup steps:**

1. Map the exact path a lead should take from submission to booked call.
2. Rebuild the form so every field is required and formatted consistently.
3. Create an Airtable base with columns for name, service, budget, source, status, and next action.
4. Build a Zap: new Typeform response -> create Airtable record -> send Gmail reply -> post Slack message.
5. Add a second Zap for status changes: when Airtable status becomes "Booked," send a calendar link.
6. Test with 20 fake submissions before handing it over.

**Pricing:** $250 setup plus $40 per month for monitoring and small changes.

The $40 monthly fee mattered more than the setup fee. Setup is one-time adrenaline. Maintenance is where the side hustle becomes predictable.

## 2. Invoice Reminder Automation for Freelancers

Freelancers don't usually want a full accounting system. They want to stop remembering to chase payments.

**My deliverable:** a Stripe-to-email reminder sequence with escalation.

**Tool stack:**

- Stripe for invoices
- Make for logic
- Gmail or a transactional email provider for messages
- Google Sheets for a simple dashboard

**Setup steps:**

1. Connect Stripe to Make and trigger on invoice creation.
2. Add a delay module that waits 7 days.
3. Check invoice status. If paid, stop.
4. If unpaid, send reminder one.
5. Wait another 7 days. If still unpaid, send reminder two with a slightly firmer tone.
6. Wait 7 more days. If still unpaid, send a final notice and create a task in a task manager.

**Pricing:** $150 setup, no monthly fee unless the client wanted reporting.

This one was lower margin but faster to build. I could finish one in an afternoon if the client's Stripe account was already organized. The trade-off was that clients often had messy invoice history, and cleaning that up was not automation work. I started charging separately for data cleanup.

## 3. Content Repurposing for Busy Founders

This was the highest effort and the most fragile. Founders wanted one long piece of writing turned into smaller posts without hiring a full-time social media person.

**My deliverable:** a semi-automated pipeline that drafts variants, not a magic content machine.

**Tool stack:**

- Google Docs for source material
- Make for orchestration
- A text generation API for drafts
- Buffer for scheduling
- Airtable for approvals

**Setup steps:**

1. Define 3-5 output formats: short post, thread, email snippet, and quote card caption.
2. Build a Make scenario that reads a new Google Doc, extracts sections, and sends structured prompts to the API.
3. Store every draft in Airtable with status "Needs review."
4. Require human approval before anything reaches Buffer.
5. Add a feedback loop: approved drafts update the prompt template for next time.

**Pricing:** $400 setup plus $75 per month.

I refused to sell this as fully automatic. The honest version includes a human review step because generated drafts still make tone mistakes. That limitation actually helped sales. Clients trusted the system more once I admitted it needed supervision.

## What Didn't Work

I tried selling "custom automations" with no niche. That pitch failed. People don't buy automations; they buy fewer missed leads, fewer late invoices, and fewer hours spent copying data.

I also tried hourly pricing. It made clients anxious and made me rushed. Fixed packages with a clear scope worked better.

## The Honest Limitation

The biggest risk is tool drift. Zapier changes a trigger. Airtable changes a field type. Stripe adds a webhook. An automation that worked perfectly can quietly stop working. I learned to build a simple monthly check: run 5 test records through each client's system and confirm the output. That 20-minute check saved me from discovering failures during a client's busy season.

## What I'd Do If Starting Again

Pick one niche and one painful workflow. Build it three times for three clients. Charge less for the first, charge normal for the second, charge more for the third. Keep the scope tight enough that you can support it without becoming a full-time agency.

Automation side hustles work best when you sell a boring, specific outcome. The money is not in cleverness. It is in reliability.
