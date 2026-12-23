# Content automation

# What Actually Happened When I Automated 80% of My Content Pipeline

I run a small portfolio of niche sites and newsletters, and for a long time the bottleneck was never ideas — it was production. I'd sit down Sunday night with a list of twelve topics and publish two. The rest died in drafts. So about eighteen months into that grind, I stopped trying to "work harder" and started automating the parts of content that didn't require my judgment.

This is what that looks like in practice, including the one piece I refuse to automate and the mistake that cost me a month of traffic.

## What I actually automated (and in what order)

I did not start with AI writing. That's the trap. I started with research logistics, because that's where my hours were actually disappearing.

**Step 1: Keyword and topic triage.** I use a simple script that pulls search volume and difficulty from my keyword tool's API, filters for volume between 200 and 2,000, and writes the survivors to a Google Sheet. That single automation replaced roughly four hours a week of manual spreadsheet work. The threshold matters: under 200 searches, the page rarely earns back its cost; over 2,000, I'm competing with sites that have domain authority I don't.

**Step 2: Outline generation.** Once a keyword is approved, a template feeds it into an LLM with a fixed prompt: "Produce a structured outline with 4-6 H2 sections, each with two supporting points, targeting a reader who already knows the basics." I review every outline. I reject about one in three. The ones I reject are almost always the ones where the model invented a "section" that sounds clever but has no search intent behind it.

**Step 3: Drafting.** Here's where I drew the line. I let the model write the *first* draft of informational sections only — definitions, step lists, tool comparisons. I do not let it write introductions, conclusions, personal anecdotes, or anything resembling an opinion. Those are the parts readers actually use to decide whether to trust the page. If I automate trust-building, the whole thing collapses.

**Step 4: Image and asset handling.** Screenshots get generated via a headless browser script that captures the relevant UI state. Not glamorous, but it saved me from manually cropping forty screenshots a week.

**Step 5: Publishing and internal linking.** A CMS integration pushes approved drafts as scheduled posts and runs an internal-linking pass against a maintained map of my own URLs.

## The numbers that matter

Before automation, I published 6-8 pieces a month across my sites. After, 22-28. Revenue per piece didn't drop in the first four months, which surprised me — I expected quality dilution. What I did see was a 30% increase in time-on-page on the automated drafts versus my old hand-written ones, which I attribute to tighter structure, not better prose. My own writing tends to wander; the templated outline doesn't.

The honest cost: my editing time went *up* per piece, from about 45 minutes to about 70. I'm not writing less; I'm reviewing more carefully, because the failure mode of automated content is confident-sounding nonsense, and that's harder to catch than sloppy writing.

## The mistake

I once let the model auto-generate FAQ sections across an entire batch of posts without reviewing them. It produced answers that were technically plausible but wrong about pricing for two tools. One of those pages ranked, got traffic, and I only noticed because a reader emailed me. I pulled six posts, rewrote the FAQs by hand, and now FAQ sections are on my "never automate without review" list alongside anything involving prices, comparisons, or recommendations.

## The limitation I accept

Automation scales production. It does not scale taste. The posts that actually earn — the ones people link to, bookmark, come back for — are still the ones where I sat down and wrote the opinion myself. Automation gets me to the table. It does not close the deal. If I had to choose, I'd rather publish ten mediocre hand-written posts with a real point of view than thirty polished ones that say nothing only I could say.

## Where I'd start if I were doing this from scratch

1. Automate research and triage first. Measure hours saved before touching drafting.
2. Automate outlines second. Keep a rejection rate you can actually track.
3. Automate first drafts of *informational* sections only, with a mandatory edit pass.
4. Never automate opinions, prices, comparisons, or recommendations.
5. Track time-on-page and return-visitor rate per piece, not just volume. Volume is vanity; those two are signal.

The system I have now took about six months to build and two more to trust. It's not magic. It's a pipeline with a human checkpoint at every place where being wrong would cost me something. That checkpoint is the whole product.
