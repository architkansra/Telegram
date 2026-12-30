# Automation side hustles

# The Unsexy Automation Side Hustle That Pays Me $350 Per Client

I don't build apps. I don't write code. I connect things.

That's the entire pitch when a small business owner asks what I do. I take the software they already pay for — their contact form, their CRM, their invoicing tool, their email — and I make them talk to each other so nobody on staff has to copy-paste between tabs.

It's not glamorous. Nobody has ever said "wow" at a dinner party when I explain it. But it's the most reliable side income I've built, because the customers are small businesses with money and a specific, annoying problem.

## What I actually sell

I sell "you will never manually enter a lead into your CRM again" as a productized service. Concretely: I charge a setup fee between $300 and $500 to build one automation workflow, plus $50 to $100 per month to keep it running and fix it when it breaks.

I'm not an engineer. I learned Zapier and Make (formerly Integromat) by reading their docs and breaking things on purpose. The skill ceiling is low. The trust ceiling — that is, how much a client trusts you with their lead flow — is the real moat, and that only comes from showing up when something breaks at 9pm.

## The tools

- **Make** for anything with branching logic, error handling, or more than three steps. Its visual router beats Zapier for complex flows.
- **Zapier** for one-step "if X then Y" jobs where the client wants to edit it themselves later. Zapier's UI is less intimidating to a non-technical owner.
- **Airtable** as the "database" for clients who outgrew Google Sheets but won't pay for a real CRM.
- **Google Sheets** as the reporting layer. Every client wants a spreadsheet. Give them one.
- **Calendly + Gmail + Stripe** is the holy trinity of small business plumbing. Learn those three deeply.

I deliberately don't touch custom code, webhooks I have to maintain, or anything hosted on a VPS. The whole point is that the client owns the accounts and I only touch the connectors.

## A real workflow, end to end

Take a one-person accounting firm I worked with. Before: a lead fills out a contact form on their site, someone on staff reads the email, types the name into QuickBooks, sends a welcome email, and books a call in Calendly. Four manual steps per lead, roughly 12 minutes each.

After:

1. Form submission (Typeform) triggers a scenario in Make.
2. Make creates a contact in QuickBooks and tags it "New Lead".
3. Make posts a message to a Slack channel: "New lead: [name], [email], [service requested]".
4. Make drafts — not sends — a welcome email in Gmail with the intake questions pre-filled, signature attached.
5. Make appends a row to a Google Sheet tracking lead source and date.

Total manual time: zero. The owner reviews the drafted email and hits send. That's the one human step I kept on purpose, because accountants want to approve wording before it goes to a prospect.

Build time: about four hours including testing. Billed at $400 setup. Maintenance retainer: $75/month.

## How I find clients

I don't cold email. I ask three questions of business owners I already know: "What do you type into two different programs more than once a day?" The ones who pause and sigh are my customers. The ones who say "nothing" are not, and I leave them alone.

My pipeline is almost entirely referrals from the first six clients. Each one has a friend who runs a similar business and has the same "I'm drowning in data entry" problem. I've never run an ad.

## Pricing that doesn't make me miserable

- Setup: $300–$500 per workflow, scoped to one clear outcome ("every form submission becomes a CRM contact and a Slack ping"). I do not quote hourly. Hourly makes clients watch the clock and makes me rush.
- Maintenance: $50–$100/month per client, covering monitoring, one revision per month, and break-fix. I cap revisions at one per
