# Content automation

# How I Automated 60% of My Content Pipeline Without Losing Quality

I run a blog network that publishes 35 articles a week across three niches. A year ago, that required roughly 14 hours of writing time per day. It didn't scale. I was either going to hire a team I couldn't afford or figure out automation that didn't produce garbage.

Here's what actually worked.

## What I Automated First (and What I Refused To)

The mistake most people make is trying to automate the writing itself. I tried that. The output read like it was assembled by someone who had never spoken to a human. Google didn't index it. Readers bounced in under ten seconds.

Instead, I automated everything *around* the writing:

- **Topic research and clustering** — I use a scraper that pulls top-ranking pages for a seed keyword, extracts their subheadings, and groups them into content clusters. This takes 20 minutes instead of 2 hours.
- **Outline generation** — A template engine fills in H2/H3 structure based on the cluster. I review and adjust, but I start from a skeleton, not a blank page.
- **First-draft assembly** — For listicles and comparison posts, I feed structured data (product specs, feature tables) into a generation layer that produces templated paragraphs. A human still rewrites every sentence that sounds robotic.
- **Internal linking** — A script scans published posts and injects contextual links to new content based on keyword overlap. It suggests; I approve.
- **Image sourcing and resizing** — Automated pulls from a licensed stock library, crops to spec, renames with alt text from the article's keyword set.

The writing — the actual voice, the anecdotes, the judgment calls — that stays human. Every time.

## My Stack

| Stage | Tool | Time Saved |
|---|---|---|
| Keyword clustering | Custom Python script using Google Ads API | ~90 min/week |
| Outline templates | Notion database with field-mapped templates | ~45 min/week |
| Draft scaffolding | Local LLM (Llama 3, 70B) via Ollama | ~3 hrs/week |
| Link injection | Python + WordPress REST API | ~60 min/week |
| Image pipeline | Bash script + ImageMagick + Unsplash API | ~40 min/week |

Total saved: roughly 8 hours per week. Not the full 14, but enough that I stopped dreading Mondays.

## The Workflow in Practice

1. **Monday morning**: I drop 5 seed keywords into the clustering script. It returns 12-15 article angles with estimated competition and search volume. I pick 8.

2. **Monday afternoon**: The outline engine generates skeletons. I spend 30 minutes editing structure — moving sections, killing weak angles, adding the human stuff (personal experience, specific numbers, contrarian takes).

3. **Tuesday-Thursday**: I write. Actually write. The scaffolding gives me a head start, but the draft is mine. Average time per article dropped from 45 minutes to 25 because I'm never staring at a blank page.

4. **Friday**: Link injection runs, images are pulled, everything moves to draft status in WordPress. I do a final read-through and publish.

## The Trade-off Nobody Mentions

Automation made me faster, but it also made me lazier. For about three weeks, I leaned on the scaffolding so hard that my articles started sounding identical. Same structure. Same sentence patterns. Same transitions. I didn't notice until a reader emailed asking if I had started using AI to write everything.

That was a gut check.

The fix was simple but annoying: I added a "voice pass" to my workflow. After the draft is done, I read it aloud and rewrite any sentence that doesn't sound like something I'd actually say. This adds back about 8 minutes per article. It's the most important 8 minutes in the whole process.

## Where This Breaks

If you publish fewer than 10 articles a week, the setup time for automation probably isn't worth it. The scripts, the API keys, the template maintenance — it's real engineering work. I spent about 40 hours building the pipeline before it saved me a single minute.

Also, if your niche requires heavy original reporting — interviews, data analysis, firsthand testing — automation helps less. It's built for content that follows predictable patterns: how-to guides, comparisons, listicles, explainers.

## What I'd Do Differently

I'd start smaller. My first attempt automated the entire pipeline at once, including a content spinner that I'm embarrassed to admit existed. It took me two months to untangle the mess and recover the search rankings I'd lost.

Start with one bottleneck. Fix it. Measure the time saved. Then move to the next. The compounding effect is real, but only if each piece actually works before you add the next one.

The goal was never to remove myself from the process. It was to stop spending time on work that a script could do better, so I could spend more time on the work that actually matters — the writing.
