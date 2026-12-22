# AI workflows

# How I Built an AI Workflow That Actually Saves Me 12 Hours a Week

I spent six months stitching together tools that promised to "revolutionize my productivity." Most created more work than they solved. The workflow I use now isn't flashy—it's three connected pieces that handle research, drafting, and editing without me babysitting them.

## The Stack

**Research: Perplexity + Notion**  
I feed Perplexity a specific question—"compare pricing models for B2B SaaS companies under $10M ARR"—and it returns cited sources. I have a Notion database with a template: topic, key findings, source links, confidence score (1-5). Takes 8 minutes per topic versus the 45 minutes I used to spend opening tabs.

**Drafting: Claude 3.5 Sonnet with a custom system prompt**  
My prompt is 340 words. It defines my voice (conversational but precise), structure preferences (problem → constraint → solution → caveat), and forbidden phrases ("in today's world," "game-changer"). I paste the Notion research summary, add the target word count, and get a first draft in 90 seconds. The draft quality is about 70% of what I'd write myself—which is exactly where I want it.

**Editing: A two-pass system**  
Pass one: I read aloud and cut 20-30% of words. Pass two: Hemingway Editor for sentence complexity, then Grammarly for mechanics. Total editing time: 12 minutes per 1,500-word piece.

## The Numbers

| Phase | Before | After |
|-------|--------|-------|
| Research | 45 min | 8 min |
| First draft | 90 min | 1.5 min |
| Editing | 40 min | 12 min |
| **Total** | **175 min** | **21.5 min** |

That's 2.5 hours compressed to 21 minutes per article. Across five pieces a week, I reclaim roughly 12 hours.

## The Honest Trade-off

The system fails on deeply reported pieces requiring original interviews or proprietary data. Perplexity can't call a source. Claude can't verify a claim that isn't in its training data. For those stories—maybe one in eight—I revert to manual research and write from scratch. The workflow handles the 87% that are synthesis tasks, not discovery tasks.

## How to Start Without Overbuilding

1. Pick one repetitive writing task you do weekly
2. Build a Notion template with exactly the fields you need
3. Write a 200-word system prompt for your most common piece type
4. Run ten pieces through the full loop before adding a single new tool

The mistake I made was adding Zapier, Make, and custom GPTs before the core loop worked. Three tools. One workflow. That's the version that stuck.
