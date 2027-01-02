# Content automation

# How I Automated 80% of My Content Pipeline (and Where It Still Breaks)

I run a niche site that needs steady publishing to stay relevant in search, and for a long time I was the bottleneck. Every post meant keyword research, outlining, drafting, formatting, internal linking, and scheduling. I spent roughly fourteen hours a week on mechanical work that had nothing to do with actual thinking.

So I rebuilt the pipeline around automation and cut that to about two hours. The catch is that the remaining two hours are now the most important two hours of the week.

## What I Actually Automated

I did not automate "writing." I automated everything around writing. The distinction matters because the content still needs a human voice, but the scaffolding does not.

My stack is simple and cheap:

- **Feed collection:** A Make.com scenario pulls titles and excerpts from five RSS feeds in my niche every morning and drops them into a Notion database.
- **Keyword gap check:** Each new idea runs through a small Python script that checks search volume and competition via the DataForSEO API. If volume is under 200 or difficulty above 60, it gets tagged "skip."
- **Draft generation:** Approved ideas go to a GPT-4 API call with a strict prompt template. The prompt forces a specific structure: hook, three H2 sections, one comparison table, and a summary. I cap output at 1,200 words.
- **Formatting:** A second Make.com scenario takes the draft, converts markdown to WordPress blocks, and creates a draft post via the REST API. It also inserts two internal links by matching keywords against my existing post index stored in Airtable.
- **Scheduling:** Posts are scheduled for Tuesday and Thursday at 9 a.m. local time, spaced so nothing overlaps.

Total API and tooling cost runs about $38 per month. The time savings are roughly twelve hours a week.

## The Workflow in Practice

A typical cycle looks like this:

1. **Monday morning:** Review the Notion queue. I delete anything that feels thin or off-topic. This takes fifteen minutes.
2. **Monday afternoon:** Run the approved batch through draft generation. Each draft takes about ninety seconds to produce.
3. **Tuesday and Wednesday:** Edit. I read every draft aloud, fix awkward transitions, and add one personal anecdote or specific number from my own experience. This is where the time goes.
4. **Thursday:** Final pass on formatting, featured image selection, and scheduling.

The editing step is non-negotiable. I tried publishing drafts with only a light skim for two weeks, and bounce rate climbed while time-on-page dropped. Readers noticed the flatness before I did.

## Where It Still Breaks

Automation fails in three predictable places, and I hit all of them.

**First, topical drift.** The RSS feeds occasionally surface tangential content that scores well on volume but does not fit my audience. The keyword filter cannot judge fit. I now manually review every queued idea and reject about one in four.

**Second, internal linking quality.** The Airtable matcher sometimes links to a loosely related post, or worse, to one I later unpublished. I audit links during the editing pass and replace roughly a third of the automated suggestions.

**Third, voice consistency.** The model writes competent prose but defaults to a generic authoritative tone. Without the personal anecdote I add in editing, posts read like every other post on the topic. That anecdote is the single biggest ranking and retention lever I have.

## The Honest Trade-Off

The trade-off is this: automation scales output but compresses originality. I can publish three times as often, but each post is slightly less distinctive than one I would have written by hand. For my niche, where search intent is informational and competition is moderate, that trade-off is worth it. In a niche where trust and personality drive conversions, I would not automate drafting at all. I would automate only the mechanical layers and keep the writing human.

If you try this, start with one piece of the pipeline. Automate scheduling first, then formatting, then drafting. Add a layer only after you understand its failure mode. The biggest mistake I made was building the whole thing in a weekend and then spending a month debugging edge cases I could have caught earlier.
