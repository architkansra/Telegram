# AI workflows

# How I Built an AI Workflow That Actually Saves Me 15 Hours a Week

I've been automating parts of my content operation for three years. Most "AI workflow" articles show you a diagram with five tools connected by arrows and call it a day. That's not a workflow. That's a wish list.

Here's what I actually use, where it breaks, and the one thing nobody tells you about maintenance.

## The Stack That Stuck

After burning through $2,400 on tools I abandoned, my production line settled on four pieces:

**Obsidian** for capture and structuring. I use the Dataview plugin to query notes by tag, status, and word count. My "ready to draft" query pulls 12–18 articles at any moment.

**Claude (Opus)** for first drafts. I feed it a structured prompt with: target audience, angle, three required examples, word count range, and my voice guide (a 400-word sample of my previous writing). Cost: ~$0.80 per 2,000-word draft.

**Notion** for editorial calendar and client handoff. Custom properties: stage, target keyword, internal links needed, fact-check status, publish deadline. Kanban view moves cards from "Outline" → "Draft" → "Edit" → "Approved" → "Scheduled."

**Zapier** connects the gaps. When a Notion card hits "Approved," it pushes to Webflow CMS, adds internal links via API, and notifies Slack. Three zaps, 14 steps total. Runs ~$29/month on the Professional plan.

## The Prompt Template That Works

I don't improvise prompts. I use a template stored in Obsidian, duplicated per article:

```
Role: Senior B2B technology writer with 10 years covering dev tools and infrastructure
Audience: Engineering managers at 50–500 person companies
Angle: [One specific argument this piece makes]
Required examples: [3 concrete scenarios with company names anonymized]
Word count: 1,800–2,200
Voice guide: [Paste 400-word sample]
Constraints: No hedging language. No "in today's world." Use active verbs. One metaphor maximum.
Output: Markdown with H2/H3 structure, bullet points where appropriate
```

This produces a usable first draft 70% of the time. The other 30% needs structural surgery—wrong angle, missing the audience, or hallucinating a statistic.

## Where the Time Actually Goes

People assume AI eliminates writing. It doesn't. It shifts the bottleneck.

| Task | Before AI | After AI |
|------|-----------|----------|
| Research & outline | 3 hrs | 45 min |
| First draft | 4 hrs | 20 min (prompt + generate) |
| Fact-check & correction | 1 hr | 2.5 hrs |
| Editing for voice | 2 hrs | 1.5 hrs |
| Formatting & CMS | 1 hr | 15 min |
| **Total** | **11 hrs** | **~5.5 hrs** |

Fact-checking *increased* because Claude invents plausible-sounding API endpoints, depreciation schedules, and case study metrics. I now keep a "verified snippets" database in Notion—real numbers, real quotes, real URLs—that I paste into prompts as context. Cuts hallucination rate from ~40% to ~12%.

## The Limitation Nobody Mentions

**Prompt rot.**

Three months ago, my voice guide produced drafts that sounded like me. Today, they sound like a generic LinkedIn thought-leadership post. The model updated. My writing evolved. The prompt didn't.

I rewrite the voice guide sample every 6–8 weeks. I add new "negative constraints" when I catch new tics ("stop using 'delve'"). I version-control prompts in a Git repo with commit messages like "v3.2 — removed 'landscape' ban, added 'no rhetorical questions' rule."

If you don't treat prompts like code—versioned, tested, documented—they decay. The workflow becomes a liability.

## One Concrete Test Before You Build

Don't start with tools. Start with one article type you write repeatedly. Run it through this cycle manually three times:

1. Time every step with a stopwatch
2. Note exactly where you hesitate, re-read, or fix the same error
3. Ask: "Could a structured prompt + tool X handle this specific step?"

If the answer is yes for 60%+ of your time, build the workflow. If not, you're automating the wrong thing.

---

*Currently running this system for 4 clients + 2 personal sites. Total monthly tool cost: $147. Time saved vs. manual: ~60 hours. Most expensive mistake: paying for Jasper for 8 months before realizing I only needed better prompts for Claude.*
