# AI workflows

# How I Built an AI Workflow That Actually Saves Me 12 Hours a Week

I spent six months stitching together tools that promised to "revolutionize my productivity." Most created more work than they solved. The system I use now isn't flashy—it's three connected pipelines that handle the repetitive parts of my writing, research, and client work. Here's exactly how it runs.

## The Core Principle

Every tool in this stack must pass one test: **does it remove a decision I make more than three times a week?** If I'm still choosing between options, the workflow isn't automated—it's just digitized.

## Pipeline 1: Research to Outline (2.5 hours → 20 minutes)

**Tools:** Feedly Pro ($8/month) → Notion database → custom GPT prompt → Obsidian

**The flow:**

1. Feedly aggregates 47 newsletters and RSS feeds into three topic boards: "client industries," "craft," "business models." I scan headlines once each morning—five minutes max.
2. Anything worth keeping gets forwarded to a Notion database via the "Save to Notion" Chrome extension. Tag field is mandatory: `client-A`, `internal`, `reference`, `swipe-file`.
3. A daily cron job (Notion API + GitHub Actions) pulls items tagged `client-A` or `internal` and feeds them into a prompt I refined over 40 iterations:

```
You are a senior strategist. Given these 8-12 articles, produce:
- 3 strategic implications for [client name/our business]
- 5 specific angles we could pursue this quarter
- 2 contrarian takes worth testing
- 1 "so what" summary for the founder
Format as markdown. No fluff.
```

4. Output lands in Obsidian as a dated note with backlinks to source articles. I review, add context, and the outline is done.

**Numbers that matter:** 47 sources → ~12 relevant items/week → 3 client-ready briefs. The prompt cost averages $0.18 per run (GPT-4o, ~2,200 tokens in, ~800 out).

**The trade-off:** I miss serendipity. The filter only surfaces what matches existing tags. Once a quarter I manually browse 20 random sources to catch blind spots.

## Pipeline 2: Draft to Polish (4 hours → 1 hour)

**Tools:** Voice memos (iOS) → Whisper API → Claude 3.5 Sonnet → Google Docs → Hemingway Editor

**The flow:**

1. I walk and dictate raw sections—messy, repetitive, thinking out loud. Average session: 22 minutes, ~3,000 words.
2. Whisper API (via a simple Python script on my Mac) transcribes to text. Cost: $0.006/minute. A 22-minute file costs $0.13.
3. Transcript goes to Claude with this prompt:

```
Clean up this dictated draft. Keep my voice—conversational but authoritative. 
Remove: filler words, false starts, repetition, "um/uh."
Preserve: specific numbers, client names, tool names, strong opinions.
Add: subheadings every 2-3 paragraphs, one-sentence takeaways at section ends.
Output clean markdown.
```

4. I paste into Google Docs for client comments, then run final copy through Hemingway Editor (desktop app, $19.99 one-time). Target: Grade 9 or lower, <15% passive voice, zero "very/really/actually."

**Numbers that matter:** 3,000 raw words → 1,800 polished words in 45 minutes of my editing time. The AI does the mechanical cleanup; I only make judgment calls.

**The limitation:** Claude occasionally smooths out a deliberate rhetorical quirk—repetition for emphasis, a sentence fragment for punch. I catch ~80% in review. The other 20% slip through until a client flags them.

## Pipeline 3: Recurring Deliverables (3 hours → 45 minutes)

**Tools:** Airtable → Make (formerly Integromat) → GPT-4o → Notion → PDFMonkey

**The flow:**

1. Airtable base holds every recurring deliverable: monthly SEO reports, quarterly strategy decks, weekly client updates. Fields: template ID, data sources, due date, owner, status.
2. Make scenario triggers 3 days before due date:
   - Pulls data from Google Analytics, Search Console, Ahrefs (via API)
   - Feeds structured JSON into a prompt tied to the template ID
   - Generates markdown → Notion page
   - PDFMonkey converts to branded PDF
   - Slack notification to me with review link
3. I open, verify numbers match source dashboards (spot-check 5 metrics), add 2-3 sentences of context, approve.
4. Make sends final PDF to client via Gmail API, logs completion in Airtable.

**Numbers that matter:** 7 recurring deliverables across 4 clients. Setup took 18 hours over two weekends. Ongoing: 6 minutes per deliverable for review. The Make scenario runs 28 times/month at $9/month (Core plan).

**The honest cost:** When a data source changes—GA4 migration, Ahrefs API limit shift—the scenario breaks. I spend ~2 hours/quarter fixing field mappings. Documenting the schema in Notion cut debugging time in half.

## What Runs Locally vs. Cloud

| Component | Where | Why |
|-----------|-------|-----|
| Whisper transcription | Local (Mac Studio, M2 Ultra) | Privacy for client voice memos; zero marginal cost |
| Prompt execution | API (OpenAI/Anthropic) | Model quality worth the $0.50-1.20/day |
| Orchestration | Make (cloud) | Reliability, error handling, retry logic |
| Knowledge base | Obsidian (local + iCloud sync) | Full control, markdown-native, plugin ecosystem |
| Client delivery | PDFMonkey + Gmail API | Branded output, audit trail |

## The Metric I Watch

**Human decision minutes per deliverable.** Not "time saved"—that's a vanity metric. I track how many minutes I spend making choices that require context, judgment, or taste. Target: <15 minutes for a 2,000-word piece, <8 for a recurring report.

Last quarter average: 11.3 and 6.7 respectively.

## What I'd Tell My Past Self

Don't start with tools. Start with one repetitive output you produce weekly. Map every step. Circle the steps where you *think*. Automate everything else. The thinking steps are your job—the rest is overhead.

And budget for breakage. APIs change. Models hallucinate. Prompts drift. I keep a "workflow maintenance" block every Friday at 3 PM. Two hours. Non-negotiable. Without it, the system rots.
