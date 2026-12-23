# Automation side hustles

# The Boring Automation Side Hustle That Pays Better Than Anything I've Tried

Six months ago I stopped trying to build the next viral SaaS and started selling something deeply unsexy: I automate other people's boring work. Invoices that copy themselves between apps. Leads that route to the right rep without a human touching them. Weekly reports that assemble at 6 a.m. on Monday. Nothing clever. Nothing that would impress a hacker news thread. But it's the steadiest income I've ever had, and it started with one client paying me $300 to save them about four hours a week.

Here's the playbook I wish someone had handed me.

## The product isn't code, it's time

The first mental shift: clients don't want automation. They want their Tuesday afternoon back. Every pitch I do now leads with hours, not technology. "This saves your team six hours a week" lands. "I'll build a Zapier integration with a webhook trigger and a conditional branch" gets a blank stare and a polite "we'll think about it."

So I stopped selling features and started selling time. I ask one question on the first call: "Walk me through the most annoying task you did this week." Nine times out of ten it's a copy-paste job between two tools that don't talk to each other. That's the project.

## The stack I actually use

I tried to be tool-agnostic and it cost me weeks. Now I have a boring default stack and I deviate only when forced:

- **Make.com** for most visual workflows. The scenario builder is the fastest way to sketch something a client can actually see during a demo. I keep every client on their own Make org so credentials stay isolated.
- **n8n** (self-hosted on a $6/month VPS) for anything with sensitive data or high volume. One client pushes about 40,000 rows a month through a single workflow; Make's pricing would have eaten the margin.
- **Playwright** for the genuinely ugly stuff. Legacy portals with no API, government sites, old accounting software. I write a small Node script, wrap it in a Docker container, and trigger it from n8n on a cron.
- **Airtable or Baserow** as the lightweight database when the client has no CRM worth the name.
- **Slack + email** for the human-in-the-loop steps. Someone has to approve a refund or a high-value quote. I put a button in a Slack message instead of pretending the whole thing can be unattended.

Notice what's missing: custom backends. I've built exactly one. It was a mistake I won't repeat until a client's volume actually justifies it.

## Pricing that doesn't punish you

My first three projects were fixed price. Every single one lost money because of scope creep I didn't see coming. Now I price in two layers:

1. **Build fee**: $500–$2,500 depending on complexity, billed 50% upfront. This covers design, build, testing, and one revision round.
2. **Maintenance retainer**: $150–$400/month. This is where the real money is. APIs change. Fields get renamed. A client updates their Shopify theme and the selector breaks. The retainer buys them peace of mind and buys me predictable income. I currently have eleven retainers. That's roughly $2,400/month of revenue that arrives whether or not I sell anything new.

The honest framing I give clients: "The build is a project. The retainer is insurance." They understand insurance.

## Finding the first five clients

I didn't run ads. I didn't cold email 500 people. I did this:

- **LinkedIn posts about specific automations.** Not "I'm an automation consultant." Instead: "Here's how I cut a client's invoice processing from 4 hours to 12 minutes (screenshots)." Three of my first five clients came from those posts. Specificity beats credentials.
- **A free audit offer.** I posted in two industry Slack communities: "I'll record a 10-minute Loom showing where your manual work is leaking. No pitch unless you ask." About one in four people took it. Of those, roughly half became clients. The Looms took 20 minutes each and doubled as my portfolio.
- **Referrals from accountants and bookkeepers.** This is the underrated channel. They see the same broken workflows across dozens of clients and they're happy to introduce someone who fixes them. I give them a 10% cut of the first project. It's the best marketing spend I've made.

## The honest trade-off

Here's the part most "passive income" content skips. This is not passive. Not even close. Every retainer client is a small maintenance relationship, and when three things break in the same week (which happens), my weekend is gone. I've also had to turn down work because I was the bottleneck. The ceiling on this model is roughly your own hours plus whatever you can delegate, and delegation introduces quality risk I haven't fully solved yet.

The fix I'm working toward: productizing. Instead of bespoke builds, I'm turning my three most common automations into templated packages with a fixed scope and a fixed price. Same workflow, new client, no redesign. I'm not there yet. When I am, the ceiling rises sharply.

## Where I'd start today

If I were starting from zero with no portfolio:

1. Pick one niche. Dental offices, real estate agents, independent e-commerce stores—anything with repetitive admin and a recognizable pain point.
2. Build one demo automation for that niche using Make.com. Don't ask permission. Use public data or a dummy account.
3. Record a 3-minute Loom walking through it.
4. Post it in a community where that niche hangs out.
5. Offer the free audit. Let the work speak.

The first client is the hardest. After that, you have a case study, and a case study is worth more than a résumé.

The work isn't glamorous. But it's honest, it's repeatable, and the demand is essentially infinite because software keeps getting more fragmented and humans keep doing the glue work in between. That gap is the business.
