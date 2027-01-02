# AI workflows

# How I Built a Reliable AI Workflow for Content Research and Drafting

I spend most of my working week inside AI-assisted workflows — researching topics, structuring outlines, generating first drafts, and refining them for publication. Over the past year, I've settled into a specific pipeline that I run multiple times per day. It's not exotic. It's just disciplined.

Here's exactly how I do it, what tools I use, and where the whole system still falls short.

## The Five-Stage Pipeline

### Stage 1: Angle Selection

Before I touch an AI tool, I decide the angle myself. I keep a running document of topic ideas tagged by audience need — "beginner confusion," "comparison shoppers," "people who already know the basics but want depth." This document lives in Notion and I review it every Monday.

Once I pick a topic, I write a one-sentence brief in my own words. Something like: "Explain how to choose between two specific project management tools for a freelancer managing three clients, focusing on pricing gotchas." That single sentence becomes the seed prompt for everything downstream.

Why I don't let AI pick the angle: it tends toward the generic. It will write about "the best tools for productivity" when I need a piece specifically about hidden cost structures in annual billing. The angle is where human judgment earns its keep.

### Stage 2: Structured Research

I use a two-pass approach.

**Pass one** — I feed my brief into Claude (specifically Claude 3.5 Sonnet via the API or the web interface) and ask it to generate a list of subtopics, potential counterarguments, and questions a reader might have but hasn't asked yet. I treat this as a brainstorming scaffold, not as truth. Everything it surfaces gets verified or discarded.

**Pass two** — I run targeted searches myself using the subtopics as queries. I pull actual source material: documentation pages, pricing tables, forum threads, user reviews. I paste relevant excerpts directly into my working document rather than relying on AI summaries. This step is slower but it means the final article contains specifics I can stand behind.

The rule here: AI suggests what to look for. I do the actual looking and I bring in primary evidence.

### Stage 3: Outline Construction

With research notes in hand, I ask Claude or ChatGPT to generate three different outline structures from my brief and research notes. I pick the skeleton I like best, then manually reorder sections, cut what doesn't serve the reader, and add transitions I want to see.

I always ask for at least three variants because the first outline a model produces is usually the most predictable. The third is often the most interesting.

### Stage 4: Draft Generation

This is where people either love or hate the process. My approach: I draft section by section, not all at once.

For each section, I paste in:
- The relevant research notes (verbatim excerpts)
- My bullet points for what that section should cover
- A style instruction: "Write in first person. Use concrete numbers. Avoid hedging language like 'might' or 'could possibly.' Target a reading level of an intelligent adult who is new to this specific topic."

I generate, then I rewrite. Typically I keep about 60-70% of what the model produces and rewrite the rest in my own voice. The sections that come out cleanest are procedural — step-by-step instructions, feature comparisons, factual explanations. The sections that need the most rewriting are opinion-driven or humor-driven. AI drafts of "here's what I think about this" tend to be mush.

### Stage 5: Revision and Quality Check

I run the full draft through a checklist:

- Does every claim have a source or a clear "this is my experience" marker?
- Are there any sentences that sound confident but empty?
- Could a reader act on this information immediately, or does it just describe?
- Is there at least one honest limitation or trade-off stated?

I also run the draft through a separate prompt asking the model to identify any factual claims that might be wrong or outdated. This catches errors I miss, though it also occasionally flags things that are correct — so it's a prompt to investigate, not an automatic correction.

## Specific Tools and Settings

- **Claude 3.5 Sonnet** — my primary drafting and brainstorming tool. I use temperature settings around 0.7 for outlines and 0.4 for section drafts when accessing via API.
- **ChatGPT (GPT-4o)** — I use it for a second opinion on outlines and for generating alternative phrasings when I'm stuck on a sentence.
- **Perplexity** — for quick factual verification during research, especially for things like current pricing or feature availability.
- **Notion** — where my topic pipeline, research notes, and drafts live. I use a simple database with columns for status, angle, and last-updated.

I don't use any automated publishing pipeline. Every article gets a human final read before it goes live. That's non-negotiable for me.

## The Honest Limitation

The biggest weakness in this workflow is that AI drafting makes it too easy to produce competent but soulless prose. I've caught myself shipping pieces that technically work — clear structure, accurate facts, logical flow — but that read like they were written by nobody in particular. The voice is flat. There's no friction, no personality, no moment where a reader thinks "this person has actually done this thing."

The fix is Stage 5, but it only works if I'm honest during revision. The temptation is to smooth everything out and ship. I've had to train myself to leave in the rough edges — the specific anecdote, the slightly unconventional transition, the moment where I say "I got this wrong the first time" — because those are what make the piece feel inhabited rather than assembled.

That's the trade-off. AI workflows give me speed and structure. They do not give me voice. If I don't actively inject voice at the revision stage, the output is mediocrity at scale. And mediocrity at scale is worse than no content at all, because it takes up space without earning attention.
