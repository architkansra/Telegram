# Content automation

# How I Automate 80% of My Content Production Without Losing Quality

I used to spend 15 hours a week writing, editing, and formatting blog posts. Now I spend three. The difference isn't AI magic—it's a repeatable system that handles the mechanical work while I focus on the parts that actually require judgment.

## The System Architecture

**Layer 1: Idea Capture & Triage**
Every topic lands in a Notion database with three fields: working title, target keyword (from Ahrefs, minimum 500 monthly searches, KD under 30), and content angle. I batch-add 20-30 ideas every Monday morning. Takes 45 minutes.

**Layer 2: Outline Generation**
A custom GPT prompt takes the keyword and angle, pulls the top 10 ranking pages via DataForSEO API, extracts their H2/H3 structure, and builds a merged outline with unique gaps highlighted. Cost: $0.03 per outline. I review each in 90 seconds—delete redundant sections, add my proprietary frameworks, reorder for narrative flow.

**Layer 3: First Draft Production**
The same prompt writes 2,000-2,500 words section by section, not all at once. I feed it my voice samples (five previous posts), style guide (active voice, max 22-word sentences, one metaphor per 500 words), and the approved outline. Output lands in a Google Doc via Make.com webhook.

**Layer 4: Human Edit Pass**
This is the only non-negotiable manual step. I spend 25-35 minutes per post: fact-check every statistic, replace generic examples with client case studies, insert internal links (minimum 3, maximum 7), add custom screenshots. Grammarly catches the rest.

**Layer 5: Publishing Pipeline**
Another Make.com scenario: pulls the edited Doc, converts to WordPress blocks via WP REST API, injects schema markup, sets featured image from my Unsplash collection (tagged by topic), schedules for Tuesday/Thursday 9 AM EST. Zero clicks after I move the Notion status to "Ready."

## Tools & Costs (Monthly)

| Tool | Purpose | Cost |
|------|---------|------|
| Notion | Idea database, status tracking | $0 (personal) |
| Ahrefs | Keyword research | $99 |
| DataForSEO | SERP scraping for outlines | $40 |
| OpenAI API | GPT-4 Turbo for drafting | $120-180 |
| Make.com | Workflow automation | $29 |
| Grammarly Business | Editing safety net | $15 |
| WordPress + Rank Math | Publishing & SEO | $0 (self-hosted) |

**Total: ~$300-360/month for 25-30 published posts.** That's $10-14 per post versus $150-300 I used to pay freelancers.

## The One Trade-Off I Accept

The system produces structurally sound, SEO-optimized content that ranks. But it cannot originate *new* frameworks. Every proprietary concept—my "Content Compass" model, the "3-2-1 Repurposing Rule," the "Zero-Click Trust Metric"—came from me staring at a blank page, not from a prompt. Automation amplifies distribution of original thinking. It doesn't replace the thinking itself.

If you automate the thinking, you get generic commodity content that ranks for two weeks then disappears. I learned that the hard way with 47 posts in Q2 2023 that now get zero traffic.

## My Quality Gate Checklist

Before any post moves from "Draft" to "Ready" in Notion, it must pass:

- [ ] Primary keyword in H1, first 100 words, and two H2s
- [ ] Minimum three original data points (my analytics, client results, proprietary research)
- [ ] Zero "in today's world" or "delve into" phrases
- [ ] At least one vulnerable admission or failed experiment
- [ ] Custom visual (screenshot, chart, diagram) every 400 words
- [ ] Internal links to two pillar pages and one recent post
- [ ] Meta description under 155 characters with active verb

## Scaling Decision Matrix

| Monthly Posts | Recommended Approach |
|---------------|---------------------|
| 1-4 | Manual with AI editing assist only |
| 5-12 | Semi-auto: AI outlines + human drafts |
| 13-30 | Full system as described above |
| 30+ | Add dedicated editor; split outline/draft/review across two people |

I'm currently at 28 posts/month. Next quarter I'll hire a part-time editor to handle Layer 4 so I can push to 40 without quality decay. The system scales; my attention doesn't.

---

**Start small.** Pick one repetitive task—outline research, meta description writing, internal link auditing—and build a single Make.com scenario for it. Run 10 posts through. Measure time saved versus quality delta. Only then add the next layer.
