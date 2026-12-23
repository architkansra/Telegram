# Automation side hustles

# How I Built a $2,400/Month Automation Side Hustle Without Writing Code for Clients

I started selling automation setups three years ago because I was tired of explaining to small business owners why their manual processes were costing them money. The pitch was simple: I'd build them a system once, they'd pay me once, and they'd stop losing hours every week.

It worked. But not the way most people expect.

## What I Actually Sell

I don't sell "automation consulting." I sell three specific packages:

**Package A — Lead Capture to CRM ($497)**
- Webform → Zapier/Make → Airtable/Notion/HubSpot
- Auto-tag by source, auto-assign to sales person
- Slack notification when lead score hits threshold
- Delivery time: 2 days

**Package B — Invoice to Accounting ($697)**
- Stripe/PayPal webhook → Make → QuickBooks/Xero
- Line-item mapping, tax handling, customer matching
- Failed payment retry sequence with email
- Delivery time: 3 days

**Package C — Content Repurposing ($897)**
- New blog post → Make → OpenAI → LinkedIn, Twitter, newsletter drafts
- Image generation via DALL-E for social cards
- Approval workflow in Notion before publishing
- Delivery time: 4 days

Each package includes 30 days of support and a Loom walkthrough. I've delivered 147 of these.

## The Stack That Keeps Me Moving

**Make (formerly Integromat)** — My primary engine. Visual scenario builder, error handling, 1,500+ apps. $29/month covers everything I need.

**Airtable** — Lightweight database for clients who don't need a full CRM. $20/month per base on Pro plan.

**Notion** — Client-facing dashboards, approval workflows, documentation. Free tier works for most.

**Zapier** — Only when a client already has it and refuses to switch. More expensive, less flexible.

**n8n** — Self-hosted on a $6 DigitalOcean droplet for clients who need data sovereignty or complex logic. One-time setup fee covers the server.

## How I Find Clients Without Cold Outreach

I stopped pitching. Instead:

1. **I publish one case study per month** on my site. Real numbers: "How a roofing company saved 14 hours/week on estimate follow-ups." No client names without permission.

2. **I answer questions in three specific communities** — Indie Hackers, r/smallbusiness, and a paid Slack for agency owners. When someone describes a manual process, I reply with a rough architecture diagram drawn in Excalidraw. Takes 10 minutes.

3. **I run a free 5-day email course** — "Automate Your First Workflow This Week." 2,300 subscribers. 12% convert to a discovery call.

4. **Referral credit** — Existing clients get $200 off their next package for each referral that closes. 40% of my business comes from this.

## The Pricing Math

| Package | Price | Build Time | Tools Cost | Net |
|---------|-------|------------|------------|-----|
| A | $497 | 4 hrs | $12 | $485 |
| B | $697 | 6 hrs | $18 | $679 |
| C | $897 | 8 hrs | $25 | $872 |

At 12 packages/month (my current pace), that's $7,200 gross, ~$6,800 net after tool costs. Minus $400/month for hosting, domain, email platform, Loom Pro — call it $6,400.

I spend 15 hours/week building. 5 hours on admin/sales. 20 hours total.

## The Limitation Nobody Talks About

**Maintenance debt accumulates silently.**

A client's CRM changes an API endpoint. A webhook URL expires. A new team member breaks the approval workflow. I include 30 days of support, but after that, I'm either:
- Charging a $97/month retainer (30% take it)
- Selling a "fix pack" of 5 hours for $350 (40% take it)
- Watching them struggle until they come back (30%)

I've tried documentation, video libraries, handoff calls. None prevent the "it stopped working" email six months later. The honest answer: automation isn't set-and-forget. It's set-and-monitor. I don't have a clean solution for this yet.

## What I'd Do Differently

If I started over:
- **Niche down to one vertical** (dentists, agencies, e-commerce) instead of generalist. Faster builds, better case studies, easier referrals.
- **Build a template library** in Make/airtable/n8n that I can duplicate instead of rebuilding from scratch. I have 40 scenarios now — should've templated from day one.
- **Charge more.** My first package was $197. Imposter syndrome. The market bears $497+ for a working system with documentation.

## The Real Work

The automation part is straightforward. The work is:
- Translating "we waste time on X" into a flowchart the client understands
- Setting expectations so they don't ask for AI chatbots when they need a webhook
- Saying no to scope creep ("can you also build our website?")
- Following up on invoices (I use a Make scenario for this — irony not lost)

## Start This Weekend

Pick one manual process you've done three times this month. Map it in Excalidraw. Build it in Make's free tier. Document it in Notion. Record a Loom.

That's your first case study. That's your portfolio piece. That's the thing you show the next person who says "we should automate this someday."

Someday is this weekend.
