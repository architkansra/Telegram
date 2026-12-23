# AI workflows

# How I Built an AI Workflow That Actually Saves Me 15 Hours a Week

I spent six months trying to make AI useful for my daily work. Most attempts failed. The breakthrough wasn't a better model—it was treating AI like a junior employee who needs clear processes, not magic prompts.

## The Setup That Stuck

I run a content agency with three writers and two editors. Our bottleneck was always research and first drafts. Here's the workflow that survived past the novelty phase:

**Research phase (30 minutes → 8 minutes)**
- Feed the topic into Perplexity with this exact prompt: "Give me 10 specific statistics with sources, 5 expert quotes with names/titles, and 3 counterarguments for [topic]. Format as bullet points I can copy-paste."
- Dump results into a Notion page tagged #research
- Writer scans, deletes hallucinations (usually 15-20%), adds 2-3 primary sources from their own network

**Outline phase (45 minutes → 12 minutes)**
- Paste research into Claude with: "Create a detailed outline for a 2,000-word article. Include H2s, H3s, target word count per section, and one data point or quote per subsection. Write for [specific audience persona]."
- Editor reviews in 5 minutes, adjusts structure
- Writer gets a skeleton they can't stare at blankly

**Draft phase (3 hours → 45 minutes)**
- Writer feeds outline section-by-section into Claude: "Write section 2.1 (target 350 words). Tone: conversational expert. Include the statistic about [X]. No markdown, no intro/conclusion fluff."
- They edit each section as it arrives, not after the whole thing
- Average edit pass: 2 rounds per section

**Polish phase (unchanged)**
- Human editor still does final pass. AI misses brand voice nuances, legal risks, and the weird transitions only humans catch.

## The Tools That Earned Their Keep

| Tool | Monthly Cost | What It Replaced |
|------|-------------|------------------|
| Perplexity Pro | $20 | 2 hours manual Googling per article |
| Claude Pro | $20 | First drafts + outline generation |
| Notion AI | $10 | Formatting, summarizing meeting notes |
| Zapier | $30 | Moving research → Notion → writer assignments |

Total: $80/month. We produce 16 articles monthly. That's $5/article for the AI layer. My writers' effective hourly rate jumped from $45 to $68 because they spend time on judgment, not typing.

## The One Prompt Template I Use Daily

```
Role: [senior B2B tech writer / conversion copywriter / etc.]
Task: [specific deliverable]
Constraints: 
- Word count: [exact number]
- Include: [specific data point/quote]
- Avoid: [jargon, passive voice, "in today's world" openings]
- Format: [plain text / markdown / HTML]
Context: [2-sentence audience description + goal]
Example: [paste one paragraph of your best existing work]
```

The example line cut revision rounds by 60%. Models mimic patterns better than they follow instructions.

## Where This Still Breaks

**Technical accuracy.** Last month Claude confidently cited a 2023 API change that never happened. Perplexity gave a statistic from a 2019 study labeled "2024 data." My writers now verify every number against the original source—adds 10 minutes per article but prevents corrections that cost client trust.

**Voice consistency.** The system works for "informative professional" tone. It fails at "witty founder newsletter" or "grumpy sysadmin blog." We don't force it. Those pieces stay 100% human.

**Context window limits.** For articles over 3,000 words, Claude loses the thread halfway through. We split into separate chats per major section, but transitions suffer. Not solved yet.

## The Metric That Matters

Not time saved. **Revision requests from clients dropped from 2.3 per article to 0.4.** Writers have bandwidth to think instead of type. Editors coach instead of rewrite. The AI didn't replace judgment—it cleared the clutter so judgment gets applied where it counts.

---

*Want the Notion template? Reply "template" and I'll share the duplicate link. No email capture, no newsletter funnel—just the workspace.*
