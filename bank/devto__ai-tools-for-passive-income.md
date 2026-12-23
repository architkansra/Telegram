# AI tools for passive income

# I Built Three AI-Powered Income Streams. Here's What Actually Paid.

The phrase "passive income" gets abused by people selling courses about passive income. I've been running experiments with AI tools for long enough to have opinions that cost me money to form. Here are three that produced real revenue, one that didn't, and the trade-off nobody mentions.

## 1. A Niche Newsletter Built with Claude + Resend

I picked a narrow topic — automation for independent accountants — and wrote a weekly newsletter. The AI's job was not to write the newsletter. It was to do the boring middle work: summarizing IRS guidance updates, drafting first-pass explanations, and generating subject line variants for A/B testing.

My weekly time commitment: about 90 minutes. Claude handled the research synthesis; I rewrote every paragraph in my own voice. The newsletter grew to roughly 1,800 subscribers. Monetization came from two sponsors at $400/month combined and a paid tier at $9/month with 47 paying subscribers.

Monthly revenue: ~$823. Monthly cost (tools + email provider): ~$60.

The part that matters: I did not let Claude publish anything I hadn't read. Every issue gets a human pass. The moment I skipped that step, I lost two subscribers in one week with complaints about a hallucinated citation.

## 2. A Template Pack Sold on Gumroad

Accountants hate building Zapier flows from scratch. I built 12 templates — invoice reminders, expense categorization, tax-deadline nudges — and sold them as a bundle for $39.

Production: about 20 hours, mostly in n8n and Zapier. AI helped with documentation: I fed it my half-finished notes and got back clean setup guides, which I then corrected. AI hallucinated a field name in three of the guides. Caught it because I actually tested each template twice.

Revenue over the following year: 312 sales, ~$12,168 gross, ~$10,800 after fees and refunds. No ongoing work except answering the occasional support email — maybe two hours a month.

This is the closest thing to actual passive income I've found. It is also the smallest of the three.

## 3. A Micro-SaaS: AI Invoice Parser

This one took the most work and taught me the most. I built a small web app that extracts line items from PDF invoices and exports to CSV/QuickBooks format. Stack: Next.js, Supabase, OpenAI's vision model for extraction, Stripe for billing.

Development: ~120 hours. Launch price: $15/month. Customer acquisition came from posting in accountant Facebook groups and one cold email campaign to 400 small firms. Conversion rate on the cold list: 1.75%. Final MRR settled around $1,400 with 94 paying users.

Here's the honest part: this is not passive. The extraction model fails on about 8% of invoice layouts — usually handwritten ones or weird international formats. I spend 3-4 hours a week reviewing failed parses, improving prompts, and handling support tickets. It's a small business, not a passive stream. But the margin is excellent and it compounds.

## What Didn't Work: "AI-Generated" Digital Products

I tried selling AI-generated Notion templates and AI-written ebooks. The templates sold poorly because they were generic. The ebooks didn't sell at all because the niche was saturated and the content, while technically accurate, had no personality.

The lesson: AI as a *labor multiplier* works. AI as a *replacement for having a perspective* doesn't. Buyers can smell the difference.

## The Trade-Off Nobody Mentions

Every one of these required real upfront work — 20 to 120 hours — and every one required me to be the bottleneck on quality. AI made me faster. It did not make me unnecessary.

If you want to start: pick the smallest thing. The template pack took 20 hours and still pays. The micro-SaaS took 120 hours and pays more but demands ongoing attention. Match the project to the time you actually have, not the time you wish you had.

One more thing: test everything AI produces against reality before it reaches a customer. That single habit has saved me from shipping broken products three separate times. It's also the reason my refund rate sits under 2%.
