# AI tools for passive income

# How I Built $2,300/Month in Passive Income Using AI Tools (And Where It Breaks)

I've been experimenting with AI-assisted content and product creation for about eighteen months. The first six months produced basically nothing. The next twelve generated a portfolio that now pays my rent. Here's the actual stack, the real numbers, and the part nobody talks about.

## The Portfolio Breakdown

| Income Stream | Monthly Revenue | Time to First $ | Maintenance Hours/Week |
|---------------|-----------------|-----------------|------------------------|
| Digital templates (Notion, Obsidian) | $1,100 | 4 months | 2 |
| Micro-SaaS (Chrome extension) | $650 | 7 months | 5 |
| Affiliate niche site | $400 | 9 months | 3 |
| Print-on-demand designs | $150 | 3 months | 1 |

Total: ~$2,300/month. Not life-changing, but it compounds.

## The Tool Stack That Actually Works

### Content Generation: Claude + Custom Prompts

I don't use ChatGPT for the core writing. Claude's 200k context window means I can feed it my entire style guide, 50+ examples of my best performing articles, and the specific framework I want it to follow. One prompt template runs 2,000 words. Cost: ~$0.15 per article via API.

My prompt structure:
```
Role: Senior technical writer for [niche]
Style guide: [pasted 3-page doc]
Framework: Problem → Constraint → Solution → Implementation → Gotchas
Output: 2,000 words, H2/H3 structure, code blocks where relevant
Tone: Practitioner who made mistakes
```

### Code Generation: Cursor + Specific Patterns

For the Chrome extension, I didn't ask AI to "build a productivity extension." I built the architecture myself — manifest V3, background script, content script, popup — then used Cursor for specific functions: "Write a debounced storage sync that handles quota exceeded errors" or "Generate the TypeScript types for this Chrome API response shape."

This distinction matters. AI writes functions well. It architects poorly.

### Design: Midjourney + Figma Variables

Print-on-demand designs: I generate base concepts in Midjourney (--v 6.0 --style raw --stylize 250), then trace and vectorize in Figma. Figma variables let me create 50 colorway variants in twenty minutes. The bottleneck isn't generation — it's trademark checking. I run every phrase through USPTO's TESS database before listing.

### Automation: n8n Self-Hosted

Zapier gets expensive at scale. n8n on a $6/month VPS handles:
- New article → auto-format → push to WordPress + Medium + Dev.to
- Gumroad sale → add to Notion CRM → trigger email sequence
- Stripe webhook → update Airtable dashboard → Slack notification

Total infrastructure cost: $31/month (VPS + domain + SendGrid + API costs).

## The Workflow That Compounds

**Week 1-2: Research & Validation**
- Ahrefs keyword difficulty under 15, volume 500+
- Check Reddit/Quora for actual questions people ask
- Build minimum viable product in 48 hours max

**Week 3-4: Production Sprint**
- Batch generate 20 articles / 15 designs / 1 extension feature
- Human edit pass (non-negotiable)
- Publish / list / deploy

**Week 5+: Iterate Based on Data**
- Top 20% of content gets updated quarterly
- Bottom 50% gets deleted or redirected
- Double down on traffic sources that convert

## The Honest Limitation

**AI cannot judge taste.** It can mimic my style guide, but it doesn't know which topics will resonate six months from now. My highest-earning template ($400/month single product) came from a Reddit comment I saw about "ADHD-friendly project management." AI would have suggested "productivity template" — generic, competitive, low conversion.

The human part — spotting the specific pain point, naming it correctly, positioning against alternatives — that's still mine. AI executes the build. I do the strategy.

## What I'd Tell My Past Self

1. **Start with one channel.** I tried five simultaneously. The template store only worked after I killed the YouTube channel and the newsletter.

2. **Charge from day one.** Free products attract free users who give bad feedback. My first template sold at $12. It now sells at $37 with higher conversion.

3. **Document everything.** The n8n workflows, the prompt templates, the keyword research process — these become assets you can sell or license later.

4. **Expect 6-9 months of near-zero.** The compounding curve is real. Month 8 was my inflection point.

---

The tools change. The principle doesn't: find a specific problem, build a specific solution, automate the repeatable parts, keep the judgment calls human.
