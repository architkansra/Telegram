# AI tools for passive income

# How I Built a $400/Month Passive Income Stack With AI Tools (And Where It Breaks)

I didn't set out to build a passive income empire. I set out to stop doing the same three tasks manually every week.

Six months later, a handful of AI-assisted workflows cover my AWS bill, my domain renewals, and a decent coffee habit. Here's the actual stack, the numbers, and the parts that still require me to show up.

## The Core Philosophy

**Automate the repetitive, not the creative.**

Every workflow below started as something I did by hand. I only added AI when the manual version had proven demand and a clear pattern. If you're building from scratch with AI, you're guessing. If you're automating proven workflows, you're scaling.

## Workflow 1: Micro-SaaS Boilerplate Sales ($180/mo)

**The product:** A Next.js + Supabase starter kit with auth, billing, and admin dashboard pre-configured. Sold on Gumroad for $49.

**Where AI fits:**
- **Cursor** writes 80% of new feature code (I review every diff)
- **Claude** generates the documentation and README updates from my commit messages
- **GitHub Copilot** handles the boring test boilerplate

**The human part:** Customer support, feature prioritization, deciding what *not* to build. I spend ~3 hours/week here.

**Reality check:** The first version took 40 hours to build. The AI tools didn't save time on v1—they save time on v1.1 through v1.8 when customers ask for Stripe webhooks, team invites, dark mode toggles.

## Workflow 2: Niche Directory Site ($140/mo)

**The product:** A curated directory of [specific B2B tool category]. Affiliate commissions + sponsored listings.

**Where AI fits:**
- **Perplexity** researches new entries (replaces 2 hours of Googling per batch)
- **ChatGPT** writes the 150-word descriptions from my bullet points
- **Zapier + OpenAI API** auto-generates meta descriptions and schema markup for new submissions

**The human part:** Curation. I still manually approve every listing. The moment I let AI approve, quality drops and conversion tanks. Learned this the hard way—lost $200 in sponsorships before reverting.

**Traffic source:** 60% organic search, 30% newsletter mentions, 10% direct. SEO compounds. AI content doesn't rank without human-edited structure.

## Workflow 3: Technical Course Assets ($80/mo)

**The product:** Not the course itself—just the supplementary assets. Code-along repos, cheat sheets, diagram packs. Sold as $19 add-ons to my main course.

**Where AI fits:**
- **Cursor** generates starter/finished branch diffs for each lesson
- **Mermaid.js + Claude** creates architecture diagrams from my text descriptions
- **Whisper API** transcribes my lesson recordings, then **GPT-4** structures them into markdown cheat sheets

**The human part:** Recording the actual lessons. Designing the curriculum. The assets are byproducts—I'd make them anyway for students. Selling them separately just captures value that already exists.

## The Tooling Costs (Monthly)

| Tool | Cost | Purpose |
|------|------|---------|
| Cursor Pro | $20 | Code generation |
| Claude Pro | $20 | Writing, diagrams, analysis |
| ChatGPT Plus | $20 | Quick tasks, API access |
| Perplexity Pro | $20 | Research |
| OpenAI API (usage) | ~$15 | Zapier automations, Whisper |
| Gumroad | 10% + $0.30 | Payments |
| Vercel Pro | $20 | Hosting |
| **Total** | **~$115** | |

Net: ~$285/mo after tooling. Not life-changing. But it compounds.

## The Honest Limitation

**AI cannot replace taste.**

Every workflow above has a "taste gate"—a decision point where I decide what's good enough to ship. The directory listings I approve. The boilerplate features I prioritize. The course structure I design.

When I've tried to automate the taste gate (auto-approving listings, auto-prioritizing features via GitHub issues analysis), revenue dropped 40% within two months. Customers notice. They churn.

The tools amplify output. They don't replace judgment.

## What I'd Build Next

If I started from zero today, I'd pick **one** workflow and go deep:

1. **Pick a painful manual task you already do** (not a hypothetical one)
2. **Do it manually until you have 3+ paying customers or 100+ users**
3. **Then introduce AI at the highest-leverage bottleneck**

Most people reverse this. They build AI-first, then look for customers. That's a portfolio project, not income.

## The Stack in One Diagram

```
Manual Work → Proven Demand → AI at Bottleneck → Human Taste Gate → Revenue
                ↑                                              │
                └──────────────── Feedback ────────────────────┘
```

The feedback loop is the only part that can't be automated. That's where the money lives.

---

*Want the boilerplate starter kit? It's at [github.com/yourhandle/saas-starter] — PRs welcome. The directory site is at [yourdomain.com]. Course assets bundle at [gumroad.com/yourhandle].*
