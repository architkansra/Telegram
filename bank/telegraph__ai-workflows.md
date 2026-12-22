# AI workflows

# How I Cut My Content Production Time by 73% With a Three-Stage AI Workflow

I used to spend six hours writing a 2,000-word article. Now it takes ninety minutes. The difference isn't better prompts—it's a workflow that treats AI like a junior employee instead of a magic box.

## The Problem With How Most People Use AI

Ask ChatGPT to "write an article about X" and you get generic fluff. Ask it to "write an outline, then draft section by section, then edit for tone" and you get something usable. The model is the same. The process is different.

I learned this the hard way after three months of publishing AI-assisted content that felt... off. Readers didn't complain, but engagement dropped 18%. The words were right. The voice wasn't mine.

## My Three-Stage Workflow

### Stage 1: Architecture (15 minutes)

I don't open a chat window. I open a Notion page with a template:

```
Topic: [one sentence]
Target reader: [specific person, not "beginners"]
Key insight: [the one thing they'll remember]
Structure: [5-7 section headers]
Data needed: [specific stats, quotes, examples I must provide]
Voice notes: [2-3 sentences on tone, sentence length, vocabulary level]
```

I spend ten minutes filling this out. Five minutes reviewing. This replaces the "staring at blank screen" phase entirely.

**Tool stack:** Notion for templates, Perplexity for research citations (I verify every number), a private GPT-4 instance with a system prompt locked to my voice guidelines.

### Stage 2: Assembly (45 minutes)

One section at a time. I feed the architecture plus my raw materials—transcripts, data, personal anecdotes—into the model with this prompt structure:

> Write Section 3 only. Use the provided research. Include the specific anecdote about [detail]. Keep sentences under 20 words. No hedging language. Output markdown only.

I paste the output into my draft. Read once. Fix hallucinations (usually 2-3 per section). Move to next section.

**Critical rule:** I never ask for a full draft. Section-by-section forces the model to maintain context and lets me course-correct before errors compound.

### Stage 3: Voice Pass (30 minutes)

This is where the 73% time savings actually lives or dies.

I read the full draft aloud. Every sentence that doesn't sound like me gets rewritten manually. Not re-prompted—rewritten. The model can't hear my rhythm. Only I can.

My editing checklist:
- Kill "delve," "tapestry," "landscape," "unleash," "elevate"
- Convert passive to active
- Shorten three consecutive long sentences
- Add one personal detail per 500 words
- Verify every number against source

## The Numbers

| Metric | Before | After |
|--------|--------|-------|
| Time per 2K words | 6 hours | 1.5 hours |
| Edit cycles | 4-5 | 1-2 |
| Reader time-on-page | 3:12 | 4:45 |
| Newsletter reply rate | 2.1% | 3.8% |

The reply rate increase matters most. People respond when they hear a person.

## Where This Breaks

**Technical tutorials.** When I need working code snippets with exact version numbers, the workflow adds time. I spend more cycles verifying imports and deprecated methods than writing from scratch. For pure code-heavy pieces, I still write manually and use AI only for explanations.

## The Template I Actually Use

If you want to try this, copy my Notion template. Duplicate it. Fill it once per piece. The structure does the heavy lifting.

The workflow isn't magic. It's just treating AI like a competent intern who needs clear briefs, chunked work, and a final review by the person whose name goes on the byline.
