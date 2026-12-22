# AI tools for passive income

# How I Built a $400/Month Passive Income Stack With AI Tools (And Where It Breaks)

I didn't set out to build a passive income empire. I set out to stop doing the same three tasks manually every week: writing product descriptions for my Etsy shop, formatting newsletters for a side project, and turning long-form YouTube transcripts into blog posts.

Six months in, the stack runs mostly unattended. It brings in roughly $400/month across three streams. Here's exactly what I use, what it costs, and where it still needs me.

## The Stack

### 1. Product Descriptions: Claude + Airtable + Make

**The problem:** 200+ vintage camera listings. Each needed a 150-word description with SEO keywords, condition notes, and a hook. I was spending 4-5 hours every Sunday batch-writing them.

**The solution:** 
- Airtable base with fields: `Item Name`, `Condition`, `Key Features`, `Target Keywords`, `Generated Description`
- Make (formerly Integromat) scenario: watches for new rows → sends prompt to Claude API → writes result back to Airtable
- Prompt template stored in Airtable so I can tweak without touching code

**Cost:** ~$15/month in Claude API credits (Opus for the first 50, then Sonnet for bulk). Make free tier handles the volume.

**Output quality:** 85% publish-ready. The other 15% need a human pass—usually because Claude hallucinates a feature (claims a camera has "built-in light meter" when it's an accessory shoe) or misses a flaw I noted in the condition field.

**Time saved:** 4 hours/week → 30 minutes review.

### 2. Newsletter Formatting: GPT-4o + Zapier + Beehiiv

**The problem:** A weekly curation newsletter (2,500 subscribers) pulling from 15 RSS feeds. Manual formatting in Beehiiv took 90 minutes: pulling articles, writing one-sentence summaries, adding subject lines, scheduling.

**The solution:**
- Zapier: RSS feed trigger → OpenAI API (GPT-4o) with a strict prompt: "Summarize in one sentence, 25 words max. Tone: curious practitioner. No marketing fluff." → creates draft in Beehiiv
- Separate Zap for subject line generation: feeds the top 3 summaries → "Write a subject line under 50 chars. No clickbait. Example: 'Why your film scans look flat'"
- I review drafts Thursday night, hit send Friday morning

**Cost:** ~$8/month OpenAI. Zapier free tier (100 tasks/month covers it).

**Output quality:** Subject lines average 42% open rate (industry avg ~35%). Summaries occasionally miss the *why it matters* angle—I rewrite maybe 2 of 12 per issue.

**Time saved:** 90 minutes → 15 minutes.

### 3. YouTube-to-Blog: Whisper + GPT-4o + WordPress API

**The problem:** 45-minute technical tutorials on analog photography. I wanted companion blog posts for SEO without rewatching and rewriting.

**The solution:**
- Local Whisper (large-v3 model) on my M1 Mac—transcribes 45 min in ~3 minutes, zero cost
- Python script: chunks transcript by topic (uses timestamps from Whisper) → sends each chunk to GPT-4o with prompt: "Convert to blog section. Keep code blocks intact. Add H2 headers. Preserve the instructor's voice. Target 8th-grade reading level."
- WordPress REST API creates draft post with categories, tags, featured image from video thumbnail

**Cost:** $0 for transcription. ~$12/month OpenAI for 8 videos.

**Output quality:** 70% publish-ready. Whisper struggles with technical terms ("Push processing" → "push prose sing"). GPT-4o occasionally invents transitions that don't exist in the video. I spend 20 minutes per post cleaning up.

**Time saved:** 3 hours/video → 20 minutes.

## The Numbers

| Stream | Monthly Revenue | Monthly Cost | Net | Hours/Month |
|--------|----------------|--------------|-----|-------------|
| Etsy descriptions | $180 | $15 | $165 | 2 |
| Newsletter (sponsors) | $150 | $8 | $142 | 1 |
| Blog (affiliate/ads) | $95 | $12 | $83 | 1.5 |
| **Total** | **$425** | **$35** | **$390** | **4.5** |

Revenue isn't passive—it's *deferred labor*. I front-loaded 40 hours building the automations. Now it's 4.5 hours/month maintenance.

## Where It Breaks (The Honest Part)

**1. Drift.** Prompts that worked in month 1 produce worse output by month 4. The model updates, my inventory changes, my voice evolves. I schedule a "prompt audit" every 6 weeks—re-run 20 samples, compare to current output, adjust.

**2. Hallucination in structured data.** Claude confidently outputs JSON with a `film_format` field set to "120" for a 35mm camera. My Make scenario now validates against a known-values list before writing to Airtable. Took three corrupted listings to learn that.

**3. Platform risk.** Beehiiv's API changed a field name last quarter. Zapier errored silently—drafts created but not scheduled. I lost a Friday send. Now I have a dead-man's switch: a simple uptime monitor hits the Zapier webhook URL daily. If it fails, I get a Pushover alert.

**4. The "good enough" trap.** 85% quality feels done. But the 15% compounds: wrong camera specs → returns → bad reviews → algorithm penalty. I still review every listing. The stack removes *drafting*, not *judgment*.

## What I'd Build Next

If I had another 20 hours:
- **Automated prompt testing:** Feed 100 historical inputs through old vs. new prompts, score with a rubric, flag regressions
- **Human-in-the-loop dashboard:** Single view showing all pending reviews across three streams, with one-click approve/edit/reject
- **Cost guardrails:** Hard stop if daily API spend exceeds $2 (catches runaway loops)

## The Meta Lesson

AI didn't give me passive income. It gave me *compressible* income. The work is still there—it's just concentrated in prompt engineering, validation logic, and monitoring. The leverage comes from doing that work *once* instead of every week.

If you're building this, start with the task you hate most. Automate the *drafting*, not the *deciding*. And instrument everything so you know when it dr
