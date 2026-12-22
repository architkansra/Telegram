# Content automation

# How I Automate 80% of My Content Production Without Losing Quality

I used to spend 15 hours a week writing blog posts. Now I spend three. The other twelve go to strategy, outreach, and the work that actually moves revenue.

Here's the system I built, piece by piece.

## The Stack That Runs It

**Research & Ideation:** Ahrefs Content Explorer + AnswerThePublic (free tier). I pull 50 keywords monthly, filter for KD under 30 and volume over 500, then cluster them into topic groups. Takes 45 minutes.

**Outlining:** I feed the keyword clusters into a custom GPT prompt that outputs detailed outlines with H2s, H3s, target word counts per section, and internal link suggestions. The prompt is 200 words long and took me six iterations to dial in. Cost: $0.03 per outline.

**Drafting:** Same GPT, different prompt. Writes 2,000-word drafts in 90 seconds. I use temperature 0.3, max tokens 3,000. The drafts come back at about 70% publish-ready.

**Editing:** This is where the time goes. I spend 25 minutes per post rewriting intros, adding screenshots from my actual dashboard, swapping generic examples for specific ones from my sites, and inserting the internal links the outline suggested. Grammarly Pro catches the rest.

**Publishing:** Zapier pushes from Google Docs → WordPress draft → adds categories, tags, featured image from Unsplash API, schedules. Zero manual clicks.

## The Numbers

| Metric | Before Automation | After |
|--------|-------------------|-------|
| Posts/month | 4 | 16 |
| Hours/post | 3.75 | 0.75 |
| Avg. position (3 mo) | 12.4 | 8.1 |
| Organic traffic/mo | 3,200 | 11,800 |

The traffic jump wasn't just volume. It was consistency. Publishing every Tuesday and Thursday for eight months straight built topical authority that sporadic posting never did.

## The Prompt That Made The Difference

Most people ask AI to "write a blog post about X." That produces garbage.

My drafting prompt specifies:
- Target audience (solopreneurs doing $5-50k/mo)
- Tone (practitioner, not professor)
- Forbidden phrases ("in today's world," "game-changer," "unlock")
- Required elements: one personal anecdote, one specific number, one tool name, one honest drawback
- Structure: problem → solution → proof → caveat → next step

I store this in a Notion database. Version 14 is current. Version 1 was unusable.

## Where It Breaks

**Product reviews.** I tried automating "best X for Y" posts. The AI hallucinates specs, invents features, and can't compare real-world usage. I still write those myself. Two hours each. Worth it—they convert at 4.2% vs 0.8% for informational posts.

**Opinion pieces.** Anything requiring a genuine take: "Why I stopped using Notion," "The case against course creators." Automation flattens voice into something that reads like a LinkedIn thought-leader post. My readers notice.

## The Maintenance Tax

Every six weeks I spend a Saturday:
- Re-testing 20 random prompts against current SERPs
- Updating the outline prompt for new SERP features (AI overviews, video carousels)
- Checking Zapier logs for failed runs
- Refreshing the internal link database

Four hours. If I skip it, quality drifts. Last time I skipped two cycles, three posts published with broken image alt tags and a dead internal link. Google Search Console caught it before readers did.

## What I'd Tell My Past Self

Don't start with the tools. Start with one post. Document every step you take to produce it. Then ask: which of these steps could a machine do 80% as well in 5% of the time?

Automate that step. Test the output. If it passes, move to the next step.

The system didn't appear overnight. It grew from one annoying task (formatting WordPress drafts) to the whole pipeline. The Zapier connection alone saved me 40 minutes a week. That was the gateway drug.

## The Trade-Off

You lose serendipity. When I wrote every word myself, I'd stumble into new angles mid-sentence. A phrase would trigger a connection to something I read three weeks ago. The post would become something I hadn't planned.

Automation follows the outline. It doesn't wander.

I get that back by keeping one post a month fully manual. No AI. No outline. Just me and a blank doc. Those posts rarely rank as well, but they get the most replies. Readers know the difference.

---

*Want the actual prompts and Zapier template? I shared them in the [free resource library](/resources) — no email gate, just a direct download.*
