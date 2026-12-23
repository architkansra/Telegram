# AI workflows

# How I Built an AI Workflow That Actually Saves Me 12 Hours a Week

I spent six months trying to make AI useful for my actual work. Not the demo stuff—summarizing articles, writing poems, coding snake games. The real work: client research, proposal drafting, follow-up emails, content repurposing, invoice tracking.

Most "AI productivity" advice fails because it treats AI as a magic box. You put garbage in, you get garbage out. The breakthrough came when I stopped asking AI to do my job and started building it a proper assembly line.

## The Architecture That Works

My workflow runs on three layers. Each layer has a specific job, specific tools, and specific failure modes I've learned to catch.

**Layer 1: Capture & Structure**  
Everything starts in Obsidian. Meeting transcripts from Fathom (free tier, 5 hours/month), voice memos from walks, forwarded emails, screenshots of Slack threads. I use a daily capture note with four sections: Decisions, Action Items, Insights, Waiting On. No formatting preciousness—just raw text. The rule: if it's not in the daily note by 6 PM, it doesn't exist.

**Layer 2: Processing Pipeline**  
This is where the AI lives. I built a set of 12 prompts in a private GitHub repo, each version-controlled. They're not clever. They're rigid.

Example: `proposal-draft-v3.md` takes a client brief (pasted into a specific markdown block) and outputs a proposal structure with three pricing tiers, risk mitigations, and a timeline. It doesn't write prose. It writes structure. I write the prose. The prompt is 340 lines including few-shot examples. Took me 40 hours to refine. Now it saves me 3 hours per proposal.

**Layer 3: Output & Tracking**  
Processed outputs go to Notion databases. One for proposals (status, value, last touch), one for content pieces (format, channel, due date), one for client context (preferences, blockers, renewal dates). A weekly review script (Python, 80 lines) pulls stale items and emails me a digest every Monday 8 AM.

## The Tools That Survived the Purge

I've killed 23 tools. These six remain:

| Tool | Monthly Cost | Role | Why It Stayed |
|------|-------------|------|---------------|
| Obsidian | $0 | Capture & knowledge base | Local files, plugins, no lock-in |
| Fathom | $0 (free tier) | Meeting transcripts | Accurate speaker diarization |
| GitHub | $0 (private repos) | Prompt version control | Diff history, branches for experiments |
| Notion | $10 | Structured databases | Relational views, API access |
| Make (formerly Integromat) | $9 | Automation glue | 10k ops/month covers everything |
| GPT-4 API | ~$30 | Heavy lifting | Cheaper than ChatGPT Plus for volume |

Total: ~$49/month. My billable rate makes that rounding error.

## A Concrete Example: Content Repurposing

Every Tuesday I run a 45-minute sequence:

1. Pull last week's long-form piece from Notion (status: "Published > 7 days")
2. Run `content-atomize-v2.py` — splits into 8-12 atomic insights with source paragraphs tagged
3. Feed each insight to three prompts: `linkedin-post`, `twitter-thread`, `newsletter-blurb`
4. Review outputs (takes 12 minutes), approve/reject in Notion kanban
5. Schedule approved pieces via Buffer API (free tier, 10 posts/channel)

Output: 18-24 publish-ready assets from one piece. Before this workflow: 3 assets, 3 hours. Now: 20+ assets, 45 minutes.

The prompt for `linkedin-post` is 180 lines. It enforces: hook in first 150 chars, one concrete number, one personal detail, CTA as question. No hashtags. No emojis unless I add them.

## The Honest Limitation

This system breaks when context shifts faster than I update prompts.

Last quarter a major client changed their procurement process. My proposal prompt still referenced the old three-signature workflow. I sent a draft with outdated approval steps. Client caught it. Embarrassing.

Now I have a "context drift" checklist in my weekly review: scan last 5 client emails for process changes, update relevant prompts, tag version. Adds 20 minutes. Worth it.

But here's the thing no one tells you: **you cannot automate judgment.** The pipeline produces options. I still choose. I still edit. I still hit send. The AI doesn't know which client hates bullet points, which prospect needs the ROI calculator on page one, which topic will trigger a legal review.

That's the work. The workflow just cleared the brush so I can see the path.

## What To Build First

Don't build my system. Build the piece that hurts most.

If proposals eat your Sundays, build the proposal prompt. If content repurposing never happens, build the atomizer. If follow-ups fall through, build the Notion database + weekly digest.

One prompt. One database. One automation. Run it for two weeks. Measure: time before, time after, quality delta. Then add the next piece.

The system emerges from the scars, not the architecture diagram.
