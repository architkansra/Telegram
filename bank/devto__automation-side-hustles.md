# Automation side hustles

# Automation Side Hustles: What Actually Pays (and What Doesn't)

I started building automation for other people's businesses after spending two years automating my own boring workflows. The first paid job was a Shopify store owner who needed order data synced to a Google Sheet and then emailed to his warehouse team every morning. I charged $150. It took me four hours. He came back six weeks later asking for three more automations. That's the shape of this work: small, unglamorous, recurring.

Most articles about automation side hustles list Zapier, Make, and n8n as if the tool is the business. The tool is not the business. The business is being the person who sits with a small business owner, watches them do something tedious for twenty minutes, and says "I can make that disappear."

## Three models that actually generate income

**1. One-off build fees ($150–$1,200 per automation).** A client describes a workflow. You build it, document it, hand over credentials, and leave. Good for cash flow, bad for compounding. Average build for me takes 3–6 hours once requirements are clear.

**2. Monthly retainer maintenance ($75–$300/month).** The automation breaks because APIs change, columns shift, or the client adds a new step. You charge a flat monthly fee to keep things running and make small tweaks. This is where the money stabilizes. Five retainer clients at $150/month is $750/month for roughly two hours of work weekly.

**3. Productized templates ($29–$99 each).** You build a reusable workflow for a common pain point—say, syncing Calendly bookings into a CRM with a follow-up email sequence—and sell it on Gumroad or your own site. Volume is unpredictable. I've made $40 in a month and $800 in another from the same template.

## The stack I actually use

- **Make.com** for most client work. Visual, clients can read the scenario, and the error handling is better than Zapier for complex branches.
- **Zapier** only when the client already has an account or needs a single simple trigger-action.
- **n8n** self-hosted for clients with data privacy concerns or when a client wants to own the infrastructure. More setup, more maintenance on me.
- **Google Sheets / Airtable** as the "database" for 80% of small business automations. Don't over-engineer with Postgres for a florist.
- **Loom** for handover. I record a 5-minute walkthrough of every build. Cuts support questions by roughly half.

## Finding the first five clients

I did not run ads. I did three things:

1. **Cold outreach to niche operators.** I picked one vertical—real estate agents—and sent 40 short emails offering to automate their lead follow-up. Two replied. One became a $400 build plus $100/month retainer. Hyper-specific beats broad.

2. **Upwork, but filtered.** I ignored "zapier expert" listings paying $15/hour. I filtered for jobs mentioning a specific tool integration problem and bid with a Loom video showing a similar build. Win rate went from ~5% to ~20%.

3. **Referrals from bookkeepers and VAs.** Bookkeepers see every tedious process their clients do. I offered 20% referral fees. Three of my five retainer clients came this way.

## Pricing honestly

I undercharged for the first year. $75 for a build that took four hours felt fine until I realized I was earning less than minimum wage after revisions. My current floor is $150 for any build, and I quote in ranges based on complexity: simple (single trigger, single action) $150–$250; medium (branching, multiple apps, error handling) $400–$700; complex (multi-step with data transformation) $900–$1,500.

Retainers are priced by estimated monthly maintenance, not by value of the automation. A broken automation that costs the client $5,000 in missed orders is still $100/month to maintain.

## The limitation nobody mentions

The honest trade-off: you are on call for other people's broken processes. An API changes on a Tuesday night and your client's orders stop syncing. Their business is down. You are the one who gets the panicked message. Retainers help, but they don't fully cover the stress of being the single point of failure for someone's revenue.

The other catch: scope creep is constant. "While you're in there, can you also..." is the sentence that eats your margin. I now write a one-page scope document before any build, listing exactly what triggers, what actions, and what is explicitly out of scope. It takes ten minutes and saves hours.

## If you're starting this week

Pick one
