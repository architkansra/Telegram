# AI tools for passive income

# Building Passive Income Streams with AI Tools: What Actually Worked After 18 Months of Testing

I started experimenting with AI-assisted income streams in early 2023. Most failed. Three stuck. Here's the breakdown.

## The Three That Survived

### 1. Micro-SaaS Templates (Monthly: $340–$890)

I build Notion-to-code templates for indie developers. The stack: Cursor for scaffolding, GPT-4o for boilerplate, manual polish for the last 20%.

**Workflow:**
- Monday: Pick a painful integration (Stripe webhooks, Supabase RLS, Resend email templates)
- Tuesday–Wednesday: Build the reference implementation in a weekend project
- Thursday: Package as a Cursor template + 15-minute Loom walkthrough
- Friday: List on Gumroad + tweet the problem/solution

**Numbers:** 47 templates sold at $29 each in month 12. Refund rate: 2%. Support load: ~3 emails/week, mostly "where do I put my API key?"

**The catch:** Template fatigue is real. After 60+ templates, differentiation gets harder. I now spend 40% of time on distribution (SEO, cross-promotion with course creators) rather than building.

### 2. Niche Content Sites (Monthly: $180–$520)

Three sites. One reviews specialized dev tools (profilers, local-first databases). One compares hosting for specific frameworks. One documents obscure API quirks I've hit.

**Process:**
- Keyword research: Ahrefs + manual SERP analysis (AI hallucinates search intent)
- Outline: I write the structure, Claude expands sections with code examples I verify
- Publish: 2–3 articles/week per site
- Monetize: Affiliate links (Vercel, Railway, Neon) + sponsorships ($150–300/article after 5k sessions/month)

**Traffic reality:** Site 1 took 8 months to hit 1k sessions/month. Site 3 hit it in 3. Difference? Site 3 targeted "error message + framework" queries—exact strings developers paste into search.

**Honest limitation:** Google's helpful content updates nuked 40% of traffic on Site 2 in a single week. Recovery took 11 weeks. Diversification isn't optional.

### 3. Automated Code Review Service (Monthly: $620–$1,400)

A GitHub App that reviews PRs for security, performance, and style issues specific to Next.js + Supabase stacks.

**Architecture:**
- Webhook receives PR diff
- Chunked by file type (route handlers, server components, DB migrations)
- Each chunk routed to a fine-tuned model (trained on 2,300 expert-reviewed PRs from my consulting work)
- Results posted as review comments with line numbers
- Dashboard shows trends per repo/team

**Pricing:** $49/month per repo, $199/month for org-wide. 14 paying teams, 3 on annual.

**The grind:** False positives kill trust. I maintain a "suppression registry" per team—patterns they've explicitly marked as intentional. Takes 2–3 weeks per new team to calibrate. Churn is near zero once calibrated.

## Tools I Actually Pay For

| Tool | Monthly Cost | Purpose |
|------|-------------|---------|
| Cursor Pro | $20 | Primary IDE, template generation |
| GPT-4o API | ~$45 | Content expansion, code review classification |
| Claude API | ~$30 | Long-form drafting, complex reasoning |
| Ahrefs | $129 | Keyword research, competitor gaps |
| Railway | $15 | Hosting the review service |
| Supabase Pro | $25 | Auth + DB for the service |
| Resend | $20 | Transactional emails |
| Gumroad | 10% + $0.30 | Template sales |

Total overhead: ~$284/month before API usage spikes.

## The Meta-Lesson

AI didn't replace the work. It changed *which* work I do.

- **Before:** 80% implementation, 10% distribution, 10% strategy
- **After:** 30% implementation, 40% distribution, 30% strategy

The implementation floor dropped. The distribution ceiling rose. Winners are the ones who treat distribution as a engineering problem—trackable, optimizable, automatable.

## One Trade-Off I Won't Sugarcoat

**Quality variance.** My code review service catches 87% of real issues in testing. The 13% miss rate includes subtle race conditions and business-logic errors no static analysis catches. I disclose this upfront. Two enterprise prospects walked because they wanted "100% guarantee." I kept the 14 teams who understood the tool is a force multiplier, not a replacement for senior review.

---

**Want the template pack?** [Gumroad link] — includes the Cursor snippets, Supabase RLS patterns, and the exact email sequence that converts at 3.2%.

**Questions?** Drop them below. I reply to every comment within 24 hours.
