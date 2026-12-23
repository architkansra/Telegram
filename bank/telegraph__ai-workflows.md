# AI workflows

# How I Cut My Content Production Time by 70% With AI Workflows (And Where It Still Fails Me)

I used to spend six hours writing a 2,000-word article. Research, outline, draft, edit, format, publish. Now the same piece takes me ninety minutes on a good day, two hours when I'm distracted.

The difference isn't magic. It's a pipeline I built over eighteen months of trial and error. Here's exactly how it works, what tools I use at each stage, and the one place where the whole thing still falls apart.

## The Pipeline Overview

**Input:** Raw idea or client brief  
**Output:** Published article, newsletter version, three social posts, one tweet thread  
**Time:** 90–120 minutes total  
**Tools:** 7 core tools, 3 supporting tools, zero custom code

---

## Stage 1: Research & Outline (15 minutes)

**Tools:** Perplexity Pro, Notion, my swipe file

I start every piece in Perplexity with a specific prompt template saved in Notion:

> "Research [topic] for a practitioner audience. Give me: 1) 5–7 contrarian or non-obvious insights, 2) specific numbers/studies with citations, 3) common misconceptions, 4) 3 real-world examples with outcomes. Format as bullet points I can paste directly into an outline."

Perplexity returns cited sources. I verify the top three claims manually—that's non-negotiable. Hallucinated stats have burned me twice.

Then I dump everything into a Notion page using my outline template:
- Hook (one sentence)
- Thesis (one sentence)
- 5–7 section headers
- Key evidence per section
- Counterargument I'll address
- CTA

This template lives in Notion's template gallery. Duplicate, fill, done.

---

## Stage 2: First Draft (45 minutes)

**Tools:** Claude 3.5 Sonnet (via API), my prompt library

I don't chat with Claude. I run a structured prompt chain through a simple Python script I wrote (200 lines, no framework). Each stage gets its own system prompt and context window.

**Prompt 1 — Voice setup (runs once per session):**
```
You are a practitioner who's built and sold three SaaS products. 
You write like you're explaining something to a smart friend over coffee. 
No corporate speak. No "in today's world." 
Use contractions. Start sentences with "And" or "But." 
One idea per paragraph. Max 3 sentences per paragraph.
```

**Prompt 2 — Section by section:**
```
Write section [X] of this outline. 
Context: [previous sections + research notes]
Constraint: Include at least one specific number, tool name, or personal anecdote.
Length: 150–250 words.
```

**Prompt 3 — Transitions:**
```
Read the full draft. Rewrite only the transition sentences between sections. 
Make them feel inevitable, not formulaic.
```

I review each section as it generates. About 30% gets rewritten immediately. The other 70% is usable with light editing.

---

## Stage 3: Edit & Polish (20 minutes)

**Tools:** Hemingway Editor, Grammarly (free), read-aloud

Hemingway catches my worst habits: passive voice, adverb clutter, sentences over 25 words. I aim for Grade 7–8 readability. Not because my audience is unsophisticated—because cognitive load kills retention.

Grammarly catches the typos Hemingway misses. I ignore 40% of its style suggestions.

Then I read the whole thing aloud. My mouth catches what my eyes miss: rhythm breaks, repeated words, sentences that sound written instead of spoken. This step is non-negotiable. Skip it once, regret it forever.

---

## Stage 4: Format & Repurpose (15 minutes)

**Tools:** Notion → Markdown → Ghost/Substack, Typefully, Canva template

Notion exports clean Markdown. One click publishes to Ghost (my blog) and Substack (newsletter) via their APIs. I use a Zapier webhook—set up once, never touched.

For social, I have a Typefully thread template:
- Tweet 1: Hook + thesis
- Tweets 2–6: One insight per tweet, numbered
- Tweet 7: Counterargument
- Tweet 8: CTA to full article

Canva template for the LinkedIn carousel: same insights, visual format. Takes four minutes to swap text.

---

## The Numbers That Matter

| Metric | Before | After |
|--------|--------|-------|
| Time per 2K-word article | 6 hours | 1.5–2 hours |
| Articles per month | 4 | 12–16 |
| Revenue per article (avg) | $400 | $380 |
| Editor revisions requested | 3–4 rounds | 0–1 rounds |

Revenue per article dropped slightly because I take on lower-budget clients now that volume is easy. Total monthly revenue tripled.

---

## Where This Still Fails Me

**The pipeline cannot originate genuine insight.**

It synthesizes, structures, and polishes. But the contrarian angle in Stage 1? I have to provide it. The personal anecdote in Stage 2? I have to supply it. The counterargument that makes the piece worth reading? Mine.

When I feed the pipeline a generic topic—"productivity tips for remote workers"—it produces competent filler. When I feed it "why I deleted my Notion workspace after three years and what I use instead," it produces my best-performing pieces.

The workflow amplifies signal. It doesn't generate signal.

I learned this the hard way: three articles published last quarter that hit every technical mark—readability, structure, SEO, zero typos—and flatlined. No shares, no replies, no leads. They had no *me* in them.

---

## What I'd Build Next If I Had Time

A feedback loop. Currently, performance data (views, dwell time, conversions) lives in four different dashboards. I want one weekly digest that tells me: "Articles with personal anecdotes in the first 200 words get 3.2x more newsletter signups." Then feed that back into the prompt library automatically.

But that's a weekend project that keeps becoming next weekend's project. The pipeline works. The meta-pipeline doesn't exist yet.

---

## Start Small

You don't need seven tools. You need one repeatable process.

Pick your most frequent content type. Document every step you take. Find the step you hate most. Automate or AI-assist *only that step*. Measure. Repeat.

My pipeline started as "use Claude to write outlines." Everything else accreted over eighteen
