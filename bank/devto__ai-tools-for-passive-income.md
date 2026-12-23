# AI tools for passive income

# How I Built Three Passive Income Streams Using AI Tools (And Where It Actually Falls Short)

I've been experimenting with AI-assisted content and product creation for about eighteen months. Three of those experiments now pay for my rent. The fourth one lost me $2,400. Here's the breakdown.

## The Three That Work

### 1. Niche Technical Guides (Amazon KDP)

**What I did:** Used Claude to outline and draft twelve short guides (8,000-12,000 words each) on specific engineering topics—things like "Kubernetes Debugging Patterns for Java Developers" and "PostgreSQL Index Tuning Checklists."

**The workflow:**
- I fed Claude my own debugging notes and incident postmortems from six years of infra work
- Prompted for chapter structures, then wrote each section iteratively: "Expand this section with a concrete example using a real error message"
- Spent 2-3 hours per guide editing, adding diagrams I drew in Excalidraw, formatting for KDP
- Designed covers in Canva using a consistent template ($0, just time)

**Numbers:** 
- 12 guides published over 6 months
- Average monthly royalty: $380 (last 90 days)
- Best performer: "Redis Memory Optimization Patterns" at $127/month
- Worst: "Docker Multi-Stage Build Patterns" at $18/month

**Why it works:** Developers search for specific error messages. These guides rank for long-tail queries like "redis maxmemory-policy volatile-lru vs allkeys-lru." The content is evergreen because the underlying tech changes slowly.

### 2. Micro-SaaS Boilerplates (Gumroad + GitHub)

**What I did:** Packaged three starter kits I'd built for client work—authentication flows, billing integration, admin dashboards—and sold them as "production-ready foundations."

**The workflow:**
- Stripped client-specific code from three Rails/React projects
- Used Cursor to generate comprehensive READMEs, setup scripts, and decision logs (ADRs)
- Recorded 15-minute walkthrough videos for each (Loom, free tier)
- Listed on Gumroad at $49, $79, $129 tiers

**Numbers:**
- 247 total sales over 14 months
- Revenue: $14,823 gross, ~$13,200 after fees
- Monthly average: $943 (but highly variable—$0 some months, $2,800 during Black Friday)
- Support burden: ~2 hours/week answering "how do I customize X" emails

**Why it works:** Developers pay to skip the first two weeks of boilerplate. The "decision log" documentation is the real product—it explains *why* I chose Devise over Auth0, Postgres over Mongo, etc.

### 3. Automated Newsletter Sponsorships (Beehiiv + Custom Script)

**What I did:** Built a weekly newsletter curating "infrastructure engineering links worth reading." 4,200 subscribers. Sell two sponsor slots per issue.

**The workflow:**
- Python script pulls from 40+ RSS feeds (engineering blogs, CNCF updates, cloud provider changelogs)
- Claude filters and summarizes: "Score each link 1-10 for relevance to a senior backend engineer. Keep top 8."
- I review the draft (10 minutes), add one personal take, schedule
- Sponsor outreach: cold email template + Calendly link, 30 minutes/week

**Numbers:**
- 4,200 subscribers, 42% open rate
- $175/sponsor slot × 2 slots × 4 issues = $1,400/month
- Time investment: 2.5 hours/week total
- Churn: 1.8% monthly (healthy for this niche)

**Why it works:** Curation is high-leverage. The script does 80% of the work; my judgment does the 20% that sponsors pay for.

---

## The One That Lost Money: AI-Generated Course Platform

**What I tried:** Used GPT-4 to generate a 40-lesson "Full-Stack TypeScript" course, Synthesia for avatar videos, Kajabi for hosting. Spent $2,400 on tools + 60 hours editing.

**Result:** 47 sales at $97 = $4,559 revenue. Minus platform fees, ad spend ($1,200 testing Meta/TikTok), tools: **net loss ~$2,400.**

**Why it failed:** 
- The content was technically accurate but *generic*. No opinionated takes, no "here's where I got burned" stories
- Completion rate: 12%. People buy courses for the instructor's perspective, not just information
- Refund requests cited "feels like documentation I can read for free"

**The lesson:** AI can generate curriculum structure and code examples. It cannot replicate the credibility that comes from "I debugged this production outage at 3 AM and here's what I learned."

---

## The Tools I Actually Pay For

| Tool | Monthly Cost | Use Case |
|------|-------------|----------|
| Claude Pro | $20 | Drafting, code review, ADR generation |
| Cursor | $20 | Boilerplate generation, test writing |
| Beehiiv Scale | $49 | Newsletter platform (includes automation API) |
| Gumroad | 10% + $0.30 | Digital product delivery |
| Loom Pro | $15 | Walkthrough videos for boilerplates |
| Excalidraw | $0 | Diagrams for guides |
| Canva Pro | $12 | KDP covers, social assets |

**Total:** ~$126/month in subscriptions. The boilerplates and newsletter cover this 20x over.

---

## What I'd Tell My Past Self

**Start with what you already know.** The guides worked because I had six years of incident notes. The boilerplates worked because I'd built them for clients. The newsletter works because I read these blogs anyway.

**Don't create from scratch with AI.** Use AI to package, format, and scale what you've already done manually. The course failed because I tried to generate expertise I didn't have.

**Expect 6-8 months before meaningful revenue.** The first KDP guide made $12 in month one. Month six it made $89. Compound effect is real but slow.

**The honest trade-off:** You're trading *time* for *asset ownership*. These aren't truly "passive"—I still spend 8-10 hours/week maintaining, updating, supporting. But I own
