# AI tools for passive income

# How I Built Three Passive Income Streams Using AI Tools (And Where It All Broke)

I didn't set out to build passive income. I set out to stop doing the same repetitive tasks every week.

Six months in, three systems run without me touching them most days. Here's exactly what I built, what tools I use, and the one thing nobody tells you about maintenance.

---

## The Three Streams

### 1. Niche Template Marketplace ($340/month)

**What it is:** Notion templates for freelance developers—project trackers, client onboarding boards, invoice systems, sprint planners.

**AI tools in the pipeline:**
- **Claude** writes the initial template structure and documentation (I feed it my own templates as examples)
- **Midjourney** generates the cover images (prompt: "clean minimal Notion template cover, soft gray background, subtle geometric accents, professional")
- **ChatGPT** writes the Gumroad product descriptions and FAQ sections
- **Zapier** connects Gumroad → Notion → ConvertKit for delivery and onboarding sequence

**Time to build:** 3 weekends for the first 12 templates. Now I add 1-2 per month in about 90 minutes each.

**Revenue breakdown:** 12 templates at $12-29 each. 80% of sales come from 3 templates (project tracker, client portal, invoice generator). The other 9 barely cover their creation time.

### 2. Technical SEO Content Site ($1,200/month)

**What it is:** A site answering specific developer questions—"how to optimize Next.js images," "PostgreSQL connection pooling explained," "React Query cache invalidation patterns." Monetized via Mediavine and two affiliate partnerships (Vercel, Railway).

**AI tools in the pipeline:**
- **Ahrefs** for keyword research (not AI, but essential)
- **Claude** writes first drafts from detailed outlines I create (I give it: target keyword, search intent, 5-7 section headers, code examples I want included)
- **GitHub Copilot** generates the code snippets (I review every line)
- **Custom Python script** handles internal linking, schema markup, and sitemap updates
- **SurferSEO** for on-page optimization scoring

**Time to build:** 4 months to 50 articles. First $100 at month 3. Hit Mediavine threshold (50k sessions) at month 7.

**Critical detail:** I don't publish AI output directly. Every article gets 45-60 minutes of editing—adding personal experience, fixing hallucinated API methods, inserting real screenshots from my own projects.

### 3. Micro-SaaS: API Status Page Generator ($890/month)

**What it is:** Developers connect their endpoints, get a public status page with uptime history, incident timeline, and subscriber notifications. $19/month per status page.

**AI tools in the pipeline:**
- **Cursor** (VS Code fork) for 60% of the codebase—especially the React dashboard, Stripe webhook handlers, and the cron job that pings endpoints
- **Claude** writes the landing page copy, onboarding emails, and help docs
- **ChatGPT** generates test cases for the uptime calculation logic (edge cases: leap seconds, DST transitions, 301 redirects)
- **GitHub Actions** + **Railway** for CI/CD (zero manual deploys)

**Time to build:** 6 weeks nights and weekends. First paying customer at week 3. 47 customers at $19/month = $893 MRR.

**The catch:** Churn is 4.2% monthly. I need ~2 new customers/month just to stay flat.

---

## The Actual Stack (What I Pay For)

| Tool | Monthly Cost | Purpose |
|------|-------------|---------|
| Claude Pro | $20 | Writing, code review, architecture decisions |
| Cursor Pro | $20 | Primary IDE |
| Midjourney | $30 | Template covers, blog featured images |
| Ahrefs | $99 | Keyword research, rank tracking |
| SurferSEO | $89 | Content optimization |
| Zapier | $29 | Template marketplace automation |
| Railway | $15 | SaaS hosting |
| ConvertKit | $29 | Email for template buyers |
| **Total** | **$331** | |

Revenue: ~$2,430/month. Net after tools: ~$2,100.

---

## The Limitation Nobody Mentions

**AI rots.**

Not the models—the outputs. Three specific ways:

1. **Code debt accumulates faster.** Cursor writes working code but doesn't architect. Six months in, my SaaS has three different error-handling patterns, two state management approaches, and a cron job that's 200 lines because I kept asking "add this edge case" instead of refactoring. I now spend 40% of dev time cleaning up AI-generated spaghetti.

2. **Content drifts from reality.** The SEO site has articles referencing Next.js 13 patterns that changed in 14. Claude doesn't know unless I tell it. I caught a hallucinated `next/image` prop last week that would've broken reader builds. Manual review isn't optional.

3. **Template buyers notice sameness.** Two customers emailed asking why my Notion templates "feel like ChatGPT wrote them." They meant the documentation tone. I now rewrite every doc page in my voice—adds 20 minutes per template but reviews improved from 4.2 to 4.8 stars.

**The trade-off:** AI lets me build 3x faster. But maintenance takes 2x longer than if I'd written it cleanly myself. Net gain: ~1.5x. Not 10x. Not "passive."

---

## What I'd Do Differently

1. **Start with a style guide.** Before generating anything, create a 2-page doc: voice, formatting rules, code conventions, "never do this" list. Feed it to every prompt.

2. **Build the refactor trigger.** In Cursor, I added a custom command: "Review this file for consistency with codebase patterns." Runs before every PR. Catches 60% of the drift.

3. **Schedule the rot check.** First Monday of every month: spot-check 5 articles, 3 template docs, 2 SaaS endpoints. Fix anything stale. Takes 90 minutes. Prevents the "oh no everything is broken" quarterly crisis.

4. **Don't automate the customer touchpoints.** Onboarding emails, support replies, changelog—I write these. The day I automated a "welcome" sequence, a customer replied with a bug report that sat unread for 3
