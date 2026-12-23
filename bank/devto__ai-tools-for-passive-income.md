# AI tools for passive income

# How I Built Three Passive Income Streams Using AI Tools (And What Actually Worked)

I've spent the last two years testing AI tools to build income streams that don't require daily maintenance. Most "passive income with AI" content is fantasy. Here's what actually worked for me, with numbers.

## The Three Streams

### 1. Micro-SaaS Chrome Extensions ($340/month)

I built three Chrome extensions using GPT-4 for code generation and Cursor for debugging. Total build time: 14 hours across two weekends.

**Stack:**
- Manifest V3, vanilla JS (no framework overhead)
- Chrome Web Store one-time $5 developer fee
- Gumroad for license keys ($19 lifetime, $5/month subscription)

**Reality check:** The first extension took 8 hours because I fought Manifest V3 service worker lifecycle issues. GPT-4 hallucinated deprecated APIs twice. Cursor's `@codebase` context saved me on the third extension—build time dropped to 3 hours.

**Traffic source:** One Reddit post in r/productivity (12 upvotes) + one Product Hunt launch (47 upvotes, didn't make homepage). Organic Chrome Web Store search now drives 80% of installs.

**Maintenance:** 20 minutes/month reviewing crash reports in Sentry free tier. One breaking Chrome API change in 18 months required a 45-minute fix.

### 2. Digital Asset Packs on Gumroad ($180/month)

I create Notion templates, Figma component libraries, and Obsidian vaults. AI handles the grunt work; I curate and package.

**Workflow:**
1. Identify a specific workflow problem (e.g., "content calendar for solo newsletter operators")
2. Use Claude to generate 50+ database schemas, formulas, and view configurations
3. Build in Notion, stress-test with 500+ dummy entries
4. Record 15-minute Loom walkthrough
5. List at $27 with "pay what you want" minimum $12

**Numbers:** 12 products launched, 3 generate consistent revenue. Best performer: "Technical Blog SEO Vault" at $1,420 lifetime revenue. Worst: "Meeting Notes System" at $47 lifetime.

**The trap:** I initially tried generating entire products with AI and listing without testing. Refund rate hit 23%. Now I dogfood every template for two weeks before launch. Refund rate dropped to 2%.

### 3. Affiliate Content Site ($95/month)

A static Astro site reviewing developer tools. 47 articles, 3,200 sessions/month from organic search.

**AI's role:**
- Keyword research: Ahrefs (manual) → Claude clusters keywords into content briefs
- Outlines: I write the H2/H3 structure, Claude fills in comparison tables, spec sheets, FAQ sections
- Code samples: Cursor generates working examples for each tool's API
- Images: Midjourney for hero illustrations, Figma for comparison charts

**What I don't automate:** Personal experience sections, verdict summaries, pricing analysis. Readers spot generic AI prose instantly. My conversion rate on affiliate clicks is 3.8%—industry average is 1.2%.

**Costs:** $12/year domain, $0 hosting (Cloudflare Pages), $29/month Ahrefs, $20/month Cursor Pro.

## The Tool Stack That Stuck

| Tool | Monthly Cost | Use Case |
|------|-------------|----------|
| Cursor Pro | $20 | Code generation, refactoring, debugging |
| Claude Pro | $20 | Long-context reasoning, content structuring |
| GPT-4 API | ~$15 | Batch processing, classification tasks |
| Midjourney | $10 | Custom illustrations |
| Ahrefs | $29 | Keyword research, competitor analysis |
| Sentry | Free tier | Error monitoring |
| Gumroad | 10% + fee | Digital product delivery |
| Chrome Web Store | $5 one-time | Extension distribution |

**Total monthly tool cost: ~$94.** Revenue covers this 6.5x over.

## The Honest Limitation

**AI cannot replace distribution strategy.**

I know developers who build better extensions than mine but make $0 because they refuse to:
- Write a compelling Chrome Web Store description with screenshots
- Post in relevant communities without being spammy
- Build a simple landing page with email capture
- Respond to user support emails within 24 hours

The code is the easy part. AI writes 80% of my code now. But the 20% that's *not* code—positioning, support, iteration based on real feedback—still requires human judgment. I tried automating support with a GPT-powered chatbot. It hallucinated refund policies. I shut it down after three angry emails.

## What I'd Do Differently

Start with distribution, not product. Validate demand with a waitlist or pre-sale before writing a single line of code. My first extension had 40 waitlist signups before I built it. My third had zero—I built it because I wanted it. The first makes $220/month. The third makes $12.

## Getting Started This Weekend

If you want to test one stream with minimal risk:

1. **Pick one problem you personally have** that 50+ people complain about in a specific subreddit or Discord
2. **Build the smallest viable solution** in 4 hours max (extension, template, script)
3. **Charge $5-15** on Gumroad or Chrome Web Store
4. **Talk to every buyer** for the first month
5. **Iterate or kill it** based on actual usage, not assumptions

The AI tools lower the build cost to near zero. The market still rewards solving real problems for specific people. That part hasn't changed.
