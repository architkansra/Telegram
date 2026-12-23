# Content automation

# How I Run a 30-Post Monthly Content Engine Without Burning Out

I publish around thirty posts a month across two niche sites, and I spend roughly four hours a week on content. Not four hours a day. Four hours total. That gap between output and effort is the entire reason I built a content automation stack, and it is also the reason I almost quit twice before getting it right.

This is the system as it actually runs today, including the parts that still annoy me.

## The Stack I Landed On

Nothing fancy. I tested twelve tools over two years and settled on four that play well together.

**Notion** is the brain. Every post lives as a database row with fields for keyword, intent, target word count, status, and publish date. I use a single view filtered by status: Drafting, Ready, Published, Archived. The key discipline is that I never write a word until a row exists with a primary keyword and an intent label (informational, commercial, or transactional). No row, no writing. That rule alone killed half my wasted drafts.

**Claude (or ChatGPT-4o, I switch)** handles first drafts and outlining. I give it a structured brief: keyword, target reader, angle, three must-include points, and a word count ceiling. The ceiling matters more than the floor. Without it, the model sprawls into 2,800-word essays nobody finishes.

**Make.com (formerly Integromat)** is the glue. One scenario watches the Notion "Ready" status, pulls the draft body, formats it, and pushes it to WordPress as a draft post with categories, tags, and featured image attached from a Google Drive folder. My scenario has 14 modules and runs in about 90 seconds per post.

**WordPress with Yoast SEO** handles the final layer. I still manually set the meta description and slug, because automated slugs are usually garbage and Yoast's readability score forces me to fix sentence length before publishing.

Total monthly cost: Notion free tier, Claude at $20, Make.com at $9, WordPress hosting at $12. Roughly $41.

## The Actual Workflow

Here is what a week looks like.

**Monday, 45 minutes.** I batch keyword research. I pull 8 to 10 keywords from a mix of LowFruits, Google Search Console data, and Reddit threads where people ask questions my niche answers. I enter them as Notion rows with intent labels. I do not write anything Monday.

**Tuesday, 90 minutes.** I outline all ten posts in Notion. Each outline is: title, H2 structure (4 to 6 sections), key point per section, and a "do not claim" note for anything I cannot source. That last field saved me from publishing a fabricated statistic about plugin load times that the model confidently invented.

**Wednesday and Thursday, 2 hours total.** I generate drafts in batches of five. I paste the brief, get the draft, then immediately do a manual pass. The manual pass takes about 8 minutes per post and covers: swapping generic openers for specific ones, adding one personal anecdote, inserting a number or tool name I actually use, and cutting any sentence starting with "In today's fast-paced world."

**Friday, 30 minutes.** Final QA in WordPress. I check internal links (I keep a spreadsheet of my top 40 posts and link new ones to two of them), set featured images, write meta descriptions, and schedule. I schedule posts for Tuesday and Thursday mornings because my audience reads during commute hours, but I arrived at that by checking Search Console click data, not guessing.

## Where Automation Helps and Where It Lies

Automation is genuinely good at three things: removing the friction of moving text between tools, enforcing a repeatable structure so I do not reinvent my workflow each post, and catching status errors (a Make.com filter prevents anything from publishing if the Notion status is not "Ready").

It is genuinely bad at two things, and pretending otherwise cost me three months of traffic.

First, it cannot write a hook that keeps a human reading past line three. Every automated draft opens with a definition or a list. I rewrite every opener by hand. That is non-negotiable.

Second, it hallucinates specifics. A draft once claimed "87% of WordPress sites use caching plugins" with no source. I have a standing rule: any statistic in a draft gets either a real citation or gets deleted. No exceptions. I caught that one during QA, but I have published two others I had to quietly fix later. That is the honest cost.

## The Trade-off I Accept

I gave up voice consistency for volume. My early posts, written by hand, had a sharper, weirder personality. The automated ones are cleaner and more uniform, which is good for SEO and bad for the kind of reader loyalty that comes from a recognizable voice. I have not solved this. My best guess is that it matters less for informational queries ("how to set up WP Rocket") than for opinion pieces, so I hand-write the opinion posts and automate the rest. About 70/30.

## One Thing That Broke and Stayed Broken

Make.com occasionally drops the featured image if the Google Drive file name contains a space. I renamed my image files to use underscores and it stopped. I spent six hours debugging a scenario that was failing because of a space in "wp rocket settings.png." That is the kind of problem automation introduces that manual publishing never had.

## If You Start Tomorrow

Start with the Notion database and the manual draft. Add Make.com only after you have published ten posts by hand and know exactly which steps repeat. Automating a broken process just breaks it faster and at scale. I learned that the expensive way.

The system is not glamorous. It is a Notion table, a $20 model subscription, and a Zapier competitor. But it is the difference between publishing four posts a month and thirty, and the traffic difference between those two numbers is not linear. It is exponential, and it compounds.
