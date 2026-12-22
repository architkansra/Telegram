# Content automation

# How I Automate 80% of My Content Production Without Losing Quality

I used to spend 12 hours a week just on content creation. Now it's closer to 2.5. The difference isn't AI replacing my judgment—it's a systematic pipeline that handles the mechanical work so I only make decisions that actually matter.

## The Pipeline That Changed Everything

**Step 1: Topic mining (15 minutes weekly)**

I pull from three sources that never run dry:
- Ahrefs Content Gap on my top 5 competitors—filters for KD under 25, volume over 500
- AnswerThePublic exports for "how to" + [my niche] questions, sorted by search volume
- My own Search Console data: pages ranking positions 8-20 that could climb with better content

This gives me 40-50 vetted topics per session. I tag each in Notion with intent (informational, commercial, comparison) and target word count.

**Step 2: Outline generation (5 minutes per piece)**

I use a custom GPT prompt that takes my topic + intent + target word count and returns:
- H2/H3 structure with target keywords per section
- Required data points (stats, prices, specs) with citation placeholders
- Internal link opportunities from my existing library
- FAQ schema-ready questions

The prompt took three iterations to dial in. Version one gave me generic outlines. Version three knows my site's voice, typical paragraph length, and which competitors I reference.

**Step 3: First draft (8-12 minutes per 2,000 words)**

I feed the outline into Claude with a system prompt that includes:
- My style guide (sentence length, transition preferences, banned phrases)
- 10 examples of my best-performing posts
- Specific formatting rules: tables for comparisons, bullet scans every 300 words, one personal anecdote per H2

Output lands in a Google Doc via Zapier. I don't touch the draft yet.

**Step 4: Human pass (20-30 minutes per piece)**

This is where the 80/20 happens. I only:
- Verify every statistic against primary sources
- Replace generic examples with specific ones from my experience
- Adjust tone in the intro and conclusion
- Add screenshots, custom charts, or product photos
- Insert internal links with descriptive anchor text

Everything else—transitions, definitions, standard explanations—stays as generated.

**Step 5: Publish automation (3 minutes)**

A Make (formerly Integromat) scenario:
1. Pulls finalized doc from "Ready" folder in Google Drive
2. Creates WordPress draft via REST API
3. Applies schema markup based on post type
4. Sets featured image from my organized media library (naming convention: `slug-primary-keyword.jpg`)
5. Schedules based on my editorial calendar in Airtable
6. Pushes to IndexNow and pings my sitemap

## The Tools Stack (Actual Costs)

| Tool | Monthly Cost | Purpose |
|------|-------------|---------|
| Ahrefs Lite | $99 | Topic research, gap analysis |
| Claude Pro | $20 | Draft generation |
| Make (Core) | $9 | Publish automation |
| Notion | $8 | Topic database, editorial calendar |
| Airtable | $20 | Scheduling, status tracking |
| Zapier | $19.99 | Doc-to-drive bridge |
| **Total** | **~$176** | **Replaces ~$2,000/mo in freelance costs** |

## Numbers That Matter

- **Published posts/month:** 28 (was 8)
- **Average time/post:** 38 minutes (was 90+)
- **Organic traffic growth:** 340% over 14 months
- **Posts ranking top 3:** 47 (was 12)
- **Cost per published post:** $6.28 fully loaded

## The Honest Trade-Off

**You lose serendipity.**

When I wrote every word myself, unexpected connections emerged mid-draft—a competitor's weakness I'd noticed, a customer conversation from Tuesday, a failed experiment from last year. The pipeline suppresses that. I've mitigated it by keeping a "swipe file" in Notion of random insights, forcing myself to insert at least one per post during the human pass. But it's not the same. Some posts feel *competent* rather than *alive*.

If your brand depends on distinctive voice—think personal finance bloggers, niche reviewers, opinionated analysts—automate the skeleton, not the soul. I know creators who went further and regret it. Their traffic held but newsletter reply rates dropped 60%.

## What I'd Tell My Past Self

Start with just Step 4. Keep writing drafts. Build the human pass checklist first—what *must* you verify, what *must* you personalize. Then automate backward from there. The publish automation (Step 5) is the easiest win and saves the most drudgery. The outline generator (Step 2) is the highest leverage. The draft generation (Step 3) is the most tempting to over-optimize—don't. Good enough is the goal.

The pipeline isn't magic. It's just decisions made once, executed repeatedly. Which is exactly what automation should be.
