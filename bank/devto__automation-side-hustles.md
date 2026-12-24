# Automation side hustles

# How I Turned Automation Into a Steady Side Hustle

I started doing automation work as a side hustle almost by accident. A friend asked if I could move leads from a contact form into his CRM without him copy-pasting every morning. I built a Zapier flow in about two hours, charged him $150, and realized there were hundreds of small businesses drowning in repetitive clicks.

Here's how the model works, what it actually pays, and the part nobody warns you about.

## The Core Offer

The pitch is simple: "I stop you from doing repetitive work." Not "I build integrations" — clients don't care about integrations. They care that their Tuesday stops disappearing into copy-pasting.

My standard deliverable is a documented automation plus a 30-minute walkthrough. I price it as a flat project, not hourly, because hourly rewards slowness. Typical range: $300 to $1,500 per flow depending on complexity. A simple two-app connection (form to sheet to email) is $300. A multi-branch workflow with error handling and a retry queue is closer to $1,500.

## Tools I Actually Use

- **Zapier** for clients who want something they can poke at themselves. The UI is friendly, the billing is theirs, and I hand over ownership at the end.
- **Make** when I need branching logic, arrays, or anything Zapier's task model makes expensive. A single Make scenario can replace five Zaps.
- **n8n** (self-hosted) for clients with sensitive data or tight budgets. I host it on a $6/month VPS and charge a small monthly maintenance fee.
- **Python + Playwright** for anything the no-code tools can't reach — legacy portals, scraping, anything behind a login.

I keep a personal "component library" of reusable sub-flows: Slack alerts, CSV parsing, retry-with-backoff, dedup checks. Each new project pulls from it, so my effective hourly rate climbs even as prices stay fair.

## Finding Clients

I don't run ads. Three channels have worked:

1. **Local service businesses** — plumbers, dentists, real estate agents. They have money, no IT staff, and obvious pain points. I literally walked into offices. "What do you do every morning that you hate?" got me my first five clients.
2. **Upwork and Fiverr**, but only with a narrow niche. "Zapier automation for real estate" beats "automation expert." Specific beats broad.
3. **Referrals from accountants and bookkeepers**. They see every client's messy process. A 10% referral fee turned three accountants into my best lead source.

Cold email worked terribly for me. The conversion was maybe 1 in 80. In-person and warm intros converted 1 in 4.

## A Real Example

A property manager had tenants emailing maintenance requests. Staff read emails, logged them in a spreadsheet, then created tickets in their work-order system. About 40 minutes per day.

I built: email parser → Airtable record → work-order API ticket → Slack ping to the assigned tech → confirmation email to tenant. Two days of work. Charged $900. She saved roughly 15 hours a month. That math is why this sells.

## The Honest Limitation

Here's what the tutorials skip: **automations break, and you become the on-call engineer.**

APIs change field names. Zapier updates a node. A client renames a spreadsheet column at 2 PM and everything downstream silently fails. If you sold a one-time build with no maintenance agreement, you'll eat that fix for free or lose the relationship.

My fix: every project includes a 30-day bug-fix window, then an optional $40/month "care plan" covering monitoring and small tweaks. About 60% of clients take it. The ones who don't usually come back six months later paying emergency rates, which is fine but awkward.

The other trap is scope creep. "While you're in there, can you also..." will eat your margin. I write the exact trigger, exact apps, and exact output into the contract before touching anything.

## Numbers

- First six months: roughly $4,200 total, mostly small $200-$400 jobs
- After niching down to property management and real estate: $1,800-$3,500 per month, 8-15 hours of actual work
- Maintenance revenue now covers about 40% of monthly income

It's not passive. It's semi-passive with an annoying tail of support. But the margins are real, the demand is everywhere, and most of your competitors are generalists who don't return calls. Pick one industry, learn its boring workflows, and you'll have more work than you want.
