# Content automation

# How I Automated 80% of My Content Workflow Without Losing My Voice

I run a one-person content operation, and for a long time the bottleneck wasn't ideas — it was the mechanical middle. Research tabs, outline drafts, formatting, scheduling, repurposing. I was spending roughly twelve hours a week on work that felt like data entry with a keyboard. So I built a pipeline that now handles about 80% of that mechanical work, and I want to walk through the exact shape of it because most automation advice skips the boring parts that actually matter.

## The pipeline in five stages

**1. Idea capture into one inbox.** Every idea lands in a single Notion database with three fields: the raw thought, a source link if any, and a tag (tutorial, opinion, case study). I do not organize ideas further. The goal is zero friction at the capture moment. Anything that takes more than ten seconds gets skipped and lost, which is fine — if it was worth keeping, it comes back.

**2. A weekly triage pass.** Once a week I spend twenty minutes moving five to eight ideas into a "ready to outline" view. I rank them by a simple question: does this solve a problem someone emailed me about? If yes, it jumps the queue. This single filter cut my abandoned-draft rate from about half to under fifteen percent.

**3. Automated first-pass research.** This is where the time savings live. I use a workflow tool to watch the "ready to outline" view. When a row changes status, it triggers a script that pulls the top ten search results for the topic's main keyword, extracts the headings from each page, and drops them into a Google Doc along with a short summary. I do not trust any of that output as fact. I treat it as a map of what already exists so I can find the gap. The whole step takes about ninety seconds per article and replaces roughly forty minutes of manual tab-hopping.

**4. Drafting with a skeleton, not a generator.** I write the draft myself, in one sitting, aiming for a bad first version in under forty-five minutes. The research doc sits in a split pane. The skeleton matters: I force myself to write the subheadings first, then fill each section with one concrete example, one number, and one honest caveat. That triad keeps me from drifting into vague "best practices" territory.

**5. Formatting and distribution automation.** When the draft moves to "final," a webhook sends it to a formatter that converts markdown to my WordPress template, generates a meta description draft, and schedules the post. A second branch creates three social snippets from the subheadings and queues them. Total human time for this stage: about five minutes of review.

## The honest numbers

Before: roughly twelve hours a week of content-adjacent work for two published pieces.
After: roughly four hours a week for three published pieces, and the quality ceiling went up because I spend the saved time on editing instead of assembly.

## The trade-off I accepted

Automation made my drafts faster but also more uniform. Left alone, the pipeline produces competent, forgettable posts. The fix is a deliberate human pass I call the "specificity sweep": I go through the draft and replace every generic claim with a concrete one — a real tool name, a real number from my own logs, a real mistake. That pass adds about twenty minutes per piece and is the single highest-leverage step in the whole system. If I skip it, the post reads like everyone else's.

## A limitation worth stating plainly

This setup assumes you already have a voice worth protecting. Automation amplifies throughput; it does not create point of view. If your underlying ideas are thin, speeding up production just publishes more thinness faster. The pipeline is a multiplier, and multipliers work in both directions.

## What I'd do differently starting over

I would not automate research extraction first. I automated formatting first, which saved ten minutes a week and felt like progress, but it postponed the real bottleneck. If you are starting from zero, build the idea-to-outline triage before anything else. Every hour saved downstream is wasted if the upstream filter is broken.
