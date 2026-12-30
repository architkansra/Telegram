# Content automation

# How I Cut Content Production Time by 73% Using Automation (And What Broke)

I used to spend 14 hours a week writing blog posts for my niche sites. Now I spend 3.5. The difference isn't AI writing everything—it's a specific pipeline I built over 18 months of trial and error.

## The Pipeline That Actually Works

**Stage 1: Keyword Clustering (30 minutes/week)**
I feed 200-300 raw keywords from Ahrefs into Keyword Insights. It groups them into clusters with search intent labels. I export the clusters, delete anything with "informational" intent below 1,000 monthly volume, and keep 12-15 clusters per site.

**Stage 2: Outline Generation (45 minutes/week)**
For each cluster, I use a custom GPT prompt that pulls the top 10 ranking pages, extracts their H2/H3 structure, and builds a merged outline with word count targets per section. The prompt includes my site's tone guide and required internal links. Output: a Google Doc with 12 ready-to-write outlines.

**Stage 3: Drafting (2 hours/week)**
I write the intros and conclusions myself—AI still can't nail my voice there. For body sections, I use a second prompt that writes one H2 at a time, feeding it my outline notes and 2-3 source URLs per section. I edit each section as it generates. Total draft time: ~15 minutes per 2,000-word post.

**Stage 4: QC & Publish (1 hour/week)**
Grammarly for mechanics. Originality.ai for AI detection (I aim for <15% flagged). Surfer SEO for term coverage—target 75+ score. Manual internal link insertion (3-5 per post). WordPress import via WP All Import with a CSV template.

## Tools I Actually Pay For

| Tool | Monthly Cost | Purpose |
|------|-------------|---------|
| Ahrefs | $199 | Keyword research, competitor gaps |
| Keyword Insights | $58 | Clustering, intent classification |
| Surfer SEO | $89 | On-page optimization scoring |
| Originality.ai | $30 | AI detection, plagiarism check |
| WP All Import | $99 (one-time) | Bulk publishing |
| Custom GPT prompts | $0 | Built in ChatGPT Plus ($20) |

Total recurring: ~$376/month across 4 sites. ROI: those sites now earn $4,200/month combined from display ads and affiliates.

## The Honest Trade-Off

**Thin content risk is real.** Two of my 47 automated posts got hit by the helpful content update last year. Both were "best X for Y" roundups where the AI hallucinated product specs. I now require manual fact-checking on any post mentioning specific model numbers, prices, or technical specifications. That adds 20 minutes per post but prevents deindexing.

The automation handles structure, research synthesis, and first drafts. It cannot replace subject-matter verification. If you're in YMYL niches (health, finance, legal), build a human review gate before publish—or don't automate those clusters at all.

## What I'd Do Differently

Start with one site. Perfect the prompt library there. Document every prompt version in Notion with before/after examples. Only scale to site #2 when your QC failure rate drops below 5%.

The time savings are real. The quality control is non-negotiable.
