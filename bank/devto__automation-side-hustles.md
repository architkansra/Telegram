# Automation side hustles

# Selling Automation Workflows as a Side Hustle

I started this side hustle after I built a workflow that copied new website form submissions into a Google Sheet and pinged a Slack channel. A friend paid me $250 to set it up for his landscaping business, and it took me about four hours. That was the first time I realized people will pay for the removal of manual copy-paste work.

I sell small automations to solo operators and very small teams. The most common requests are lead capture from Typeform or Gravity Forms into Airtable or HubSpot, invoice reminder sequences from Stripe to email, and product data syncing between Shopify and Google Sheets. None of these require custom software development. They require knowing how to connect two apps without a human typing in the middle.

My stack is deliberately boring. I use Make.com for most multi-step scenarios because the visual builder makes it easy to show a client exactly where data moves. For simpler two-app connections I use Zapier. Airtable acts as the lightweight database for clients who outgrow spreadsheets. When a client needs something the no-code tools cannot do, I write a small Python script and host it on a $5-per-month VPS, triggered by webhooks.

One project that illustrates the model: a local bookkeeper wanted new QuickBooks Online invoices copied into a client onboarding board in Trello, with a Slack notification if the invoice was over $5,000. I built it in Make using the QuickBooks and Trello modules plus a filter step. I charged $400 for the build and $90 per month for monitoring and fixes. The build took six hours spread across two days. The monthly retainer usually takes under thirty minutes unless something breaks.

Pricing follows a simple pattern I learned by undercharging early on. I charge a one-time setup fee plus a monthly maintenance retainer. Setup fees range from $250 to $800 depending on how many apps are involved and whether I need to write custom code. Retainers are usually $75 to $150 per month. I frame the retainer as "break-fix and minor changes," not unlimited support. If a client wants a new workflow built, that is a new project with a new setup fee.

Finding clients has worked best through accountants, bookkeepers, and virtual assistants. These people already have small business clients and hear complaints about manual data entry. I offer them a referral fee or a white-label arrangement where they resell the automation under their own brand. I have also picked up work from local business Facebook groups by answering "How do I..." questions with a short Loom video showing a possible fix, then offering to implement it.

The honest limitation is maintenance. APIs change, clients rename fields in their CRM, and a workflow that ran perfectly for six months can suddenly start duplicating records. I spend roughly one day every two weeks fixing automations I already built, and that time comes out of the retainer margin. A side hustle built on break-fix revenue can feel like treading water if you do not keep selling new builds to offset the support load.

If you want to start, pick one tool—Make or Zapier—and build one free automation for a friend or a local business. Document exactly what it does and how long it saved them. Charge for the second one. The hardest part is not the technology; it is convincing someone that paying $400 to save two hours a week is a good trade. Once you have one client who says yes, the rest gets easier.
