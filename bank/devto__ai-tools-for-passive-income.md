# AI tools for passive income

# How I Built a $400/Month Passive Income Stack Using AI Tools (And Where It Breaks)

I didn't set out to build a passive income empire. I set out to stop doing the same repetitive tasks every week.

Six months in, the system runs on about three hours of maintenance per month and pays for my car insurance. Here's the actual stack, the real numbers, and the part nobody talks about.

## The Core Insight

Passive income with AI isn't about pressing a button and watching money appear. It's about identifying repeatable workflows where the marginal cost of production approaches zero, then automating the handoffs between tools.

My stack: **digital templates + AI content generation + automated delivery + SEO-driven traffic**.

## Tool 1: Notion + Make (formerly Integromat) for Product Delivery

I sell Notion templates for freelance developers—proposal templates, client onboarding checklists, rate calculators. Each template takes 2-3 hours to build once.

**The automation:**
- Gumroad webhook → Make scenario → Notion API duplicates template to buyer's workspace → sends personalized email with access link
- Cost: $9/month (Make core plan) + $0 (Notion API on free tier)
- Maintenance: ~15 minutes/month checking error logs

**Revenue:** ~$180/month from 6 templates priced $12-25 each.

**The catch:** Notion's API rate limits (3 requests/second) mean bulk orders break the flow. I capped Gumroad inventory at 50 per template and manually process anything above that. Not passive at scale.

## Tool 2: Claude + Custom Prompts for Content Products

I package prompt libraries—"50 System Prompts for Code Review," "30 Debugging Workflows for React Developers." Each library is a PDF + Notion database.

**Workflow:**
1. I draft the core prompts manually (this is the moat)
2. Claude expands each into variations: beginner/intermediate/advanced, different languages, edge cases
3. I curate, format in Notion, export to PDF via Notion's built-in export
4. Same Make → Gumroad delivery pipeline

**Numbers:** 3 libraries × $15 = ~$90/month. Production time: ~4 hours per library, zero ongoing time.

**The limitation:** Claude's context window means I can't feed it my entire codebase for highly specialized prompts. The best prompts still come from my actual work. AI amplifies; it doesn't originate.

## Tool 3: SEO Content Site with Programmatic Pages

This one surprised me. I built a niche site targeting "how to [specific dev task] in [language/framework]"—long-tail, low competition, high intent.

**Stack:**
- Astro + MDX for static site generation
- 200+ pages generated from a JSON dataset I curated
- Each page: problem statement → 3 approaches (manual, library, AI-assisted) → copy-paste code blocks → when to use each
- Claude writes the first draft of each approach; I verify every code snippet

**Traffic:** ~8,000 sessions/month after 4 months
**Revenue:** ~$130/month from Carbon ads + one affiliate link (DigitalOcean)
**Cost:** $0 hosting (Cloudflare Pages), $12/year domain

**The honest part:** 60% of pages get zero traffic. I wasted ~50 hours generating content for keywords with no search volume. Keyword research *before* generation would've saved me. I used Ahrefs' free keyword generator—good enough for this scale.

## Tool 4: GitHub Actions for Maintenance Automation

The "passive" part only works if things don't rot.

**Workflows I run:**
- Weekly: Check all external links on the SEO site (broken link checker action)
- Monthly: Regenerate sitemap, ping IndexNow API
- On push: Run code snippets in the SEO site through a test suite (Jest for JS, pytest for Python, etc.)

**Cost:** Free on GitHub Actions (public repos)
**Time saved:** Caught 3 broken affiliate links and 12 broken code examples before users reported them.

## The Financial Reality

| Stream | Monthly Revenue | Setup Time | Monthly Maintenance |
|--------|----------------|------------|---------------------|
| Notion templates | $180 | 15 hrs | 15 min |
| Prompt libraries | $90 | 12 hrs | 0 min |
| SEO site | $130 | 60 hrs | 30 min |
| **Total** | **$400** | **87 hrs** | **~45 min** |

Hourly rate on setup: ~$55/hr and rising (revenue continues, setup time doesn't).

## What Would Break This

1. **Platform risk:** Gumroad takes 10% + fees. Notion could change API pricing. Google could deindex my site. I own the email list (ConvertKit, $15/month for 1,000 subs)—that's the only asset I control.

2. **Content saturation:** "AI prompts for developers" is getting crowded. My moat is specificity—prompts that work for *my* actual workflow, not generic "write better code" fluff.

3. **Model drift:** The code snippets in my SEO site will rot as frameworks update. I budget 2 hours/quarter for audits. If I stop, revenue decays.

## The Part Nobody Mentions

The first $100 took 40 hours. The next $100 took 15. The marginal hour becomes more valuable *if* you build reusable systems.

But there's a floor. Below ~$200/month, the mental overhead of tracking four platforms, two payment processors, and tax implications isn't worth it for most developers. I only pushed through because I enjoyed the engineering challenge.

## If You're Starting Now

1. Pick **one** product type (templates OR prompts OR content site)
2. Build the delivery automation *first*—manual delivery kills momentum
3. Set a revenue floor: "I'll shut this down if it's not at $X by month 3"
4. Keep your day job. This is a side project that pays for groceries, not a business that pays rent.

The AI tools are commodities. The system design is the product.
