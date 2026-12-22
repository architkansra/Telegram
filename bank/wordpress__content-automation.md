# Content automation

# Content Automation: What I Actually Automate and What I Still Do by Hand

I run a content operation that publishes several posts a week across a couple of sites, and over time I've learned that "content automation" is a phrase that means very different things to different people. Some folks picture a machine that spits out finished articles. What I actually do is automate the boring, repetitive edges around writing — research collection, formatting, scheduling, distribution — while keeping the thinking and the voice stubbornly manual.

Here's the honest breakdown of my stack, with numbers.

## What I automate

**1. Topic and keyword intake.** I have a simple script that pulls search-volume and difficulty data for a seed list of keywords and dumps the results into a spreadsheet. It runs on a schedule and costs me nothing but API credits — roughly a few dollars a month. The output is a prioritized list, not a strategy. I still pick what to write.

**2. First-pass research collection.** For each chosen topic, I run a scraper that gathers the top-ranking pages, pulls their headings and key facts, and saves them as plain-text notes. This saves me about 45 minutes per article. The catch: the notes are raw and often wrong or outdated, so I treat them as a starting point, never a source of truth.

**3. Outline generation.** I feed the notes plus my own angle into a model and ask for three outline options. I pick one and rewrite it. This step alone used to take me 30 minutes; now it's closer to 5.

**4. Formatting and publishing workflow.** My draft gets pushed to WordPress via an API call: title, slug, categories, tags, featured image alt text, and scheduled publish time all set automatically based on front matter. That's another 15 minutes saved per post, and it eliminates the typo-prone manual steps I used to rush through at the end.

**5. Distribution.** After publish, a webhook fires that posts a short excerpt and link to my social channels and queues a newsletter draft. I review the newsletter before sending. Total hands-on time: about 2 minutes.

## What I refuse to automate

The actual writing. I've tested fully generated articles and the results were flat — grammatically fine, structurally competent, and completely forgettable. Readers can feel the absence of a specific person with a specific opinion. I also won't automate fact-checking, internal linking strategy, or the final headline. Those are where the real value lives, and where a wrong call costs trust.

## My honest limitation

Automation made me faster, but it also made me lazier in one way: I stopped reading source material deeply because the scraper "already summarized it." I caught myself publishing a stat I hadn't verified because it sounded plausible in the notes. The fix was simple and unglamorous — I now read at least two primary sources per article before writing, no exceptions. Automation earns its keep on the edges; the center of the work stays human, and that's the trade-off I'm comfortable with.
