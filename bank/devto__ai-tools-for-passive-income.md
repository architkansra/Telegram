# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Actually Pay Rent

I've been experimenting with AI tools for side income since GPT-3's API opened up. Most "passive income with AI" content is fantasy. Here's what actually worked for me, the numbers behind it, and where it still requires real work.

## The Three Streams

### 1. Niche Micro-SaaS: SEO Title Generator for Real Estate Agents

**What it does:** Agents paste a property address → get 50 optimized listing titles based on local search data.

**Stack:** Next.js + Vercel + Supabase + OpenAI API (gpt-4o-mini) + SerpAPI for local keyword volume.

**Revenue:** $340/month MRR after 4 months. 47 paying users at $8/month.

**Build time:** 3 weekends + 2 weeks of evenings.

**The hard part:** Not the AI. The distribution. I cold-emailed 200 agents from public MLS listings. 12 replied. 3 became beta users. 1 posted in a Facebook group that drove the rest.

**Costs/month:** $23 (Vercel Pro $20 + Supabase $3 + API costs ~$0.40 per 1000 generations)

### 2. Digital Product Pack: Notion Templates for Technical Writers

**What it is:** 12 Notion templates (API docs tracker, release notes generator, changelog automator, style guide enforcer) + a 40-page playbook I wrote.

**AI's role:** Claude 3.5 Sonnet drafted the playbook from my outline in 3 hours vs. my estimated 20. GPT-4o-mini generates the template placeholder content users replace.

**Revenue:** $2,100 total over 6 months. $35 one-time purchase. Gumroad takes 10% + $0.50.

**Build time:** 2 weeks part-time. Most time went into making templates actually usable, not pretty.

**The hard part:** Support. I get 2-3 emails/week asking "how do I customize this for my team?" I record Loom videos now. Still takes 45 minutes/week.

### 3. Affiliate Content Site: AI Code Review Tools Comparison

**What it is:** 18 articles comparing CodeRabbit, Graphite, Baz, and 7 others. Each article: 2,500 words, screenshots, pricing table, "best for" verdict.

**AI's role:** I feed each tool's docs + pricing page + 5 Reddit threads into a prompt that outputs a structured draft. I rewrite 60-70%. The AI saves research time, not writing time.

**Revenue:** $180/month average from affiliate commissions (20-30% recurring on most tools).

**Traffic:** 3,200 sessions/month. 85% organic. 12 articles rank page 1 for "[tool] vs [tool]" keywords.

**Build time:** 6 weeks of Sunday afternoons.

**Costs:** $12/year domain + $5/month hosting (Cloudflare Pages) + $0 for AI (I use API keys I already pay for).

## The Prompt Pattern That Saves Me Hours

For any research-heavy content, I use this structure:

```
You are a senior [role] analyzing [topic] for [audience].
Sources: [paste URLs or upload PDFs]
Output: JSON with these keys: {key_insights: [], contradictions: [], gaps: [], recommended_structure: []}
Tone: Skeptical practitioner. Flag marketing fluff.
```

Example output for a code review tool:
```json
{
  "key_insights": ["Graphite's stacking workflow only matters for teams >5", "CodeRabbit's free tier covers 90% of solo dev needs"],
  "contradictions": ["Baz claims 'zero config' but requires .github/workflows changes"],
  "gaps": ["No tool handles monorepo path filtering well"],
  "recommended_structure": ["Solo dev verdict", "Team verdict", "Monorepo workaround"]
}
```

I run this once per tool, then write the article from the structured output. Cuts research from 3 hours to 45 minutes.

## Where AI Still Fails Me

**Code generation for the micro-SaaS:** I tried having Cursor build the Stripe webhook handler. It produced code that worked in test mode but failed idempotency in production. Cost me a weekend debugging. Now I write payment code myself.

**Customer language:** The Notion template buyers use phrases like "our Confluence migration" and "SOC2 audit prep." My AI drafts never catch that vocabulary. I mine support emails and sales calls for real language, then feed it back into prompts.

**Judgment calls:** "Is this comparison fair?" "Should I mention the competitor's funding round?" "Does this screenshot show enough context?" AI gives balanced non-answers. I still make every editorial decision.

## The Numbers Summary

| Stream | Monthly Revenue | Build Time | Ongoing Hours/Week | Main Cost |
|--------|----------------|------------|-------------------|-----------|
| Micro-SaaS | $340 | 3 weekends + 2 wks | 2 | $23 |
| Digital Product | $350* | 2 weeks | 0.75 | $0 |
| Affiliate Site | $180 | 6 weeks | 1.5 | $5 |

*Average over 6 months. Declining without new products.

**Total: ~$870/month for ~4.25 hours/week maintenance.**

## What I'd Tell My Past Self

1. **Pick one distribution channel and go deep.** I wasted 6 weeks trying Twitter, LinkedIn, Reddit, SEO, and cold email simultaneously. The micro-SaaS only grew when I committed to the Facebook group + cold email combo.

2. **Charge from day one.** The first version of the title generator was free "for feedback." Zero feedback. Switched to $8/month → 3 paying users in week one. People value what they pay for.

3. **Automate the boring, not the hard.** AI writes my meta descriptions, alt text, schema markup, and FAQ sections. I write the parts that require judgment. That split is the only sustainable one.

4. **Expect 60% of "passive" work to be support and iteration.** The affiliate site needs fresh screenshots when tools redesign. The micro-SaaS needs a new prompt when OpenAI changes model behavior. The templates break when Notion updates.

## Tools I Actually Pay For

- **OpenAI API** (gpt-4o-mini for volume, o1 for complex reasoning) — ~$15/month
- **Anthropic Console** (Claude 3.5 Sonnet) — ~$20/month
- **SerpAPI** — $50/month (only for the micro-SaaS keyword data)
- **Cursor
